from pydantic import BaseModel


class InteractionCreate(BaseModel):
    customer: str
    channel: str
    summary: str


class InteractionResponse(BaseModel):
    id: int
    customer: str
    channel: str
    summary: str
    sentiment: str

    class Config:
        from_attributes = True