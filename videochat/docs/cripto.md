# Cobrar en criptomonedas (NOWPayments) · guía para el dueño

*Documento interno. No es asesoramiento fiscal: los impuestos, confírmalos con quien te lleva las cuentas.*

## Qué hace

- En Premium (semanal 7,99 € y mensual 19,99 €) y en los paquetes de monedas 🪙 aparece el botón
  **«₿ Criptomonedas»**. El cliente va a la página de NOWPayments, elige la cripto (Bitcoin, USDT,
  USDC, Ethereum…), paga desde su monedero y NOWPayments avisa a la web. **El Premium o las monedas se
  activan solos.**
- Es un **pago único**: con cripto no hay renovación automática. Al acabar los 7 o 30 días, el cliente
  vuelve a pagar. Si paga antes de que se acabe, los días se suman al final.
- Si paga **menos** de lo que toca (`partially_paid`), no se activa nada: aparece en el panel de
  NOWPayments y lo decides tú (devolver o completar a mano).
- **El dinero no pasa por la web.** NOWPayments lo manda directamente a la cartera que pongas en su panel.
- Comisión de NOWPayments: alrededor del **0,5 %** por pago (más el coste de la red, según la cripto).
  No hay cuota anual.
- El botón de **tarjeta** no aparece hasta que configures Segpay o CCBill.

## 1. Cartera para recibir el dinero

Lo más sencillo para luego pasarlo a euros: una cuenta en un **exchange** que permita retirar a tu
banco por SEPA (por ejemplo Bit2Me, que es español, o Kraken). Te pedirán tu DNI.

1. Abre la cuenta en el exchange y completa la verificación de identidad.
2. En el exchange, busca **Depositar → USDT** (o USDC) y elige una red barata (por ejemplo **TRON
   (TRC20)** para USDT o **Polygon** para USDC).
3. Copia la **dirección de depósito**. ⚠️ Cópiala y pégala, nunca la escribas a mano. Comprueba que
   la red elegida en el exchange es la misma que pondrás en NOWPayments: si no coinciden, el dinero
   se pierde.

## 2. Cuenta en NOWPayments

1. Entra en **nowpayments.io** → **Sign up** y crea la cuenta con tu email.
2. **Settings → Payments → Payout wallets**: añade la dirección del paso 1, con la misma moneda y red.
   Si te lo ofrece, activa la **conversión** para que todo lo que te paguen llegue en esa moneda
   (USDT o USDC), aunque el cliente pague con Bitcoin.
3. **Settings → Payments → API keys**: crea una clave (API key).
4. **Settings → Payments → Instant payment notifications**: genera la **IPN secret key**. Como URL de
   avisos puedes poner `https://laruletacaliente.com/api/crypto/ipn` (la web también la manda en
   cada pago).
5. Si NOWPayments te pide verificar tu identidad o explicar tu negocio, di la verdad: «18+ random
   1-to-1 video chat, Premium subscription and virtual coins».

⚠️ La API key y la IPN secret son contraseñas: no las mandes por chat ni hagas capturas.

## 3. Ponerlo en el servidor

```bash
ssh -i "$env:USERPROFILE\.ssh\mojohost.pem" ubuntu@185.94.236.58
sudo -i
cd /opt/reino-peludos/videochat
git pull
nano .env
```

En `nano`:
- Añade al final:
  ```
  NOWPAYMENTS_API_KEY=pega_aqui_la_api_key
  NOWPAYMENTS_IPN_SECRET=pega_aqui_la_ipn_secret
  ```
- Para **quitar el Premium gratis**: busca la línea `PREMIUM_MODE=free` y bórrala (o pon `#` delante).
- Guarda con **Ctrl+O**, **Enter**, y sal con **Ctrl+X**.

```bash
docker compose up -d --build && docker compose logs app | grep -i cripto
```

Tiene que salir: `[cripto] Pagos con criptomonedas activados (NOWPayments).`

## 4. Probar

Con tu propia cuenta de la web, compra el Premium semanal con cripto (7,99 €). Al terminar, la web
tiene que decir que el Premium está activo y en `/admin` → Ingresos tiene que aparecer el cobro.
En NOWPayments verás el pago como **finished** y el dinero llegará a tu exchange.

## 5. Pasar el dinero a euros

En el exchange: **vender USDT/USDC por EUR** → **retirar EUR** a tu cuenta del banco (SEPA).

## 6. Impuestos (para quien te lleva las cuentas)

- Cada venta es un **ingreso en euros** de la actividad (el importe en euros del pedido, que está en
  `/admin` → Ingresos), igual que si fuera con tarjeta.
- Los precios llevan el **IVA incluido**: pregunta cómo declararlo (21 % en España; compradores de otros
  países de la UE, ventanilla única OSS).
- Guarda los extractos del exchange: pasar de USDT a euros puede tener sus propias reglas fiscales.
