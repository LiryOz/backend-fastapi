from pydantic import BaseModel


# token que webpay agrega a la url de retorno (token_ws)
# la ui lo manda para confirmar el pago
class TokenWebpay(BaseModel):
    tokenWebpay: str
