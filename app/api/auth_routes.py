# defines the '/login' route for user authentication via jwt
from fastapi import APIRouter
from pydantic import BaseModel
from app.core.security import create_token


router = APIRouter()


class AuthInput(BaseModel):
    username: str
    password: str


@router.post('/login')
def logiin(auth: AuthInput):
    if (auth.username == 'admin') and (auth.password == 'admin'):
        token = create_token({'sub': auth.username})
        return {'access_token': token}

    return {'error': 'Invalid Credentials'}