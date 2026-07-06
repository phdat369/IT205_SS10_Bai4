from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import ShipmentModel

def get_shipment_by_id(db: Session, shipment_id: int):

    shipment = (
        db.query(ShipmentModel)
        .filter(ShipmentModel.id == shipment_id)
        .first()
    )

    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy vận đơn."
        )

    return shipment