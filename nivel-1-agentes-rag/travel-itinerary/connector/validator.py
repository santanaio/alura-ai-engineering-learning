from pydantic import BaseModel, Field


class LocationValidator(BaseModel):
    city: str = Field("Recommended city")
    reason: str = Field("What is the reason to travel to this city")


class RestaurantValidator(BaseModel):
    city: str = Field("Recommended city")
    restaurant: str = Field("Recommended restaurants in the city")
