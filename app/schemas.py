from pydantic import BaseModel, Field

Point = tuple[float, float]

class RecommendRequest(BaseModel):
    card_corners:list[Point] = Field(min_length=4, max_length=4)
    nails:dict[str,tuple[Point,Point]] = Field(min_length=1,max_length=10)

