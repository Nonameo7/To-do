"""
User
id
name
surname
username
password
phone_number
email
date_of_birth
reg_date


UserTask
id
title
description
is_done
priority
uid
reg_date

"""
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, autoincrement=True, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    phone_number = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    date_of_birth = Column(String)
    reg_date = Column(DateTime, default=datetime.now())


class UserTask(Base):
    __tablename__ = 'usertasks'
    id = Column(Integer, autoincrement=True, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    is_done = Column(Boolean, default=False)
    priority = Column(String, default='medium')
    uid = Column(Integer, ForeignKey('users.id'))
    reg_date = Column(DateTime, default=datetime.now())


    user_fk = relationship('User', lazy='subquery')




