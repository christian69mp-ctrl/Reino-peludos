// Premium: permite elegir a quién ver. Cobro con Segpay. Dos planes:
// - Semanal: 7,99 € cada 7 días.
// - Mensual: 19,99 € cada 30 días.
//
// Cada plan y método es un "payment package" de Segpay con su x-eticketid:
//                          Semanal                       Mensual
// Tarjeta/Google/Apple Pay SEGPAY_ETICKET_CARD_WEEK     SEGPAY_ETICKET_CARD
// Criptomonedas            SEGPAY_ETICKET_CRYPTO_WEEK   SEGPAY_ETICKET_CRYPTO
// Con tarjeta se renueva solo; con cripto es un pago único por el periodo
// (Segpay no permite suscripciones recurrentes con cripto).
//
// Flujo:
// 1. El usuario (con sesión iniciada) elige método; el servidor crea un pedido a su
//    nombre y le manda a la página de pago de Segpay con el id del pedido (orderid).
// 2. Segpay avisa al servidor (postback) de cada cobro, renovación, reembolso o baja,
//    y el servidor actualiza hasta cuándo dura el Premium de ese pedido.
// 3. El Premium va ligado a la cuenta, así que funciona en cualquier dispositivo.
//
// Criptomonedas con NOWPayments (nowpayments.js): si están NOWPAYMENTS_API_KEY y
// NOWPAYMENTS_IPN_SECRET, el botón «Criptomonedas» usa NOWPayments en vez de Segpay.
// Así se puede cobrar en cripto antes de tener la tarjeta: el botón de tarjeta solo
// aparece cuando están los SEGPAY_ETICKET_CARD*.
//
// Si no hay ni Segpay ni NOWPayments funciona en modo DEMO: el pago se simula.
// Con PREMIUM_MODE=free (lanzamiento, mientras no se puede cobrar) los filtros
// son gratis para todas las cuentas y no se puede pagar.

const crypto = require('crypto');
const express = require('express');
const store = require('./store');
const { safeEqual } = require('./tokens');
const { requireUser, needsEmail } = require('./auth');
const np = require('./nowpayments');

const CURRENCY = 'eur';
const PLANS = {
  week: { price: 7.99, days: 7 },
  month: { price: 19.99, days: 30 },
};
const DAY = 24 * 3600 * 1000;
const GRACE_MS = DAY; // margen por si la renovación llega con retraso

const PAY_URL = 'https://secure2.segpay.com/billing/poset.cgi';
const ETICKETS = {
  week: { card: process.env.SEGPAY_ETICKET_CARD_WEEK, crypto: process.env.SEGPAY_ETICKET_CRYPTO_WEEK },
  month: { card: process.env.SEGPAY_ETICKET_CARD, crypto: process.env.SEGPAY_ETICKET_CRYPTO },
};
const POSTBACK_KEY = process.env.SEGPAY_POSTBACK_KEY;
const CANCEL_URL = process.env.SEGPAY_CANCEL_URL || 'https://cs.segpay.com';
const DEMO = !np.ENABLED && !Object.values(ETICKETS).some((m) => m.card || m.crypto);
const FREE = process.env.PREMIUM_MODE === 'free';

if (FREE) console.warn('[pagos] PREMIUM_MODE=free: los filtros son gratis para todos y no se cobra nada.');
else if (DEMO) console.warn('[pagos] Modo DEMO: los pagos se simulan. Configura los SEGPAY_ETICKET_* para cobrar de verdad.');
const SEGPAY = Object.values(ETICKETS).some((m) => m.card || m.crypto);
if (SEGPAY && !POSTBACK_KEY) console.warn('[pagos] Falta SEGPAY_POSTBACK_KEY: no se aceptarán los avisos de Segpay.');

// Pedido Premium activo de un usuario (el que dura más), o null
function activeOrder(userId) {
  const now = Date.now();
  return store.ordersForUser(userId)
    .filter((o) => o.status === 'active' && o.expires > now)
    .sort((a, b) => b.expires - a.expires)[0] || null;
}

// Días de Premium regalados (prueba, invitaciones, premios del ranking: ver gifts.js)
function giftUntil(userId) {
  const until = store.getUser(userId)?.giftUntil || 0;
  return until > Date.now() ? until : 0;
}

