from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.database import get_session
from models.cars import Cars
from schemas.schemas import CarList, CarPartialUpdate, CarPublic, CarSchema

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
def list_cars(session: Session = Depends(get_session),
              offset: int = 0,
              limit: int = 100
              ) -> dict:
    query = session.scalars(select(Cars).offset(offset).limit(limit))
    cars = query.all()

    if not cars:
        raise HTTPException(status_code=400, detail="No cars registered.")

    return {
        "cars": cars
        }


@router.get(
    path="/get-the-car-{car_id}",
    response_model=CarPublic,
    status_code=status.HTTP_200_OK
)
def get_car(
    car_id: int,
    session: Session = Depends(get_session)
) -> CarPublic:
    car = session.query(Cars).filter(Cars.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found.")

    return car


@router.put(
    path="/edit-car-{car_id}",
    response_model=CarPublic,
    status_code=status.HTTP_200_OK
)
def edit_car(
    car_id: int,
    car: CarSchema,
    session: Session = Depends(get_session)
) -> CarPublic:

    car_db = session.query(Cars).filter(Cars.id == car_id).first()

    if not car_db:
        raise HTTPException(status_code=404, detail="Car not found")

    for field, value in car.model_dump().items():
        setattr(car_db, field, value)

    session.commit()
    session.refresh(car_db)

    return car_db


@router.patch(
    path="/edit-only-one-feature-{car_id}",
    response_model=CarPublic,
    status_code=status.HTTP_200_OK
)
def patch_car(
    car_id: int,
    car_update: CarPartialUpdate,
    session: Session = Depends(get_session)
) -> CarPublic:
    car = session.query(Cars).filter(Cars.id == car_id).first()

    if not car:
        raise HTTPException(status_code=404, detail="Car not found.")

    car_dict = {k: v
                for k, v in
                car_update.model_dump(exclude_unset=True).items()
                }

    for field, value in car_dict.items():
        setattr(car, field, value)

    session.commit()
    session.refresh(car)

    return car


@router.delete(
    path="/delete-{car_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_car(
    car_id: int,
    session: Session = Depends(get_session)
) -> None:
    car = session.query(Cars).filter(Cars.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found.")

    session.delete(car)
    session.commit()
