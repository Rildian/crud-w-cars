from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.database import get_session
from models.cars import Cars
from schemas.schemas import CarList, CarSchema

router = APIRouter(prefix="/api/v1/cars", tags=["cars"])


@router.post(
    path="/create-cars",
    response_model=CarSchema,
    status_code=status.HTTP_201_CREATED
)
def create_cars(car: CarSchema,
                session: Session = Depends(get_session)) -> CarSchema:
    car = Cars(**car.model_dump())
    session.add(car)
    session.commit()
    session.refresh(car)
    return car


@router.get(
    path="/get-car-info",
    response_model=CarList,
    status_code=status.HTTP_200_OK
)
def list_cars(session: Session = Depends(get_session)) -> dict:
    query = session.scalars(select(Cars))
    cars = query.all()

    if not cars:
        raise HTTPException(status_code=400, detail="No cars registered.")

    return {
        "cars": cars
        }