function isPremium(userId) {
  return FREE || !!activeOrder(userId) || !!giftUntil(userId);
}

function premiumInfo(userId) {
  if (FREE) return { premium: true, free: true };
  const order = activeOrder(userId);
  const gift = giftUntil(userId);
  if (!order && gift) {
    const last = (store.getUser(userId)?.gifts || []).slice(-1)[0];
    return { premium: true, gift: true, giftReason: last?.reason || 'trial', expires: gift };
  }
  if (!order) return { premium: false };
  return {
    premium: true,
    method: order.method,
    plan: order.plan || 'month',
    expires: order.expires - (order.demo ? 0 : GRACE_MS),
    cancelUrl: order.method === 'card' && !order.demo ? CANCEL_URL : null,
  };
}

function originOf(req, baseUrl) {
  return baseUrl || `${req.protocol}://${req.get('host')}`;
}

// Libro de cobros para los ingresos del panel. Cada aviso de Segpay se apunta una
// sola vez (Segpay puede repetirlos). Importe: el que manda Segpay (macro <price>)
// o, si no viene, el precio del plan.
function ledger(entry, uniqueKey) {
  const id = `l${crypto.createHash('sha256').update(String(uniqueKey)).digest('hex').slice(0, 24)}`;
  if (store.get('ledger', id)) return;
  store.put('ledger', { id, at: Date.now(), currency: 'EUR', ...entry });
}

// Aplica un aviso de Segpay. Los nombres y valores pueden venir en cualquier
// combinación de mayúsculas/minúsculas.
function applyPostback(raw) {
  const p = {};
  for (const [k, v] of Object.entries(raw)) p[k.toLowerCase()] = String(v ?? '').trim();
  const lower = (k) => (p[k] || '').toLowerCase();

  const purchaseId = p.purchaseid;
  const orderId = p.orderid || store.orderIdForPurchase(purchaseId);
  const order = orderId && store.getOrder(orderId);
  if (!order) return 'unknown-order';

  // Paquetes de monedas para propinas (pago único): los gestiona tips.js
  if (order.kind === 'coins') {
    const amountCoins = Number(String(p.price || p.amount || '').replace(',', '.')) || order.price;
    return coinHandler ? coinHandler(order, {
      trantype: lower('trantype'), action: lower('action'), approved: lower('approved') === 'yes',
      amount: amountCoins, key: p.tranid || p.transid || JSON.stringify(p), purchaseId,
    }) : 'ignored';
  }

  const base = { orderId, userId: order.userId, plan: order.plan || 'month', method: order.method };
  const amount = Number(String(p.price || p.amount || '').replace(',', '.')) || PLANS[base.plan].price;
  const key = p.tranid || p.transid || JSON.stringify(p);

  // Baja por fin de suscripción (postback "Disable")
  if (lower('type') === 'disable') {
    store.updateOrder(orderId, { status: 'revoked', revokedAt: Date.now() });
    ledger({ ...base, type: 'cancel', amount: 0 }, `disable:${purchaseId || orderId}`);
    return 'revoked';
  }

  const trantype = lower('trantype');
  const action = lower('action');
  const approved = lower('approved') === 'yes';

  // Reembolso, contracargo o anulación: se quita el acceso
  if (trantype === 'credit' || trantype === 'charge' || action === 'void') {
    store.updateOrder(orderId, { status: 'revoked', revokedAt: Date.now() });
    const type = trantype === 'charge' ? 'chargeback' : action === 'void' ? 'void' : 'refund';
    ledger({ ...base, type, amount: -Math.abs(amount) }, key);
    return 'revoked';
  }

  // Cobro aprobado: alta inicial o renovación
  if (trantype === 'sale' && action === 'auth' && approved) {
    const stage = lower('stage');
    const days = Number(stage === 'initial' ? (p.iint || p.rint) : p.rint) || PLANS[order.plan || 'month'].days;
    store.updateOrder(orderId, {
      status: 'active',
      purchaseId: purchaseId || order.purchaseId,
      expires: Date.now() + days * DAY + GRACE_MS,
      lastPayment: Date.now(),
    });
    ledger({ ...base, type: stage === 'initial' ? 'new' : 'renewal', amount }, key);
    return 'active';
  }
  return 'ignored';
}

