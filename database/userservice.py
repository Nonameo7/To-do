from database import get_db
from database.models import User
from schemas import UserSchema

def create_user_db(user:UserSchema) -> bool:
    db = next(get_db())
    user_data = user.model_dump()
    new_user = User(**user_data)
    db.add(new_user)
    db.commit()
    return True

def get_all_or_exact_user_db(uid: int = 0):
    db = next(get_db())

    if uid:
        user = db.query(User).filter_by(id=uid).first()
        return user if user else False

    return db.query(User).all()



def update_user(uid:int, change_info:str, new_info) -> bool:
    db = next(get_db())

    exact_user = db.query(User).filter_by(id=uid).first()
    if not exact_user:
        return False


    if change_info == 'name':
            exact_user.name = new_info
    elif change_info == 'surname':
            exact_user.surname = new_info
    elif change_info == 'email':
            exact_user.email = new_info
    elif change_info == 'password':
            exact_user.password = new_info
    elif change_info == 'username':
            exact_user.username = new_info
    elif change_info == 'date_of_birth':
            exact_user.date_of_birth = new_info
    else:
        return False

    db.commit()
    return True


def delete_user(uid: int) -> bool:
    db = next(get_db())

    user = db.query(User).filter_by(id=uid).first()
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True