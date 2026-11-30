from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repo import UserRepo
from app.repositories.room_types_repo import RoomTypesRepo
from app.models.user_models import User
from app.models.rooms_models import RoomType
from app.repositories.rooms_repo import RoomRepo
from app.models.rooms_models import Room
from app.core.security import get_password_hash
from app.core.database import async_session_maker
import asyncio
from app.core.settings import settings

async def create_admin(session: AsyncSession):

    user_repo = UserRepo(session=session)

    amdin = await user_repo.get_user_by_login(user_login="Conf2027") 

    if not amdin :

        new_admin = User(
            login="Conf2027",
            hashed_password=get_password_hash(settings.ADMIN_PASSWORD),
            full_name="Админ",
            email=settings.ADMIN_EMAIL,
            phone=settings.ADMIN_PHONE,
            role="admin"
        )

        await user_repo.add_new_user(user=new_admin)

async def create_initial_room_types(session: AsyncSession):

    room_types_repo = RoomTypesRepo(session=session)

    init_types = [
        "аудитория",
        "коворкинг",
        "кинозал"
    ]


    for type in init_types:

        room_type = await room_types_repo.get_room_type(room_type=type)



        if not room_type:
            new_room_type = RoomType(
                name=type
            )

            await room_types_repo.create_new_room_type(room_type=new_room_type)

async def create_initial_rooms(session: AsyncSession):

    room_repo = RoomRepo(session=session)
    room_types_repo = RoomTypesRepo(session=session)

    init_rooms = [

        {
            "name": "Вега зал 1",
            "room_type": "кинозал"
        },
        {
            "name": "Workki",
            "room_type": "коворкинг"
        },
        {
            "name": "МФТИ аудитория 245",
            "room_type": "аудитория"
        }

    ]


    for room in init_rooms:

        db_room = await room_repo.get_room_by_name(name=room["name"])

        db_type = await room_types_repo.get_room_type(room_type=room["room_type"])
        
        if not db_room and db_type:

            new_room = Room(
                name=room["name"],
                room_type_id=db_type.id
            )
        
            await room_repo.create_new_room(room=new_room)

async def initialization():

    async with async_session_maker() as session:
        async with session.begin():
            await create_admin(session)
            await create_initial_room_types(session)
            await create_initial_rooms(session)

if __name__ == "__main__":
    asyncio.run(initialization())