let coinHandler = null;
const onCoins = (fn) => { coinHandler = fn; };

// Aplica un aviso de NOWPayments (ya comprobada la firma)
function applyCryptoIpn(body) {
  const order = store.getOrder(String(body.order_id || ''));
  if (!order || order.provider !== 'nowpayments') return 'unknown-order';
  const status = np.statusOf(body.payment_status);
  const paymentId = String(body.payment_id || '');
  const amount = Number(body.price_amount) || order.price || 0;
  const key = `np:${paymentId || order.id}:${status}`;

  if (order.kind === 'coins') {
    if (status === 'paid' || status === 'refunded') {
      return coinHandler ? coinHandler(order, {
        trantype: status === 'paid' ? 'sale' : 'credit', action: 'auth', approved: status === 'paid',
        amount, key, purchaseId: undefined,
      }) : 'ignored';
    }
    if ((status === 'partial' || status === 'failed') && order.status === 'pending') {
      store.updateOrder(order.id, { status, paymentId, cryptoStatus: body.payment_status });
    }
    return status;
  }

  const base = { orderId: order.id, userId: order.userId, plan: order.plan || 'month', method: 'crypto' };
  if (status === 'paid') {
    if (order.status === 'active') return 'already-active';
    // Si ya tenía Premium, los días nuevos se suman al final (no se pierde nada)
    const current = activeOrder(order.userId);
    const from = Math.max(Date.now(), current ? current.expires - GRACE_MS : 0);
    store.updateOrder(order.id, {
      status: 'active', paymentId, cryptoStatus: body.payment_status,
      expires: from + PLANS[base.plan].days * DAY + GRACE_MS, lastPayment: Date.now(),
    });
    ledger({ ...base, type: 'new', amount }, key);
    return 'active';
  }
  if (status === 'refunded') {
    if (order.status === 'active') {
      store.updateOrder(order.id, { status: 'revoked', revokedAt: Date.now(), cryptoStatus: body.payment_status });
      ledger({ ...base, type: 'refund', amount: -Math.abs(amount) }, key);
    }
    return 'revoked';
  }
  if ((status === 'partial' || status === 'failed') && order.status === 'pending') {
    store.updateOrder(order.id, { status, paymentId, cryptoStatus: body.payment_status });
  }
  return status;
}

// Factura de NOWPayments para un pedido ya creado (la usan también las monedas, tips.js)
async function cryptoInvoice({ orderId, amount, description, req, baseUrl, back }) {
  const origin = originOf(req, baseUrl);
  const inv = await np.createInvoice({ orderId, amount, description, origin, back: back(origin) });
  store.updateOrder(orderId, { invoiceId: inv.invoiceId });
  return inv.url;
}

// Dirección de la página de pago de Segpay para un pedido
function segpayUrl({ eticket, orderId, email, origin, back, text }) {
  const params = new URLSearchParams({
    'x-eticketid': eticket, orderid: orderId, 'x-billemail': email,
    'x-auth-link': back, 'x-auth-text': text, 'x-decl-link': `${origin}/`, 'x-decl-text': 'Volver',
  });
  return `${PAY_URL}?${params}`;
}

