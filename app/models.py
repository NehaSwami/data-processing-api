from pydantic import BaseModel

class TransformRequest(BaseModel):
    column_name: str
    operation: str