from pydantic import BaseModel, Field

class User_reg(BaseModel):
    login: str = Field(min_length=5, max_length=48)
    password: str = Field(min_length=8, max_length=255)
    model_config = {"from_attributes": True}

class User_req_resp(BaseModel):
    login: str