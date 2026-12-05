from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.user import User
from app.schemas.user import UserCreate
from app.schemas.auth import LoginRequest

from app.repositories.user_repository import UserRepository

from app.core.security import create_access_token, verify_password, hash_password

from app.core.exceptions import EmailAlreadyExistsError, InvalidCredentialsError, InactiveUserError


class AuthService:

    def __init__(self, db: Session):

        self.db = db
        self.user_repository = UserRepository(db)

    # register new user
    def register(self, data: UserCreate) -> User:

        email = str(data.email).lower() 

        existing_user = self.user_repository.get_by_email(email)

        if existing_user:
            raise EmailAlreadyExistsError()

        user = User(
            name=data.name,
            email=email,
            password=hash_password(data.password),
            is_active=True,
        )

        try:

            self.user_repository.create(user)

            self.db.commit()

            self.db.refresh(user)

            return user
        
        except IntegrityError:

            self.db.rollback()

            if self.user_repository.get_by_email(email):
                raise EmailAlreadyExistsError()
            
            raise
        except Exception:

            self.db.rollback()

            raise
    
    # login user and return access token
    def login(self, data: LoginRequest) -> str:

        email = str(data.email).lower()

        user = self.user_repository.get_by_email(email)

        if not user:
            raise InvalidCredentialsError()

        if not verify_password(data.password, user.password):
            raise InvalidCredentialsError()

        if not user.is_active:
            raise InactiveUserError()

        return create_access_token(user.id)
