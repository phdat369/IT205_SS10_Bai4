from pydantic import BaseModel

class ShipmentResponse(BaseModel):
    id: int
    tracking_code: str
    sender: str
    receiver: str
    status: str

    class Config:
        from_attributes = True