from fastapi.security import OAuth2PasswordBearer
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from ..database import get_db
from .. import models,schemas
from ..auth import (hash_password,verify_password,create_access_token,get_current_user)

from ..services.activity_service import create_activity_log


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/signup",response_model=schemas.UserResponse)
def signup(
    user:schemas.UserCreate,
    db:Session = Depends(get_db)
):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"

        )
    hashed_password = hash_password(user.password)
    new_user = models.User(
        full_name=user.full_name,
        email=user.email,
        hashed_password=hashed_password,
        role=user.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login",response_model=schemas.Token)
def login(
    from_data: OAuth2PasswordRequestForm= Depends(),
    db:Session = Depends(get_db)
    
):
    db_user = db.query(models.User).filter(models.User.email == from_data.username).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )
    if not verify_password(from_data.password,db_user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="invalid email or password"
        )

    create_activity_log(
        db=db,
        user_id=db_user.id,
        action="User Login",
        entity_type="User",
        entity_id=db_user.id,
        description=f"User '{db_user.email}' logged in."
    )
    
    access_token=create_access_token({"user_id":db_user.id})
    return{
        "access_token": access_token,
        "token_type":"bearer"
    }

@router.get("/me",response_model=schemas.UserResponse)
def get_me(
    current_user: models.User = Depends(get_current_user)
):
    return current_user

