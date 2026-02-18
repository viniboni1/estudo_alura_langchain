from pydantic import Field, BaseModel

class Destination(BaseModel):
    city:str = Field(description="The recomendation city to visit")
    reason:str = Field(description="The reason why this city is worth visiting")

class Restaurant(BaseModel):
    city:str = Field(description="The recomendation city to visit")
    restaurant:str = Field(description="Recommended restaurants in the city")
    