# ruta de prueba para revisar que el token funciona
# ojo: no esta incluida en main.py, hay que agregarla si se quiere usar

from fastapi import APIRouter, Depends, HTTPException, status

from middlewares.validacion_token import validar_token

router = APIRouter(
    prefix="/api/v1/test",
    tags=["test"],
    dependencies=[Depends(validar_token)],
)

@router.get("")
def test_endpoint():
    return {"message": "Hola hola buenas tardes"}
