# logica de pagos con webpay plus usando el sdk de transbank
# se usa el ambiente de integracion (pruebas) con las credenciales publicas de transbank
# ahi se paga con tarjetas de prueba, no se cobra dinero real

from transbank.common.integration_api_keys import IntegrationApiKeys
from transbank.common.integration_commerce_codes import IntegrationCommerceCodes
from transbank.common.integration_type import IntegrationType
from transbank.common.options import WebpayOptions
from transbank.webpay.webpay_plus.transaction import Transaction

from repositories.productosRepository import buscar_producto_por_id

# objeto que se conecta con webpay
tx = Transaction(WebpayOptions(
    IntegrationCommerceCodes.WEBPAY_PLUS,
    IntegrationApiKeys.WEBPAY,
    IntegrationType.TEST,
))


# suma precio x cantidad de cada producto del carrito
# el precio se saca de la lista del backend y no del navegador,
# asi nadie puede cambiar el precio desde la ui
def calcular_monto(productos_carrito):
    monto = 0
    for item in productos_carrito:
        producto = buscar_producto_por_id(item.id)
        if producto is None:
            raise Exception(f"El producto {item.id} no existe")
        monto = monto + producto["precio"] * item.cantidad
    return monto


# crea la transaccion en webpay
# devuelve el token y la url del formulario de pago
def generar_link_de_pago(buy_order: str, session_id: str, amount: int, return_url: str):
    return tx.create(buy_order, session_id, amount, return_url)


# confirma el pago con el token que webpay devolvio en la url de retorno
# devuelve el resultado: status, amount, buy_order, authorization_code, etc
def confirmar_pago(token_ws: str):
    return tx.commit(token_ws)
