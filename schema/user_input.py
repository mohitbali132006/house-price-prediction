from typing import Annotated, Literal, Optional
from pydantic import BaseModel, Field

class HousePriceInput(BaseModel):
    longitude: Annotated[
        float,
        Field(..., ge=-180.0, le=180.0, description="Longitude coordinate of the block group"),
    ]
    latitude: Annotated[
        float,
        Field(..., ge=-90.0, le=90.0, description="Latitude coordinate of the block group"),
    ]
    housing_median_age: Annotated[
        int,
        Field(..., gt=0, description="Median age of a house within a block (in years)"),
    ]
    total_rooms: Annotated[
        int,
        Field(..., gt=0, description="Total number of rooms within a block"),
    ]
    total_bedrooms: Annotated[
        Optional[float],
        Field(default=None, gt=0, description="Total number of bedrooms within a block (nullable)"),
    ]
    population: Annotated[
        int,
        Field(..., gt=0, description="Total number of people residing within a block"),
    ]
    households: Annotated[
        int,
        Field(..., gt=0, description="Total number of households within a block"),
    ]
    median_income: Annotated[
        float,
        Field(..., gt=0, description="Median income for households within a block (in tens of thousands of USD)"),
    ]
    ocean_proximity: Annotated[
        Literal["<1H OCEAN", "NEAR OCEAN", "NEAR BAY", "INLAND", "ISLAND"],
        Field(..., description="Location of the house with respect to the ocean/sea"),
    ]
    