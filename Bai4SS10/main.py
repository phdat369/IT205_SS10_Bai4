from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import ShipmentResponse
from crud import get_shipment_by_id

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get(
    "/shipments/{shipment_id}",
    response_model=ShipmentResponse
)
def read_shipment(
    shipment_id: int,
    db: Session = Depends(get_db)
):
    return get_shipment_by_id(db, shipment_id)