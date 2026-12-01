# rutas de compras con webpay, protegidas con token (sirve el token de la ui)

from fastapi import APIRouter, Depends, HTTPException, status

from middlewares.validacion_token import validar_token
from models.Compra import Compra
from models.TokenWebpay import TokenWebpay
from services.webpayService import calcular_monto, confirmar_pago, generar_link_de_pago

router = APIRouter(
    prefix="/api/v1/compras",
    tags=["compras"],
    dependencies=[Depends(validar_token)],
)


# recibe el carrito, calcula el total y pide a webpay el link de pago
# responde: { "token": "...", "url": "..." }
@router.post("/generar-link-pago")
def crear_link_de_pago(compra: Compra):
    try:
        monto = calcular_monto(compra.productos)
        respuesta = generar_link_de_pago(compra.ordenDeCompra, compra.idSesion, monto, compra.urlRetorno)
        # se agrega el monto para que la ui lo pueda mostrar
        respuesta["monto"] = monto
        return respuesta
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


# recibe el token_ws y le pregunta a webpay como termino el pago
# si status es AUTHORIZED y response_code es 0 el pago fue aprobado
@router.post("/confirmar-pago")
def confirmar_pago_realizado(token_data: TokenWebpay):
    try:
        return confirmar_pago(token_data.tokenWebpay)
    except Exception as e:
        # por ejemplo si el token no existe o ya fue confirmado antes
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
