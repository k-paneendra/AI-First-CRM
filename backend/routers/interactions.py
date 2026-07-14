from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models
import schemas

from database import get_db

router = APIRouter(
    prefix="/interactions",
    tags=["Interactions"]
)


@router.post("/")
def create_interaction(
    interaction: schemas.InteractionCreate,
    db: Session = Depends(get_db)
):

    obj = models.Interaction(
        customer=interaction.customer,
        channel=interaction.channel,
        summary=interaction.summary,
        sentiment="Pending"
    )

    db.add(obj)
    db.commit()
    db.refresh(obj)

    return obj


@router.get("/")
def get_interactions(db: Session = Depends(get_db)):
    return db.query(models.Interaction).all()