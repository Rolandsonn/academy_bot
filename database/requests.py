from .session import SessionLocal
from .models import User
from sqlalchemy import select

async def add_user(telegram_id: int, full_name: str):
    async with SessionLocal() as session:
        user = User(
            telegram_id=telegram_id,
            full_name=full_name
        )

        session.add(user)
        await session.commit()

def get_user(telegram_id: int):
    with SessionLocal() as session:
        query = select(User).where(
            User.telegram_id == telegram_id
        )

        return session.scalar(query)
    
def user_exists(telegram_id: int):
    with SessionLocal() as session:
        query = select(User).where(
            User.telegram_id == telegram_id
        )

        return session.scalar(query) is not None

def delete_user(telegram_id: int):
    with SessionLocal() as session:
        user = session.scalar(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        if user:
            session.delete(user)
            session.commit()