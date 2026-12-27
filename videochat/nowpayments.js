// Cobros en criptomonedas con NOWPayments (https://nowpayments.io).
//
// Sirve para Premium (semanal y mensual) y para los paquetes de monedas 🪙.
// Cada compra es un pago único: el cliente elige la cripto en la página de NOWPayments,
// paga desde su monedero y NOWPayments avisa al servidor (IPN). Con cripto no hay
// renovación automática: al acabar el periodo, se vuelve a pagar.
//
// Configuración (.env):
//   NOWPAYMENTS_API_KEY     → panel de NOWPayments: Settings → Payments → API keys
//   NOWPAYMENTS_IPN_SECRET  → panel de NOWPayments: Settings → Payments → IPN secret key
// Sin las dos, los pagos con cripto de NOWPayments están desactivados.
//
// El dinero no pasa por esta web: NOWPayments lo manda a la cartera (wallet) que el dueño
// pone en su panel (Settings → Payments → Payout wallets).

const crypto = require('crypto');

const API = (process.env.NOWPAYMENTS_API_URL || 'https://api.nowpayments.io/v1').replace(/\/$/, '');
const API_KEY = process.env.NOWPAYMENTS_API_KEY;
const IPN_SECRET = process.env.NOWPAYMENTS_IPN_SECRET;
const ENABLED = !!(API_KEY && IPN_SECRET);

if (API_KEY && !IPN_SECRET) console.warn('[cripto] Falta NOWPAYMENTS_IPN_SECRET: los pagos con cripto quedan desactivados.');
if (ENABLED) console.log('[cripto] Pagos con criptomonedas activados (NOWPayments).');

// Crea una factura en NOWPayments y devuelve { url, invoiceId }
async function createInvoice({ orderId, amount, description, origin, back }) {
  const res = await fetch(`${API}/invoice`, {
    method: 'POST',
    headers: { 'x-api-key': API_KEY, 'content-type': 'application/json' },
    body: JSON.stringify({
      price_amount: amount,
      price_currency: 'eur',
      order_id: orderId,
      order_description: description,
      ipn_callback_url: `${origin}/api/crypto/ipn`,
      success_url: back,
      cancel_url: `${origin}/`,
    }),
    signal: AbortSignal.timeout(15000),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok || !data.invoice_url) {
    throw new Error(`NOWPayments ${res.status}: ${data.message || 'sin invoice_url'}`);
  }
  return { url: data.invoice_url, invoiceId: String(data.id || '') };
}

// JSON con las claves ordenadas (también dentro de objetos), como pide NOWPayments para firmar
function sorted(value) {
  if (Array.isArray(value)) return value.map(sorted);
  if (value && typeof value === 'object') {
    return Object.keys(value).sort().reduce((o, k) => { o[k] = sorted(value[k]); return o; }, {});
  }
  return value;
}

// Comprueba la firma del aviso (cabecera x-nowpayments-sig: HMAC-SHA512 con el IPN secret)
function verifyIpn(body, signature) {
  if (!IPN_SECRET || typeof signature !== 'string' || !body || typeof body !== 'object') return false;
  const sig = signature.trim().toLowerCase();
  const candidates = [
    JSON.stringify(sorted(body)),
    JSON.stringify(body, Object.keys(body).sort()), // forma antigua de su documentación
  ];
  return candidates.some((text) => {
    const expected = crypto.createHmac('sha512', IPN_SECRET).update(text).digest('hex');
    return expected.length === sig.length && crypto.timingSafeEqual(Buffer.from(expected), Buffer.from(sig));
  });
}

// Traduce el estado de NOWPayments a lo que le importa a la web
//   paid     → pago completo (finished)
//   partial  → pagó menos de lo debido (partially_paid): no se activa, lo revisa el dueño
//   failed   → caducó o falló
//   refunded → devuelto
//   pending  → esperando o confirmando en la blockchain
function statusOf(paymentStatus) {
  switch (String(paymentStatus || '').toLowerCase()) {
    case 'finished': return 'paid';
    case 'partially_paid': return 'partial';
    case 'failed': case 'expired': return 'failed';
    case 'refunded': return 'refunded';
    default: return 'pending';
  }
}

module.exports = { ENABLED, createInvoice, verifyIpn, statusOf, _test: { sorted } };