function routes(app, baseUrl) {
  app.get('/api/plan', (_req, res) => {
    res.json({
      currency: CURRENCY,
      demo: DEMO,
      free: FREE,
      plans: Object.fromEntries(Object.entries(PLANS).map(([id, plan]) => [id, {
        ...plan,
        methods: { card: DEMO || !!ETICKETS[id].card, crypto: DEMO || np.ENABLED || !!ETICKETS[id].crypto },
      }])),
    });
  });

  // Empieza el pago: crea el pedido y devuelve la URL de Segpay
  app.post('/api/checkout', requireUser, async (req, res) => {
    if (FREE) return res.status(409).json({ code: 'free' });
    // Para pagar hace falta una cuenta con email (no de invitado)
    if (req.user.guest) return res.status(403).json({ code: 'needAccount' });
    if (needsEmail(req.user)) return res.status(403).json({ code: 'emailUnverified' });
    const method = req.body?.method === 'crypto' ? 'crypto' : 'card';
    const plan = PLANS[req.body?.plan] ? req.body.plan : 'month';
    // Segpay: variables propias de máx. 32 caracteres y sin empezar por número
    const orderId = `o${crypto.randomBytes(12).toString('hex')}`;

    if (DEMO) {
      store.createOrder(orderId, { method, plan, userId: req.user.id, demo: true });
      store.updateOrder(orderId, { status: 'active', expires: Date.now() + PLANS[plan].days * DAY });
      ledger({ orderId, userId: req.user.id, plan, method, type: 'new', amount: PLANS[plan].price, demo: true }, orderId);
      return res.json({ activated: true });
    }
    if (method === 'crypto' && np.ENABLED) {
      store.createOrder(orderId, { method, plan, userId: req.user.id, provider: 'nowpayments', price: PLANS[plan].price });
      const origin = originOf(req, baseUrl);
      try {
        const inv = await np.createInvoice({
          orderId, amount: PLANS[plan].price, origin, back: `${origin}/?order=${orderId}`,
          description: `La Ruleta Caliente Premium ${plan === 'week' ? '7' : '30'} días`,
        });
        store.updateOrder(orderId, { invoiceId: inv.invoiceId });
        return res.json({ url: inv.url });
      } catch (e) {
        console.error('[cripto] No se pudo crear la factura:', e.message);
        store.updateOrder(orderId, { status: 'failed' });
        return res.status(502).json({ code: 'payUnavailable', error: 'Método de pago no disponible' });
      }
    }
    if (!ETICKETS[plan][method]) return res.status(400).json({ code: 'payUnavailable', error: 'Método de pago no disponible' });

    store.createOrder(orderId, { method, plan, userId: req.user.id });
    const origin = originOf(req, baseUrl);
    const params = new URLSearchParams({
      'x-eticketid': ETICKETS[plan][method],
      orderid: orderId,
      'x-billemail': req.user.email,
      'x-auth-link': `${origin}/?order=${orderId}`,
      'x-auth-text': 'Volver y activar Premium',
      'x-decl-link': `${origin}/`,
      'x-decl-text': 'Volver',
    });
    res.json({ url: `${PAY_URL}?${params}` });
  });

  // Avisos de Segpay (Merchant Portal → Manage Postbacks). Pueden llegar por GET o POST.
  app.all('/api/segpay/postback', express.urlencoded({ extended: false }), (req, res) => {
    const params = { ...req.query, ...(typeof req.body === 'object' ? req.body : {}) };
    if (!POSTBACK_KEY || !safeEqual(String(params.key || ''), POSTBACK_KEY)) {
      return res.status(403).type('text').send('FORBIDDEN');
    }
    delete params.key;
    const result = applyPostback(params);
    console.log(`[pagos] postback Segpay: ${result}`, params.purchaseid || params.purchaseID || '');
    res.type('text').send('OK');
  });

  // Avisos de NOWPayments (pagos con cripto). Firmados con el IPN secret.
  app.post('/api/crypto/ipn', (req, res) => {
    if (!np.ENABLED || !np.verifyIpn(req.body, req.get('x-nowpayments-sig'))) {
      return res.status(403).type('text').send('FORBIDDEN');
    }
    const result = applyCryptoIpn(req.body);
    console.log(`[cripto] aviso NOWPayments: ${result}`, req.body.order_id || '', req.body.payment_status || '');
    res.type('text').send('OK');
  });

  // El usuario vuelve de Segpay: la web pregunta hasta que el pago se confirma
  app.get('/api/checkout/confirm', requireUser, (req, res) => {
    const order = store.getOrder(String(req.query.order || ''));
    if (!order || order.userId !== req.user.id) return res.status(404).json({ code: 'payFailed', error: 'Pedido no encontrado' });
    if (order.status === 'pending') return res.json({ pending: true });
    if (order.status !== 'active') return res.status(402).json({ code: 'payFailed', error: 'Pago no completado' });
    res.json({ activated: true });
  });
}

module.exports = { routes, isPremium, premiumInfo, activeOrder, PLANS, FREE, DEMO, CRYPTO: np.ENABLED, onCoins, segpayUrl, cryptoInvoice, ledger, originOf, _test: { applyPostback, applyCryptoIpn } };
