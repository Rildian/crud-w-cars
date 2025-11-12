from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
import asyncio
from database.database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from models.cars import Cars
from schemas.schemas import CarList, CarPartialUpdate, CarPublic, CarSchema

router = APIRouter(prefix="/api/v1/cars", tags=["cars"])


@router.post(
    path="/create-cars",
    response_model=CarSchema,
    status_code=status.HTTP_201_CREATED
)
async def create_cars(car: CarSchema,
                session: AsyncSession = Depends(get_session)) -> CarSchema:
    
    car = Cars(**car.model_dump())
    session.add(car)
    await session.commit()
    await session.refresh(car)
    return car


@router.get(
    path="/get-car-info",
    response_model=CarList,
    status_code=status.HTTP_200_OK
)
async def list_cars(session: AsyncSession = Depends(get_session),
              offset: int = 0,
              limit: int = 100
              ) -> CarList:
    result = await session.execute(select(Cars).offset(offset).limit(limit))
    cars = result.scalars().all()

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
async def get_car(
    car_id: int,
    session: AsyncSession = Depends(get_session)
) -> CarPublic:
    result = await session.execute(select(Cars).where(Cars.id == car_id))
    car_db = result.scalar_one_or_none()
    
    if not car_db:
        raise HTTPException(status_code=404, detail="Car not found.")

    return car_db


@router.put(
    path="/edit-car-{car_id}",
    response_model=CarPublic,
    status_code=status.HTTP_200_OK
)
async def edit_car(
    car_id: int,
    car: CarSchema,
    session: AsyncSession = Depends(get_session)
) -> CarPublic:

    result = await session.execute(select(Cars).where(Cars.id==car_id))
    car_db = result.scalar_one_or_none()

    if not car_db:
        raise HTTPException(status_code=404, detail="Car not found")

    for field, value in car.model_dump().items():
        setattr(car_db, field, value)

    await session.commit()
    await session.refresh(car_db)

    return car_db


@router.patch(
    path="/edit-only-one-feature-{car_id}",
    response_model=CarPublic,
    status_code=status.HTTP_200_OK
)
async def patch_car(
    car_id: int,
    car_update: CarPartialUpdate,
    session: AsyncSession = Depends(get_session)
) -> CarPublic:
    result = await session.execute(select(Cars).where(Cars.id==car_id))
    car_db = result.scalar_one_or_none()

    if not car_db:
        raise HTTPException(status_code=404, detail="Car not found.")

    car_dict = {k: v
                for k, v in
                car_update.model_dump(exclude_unset=True).items()
                }

    for field, value in car_dict.items():
        setattr(car_db, field, value)

    await session.commit()
    await session.refresh(car_db)

    return car_db


@router.delete(
    path="/delete-{car_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_car(
    car_id: int,
    session: AsyncSession = Depends(get_session)
) -> None:
    result = await session.execute(select(Cars).where(Cars.id==car_id))

    car_db = result.scalar_one_or_none()
    
    if not car_db:
        raise HTTPException(status_code=404, detail="Car not found.")

    await session.delete(car_db)
    await session.commit()
