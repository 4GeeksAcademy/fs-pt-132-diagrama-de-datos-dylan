from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean,ForeignKey,Text
from sqlalchemy.orm import Mapped, mapped_column,relationship
from typing import List
db = SQLAlchemy()

class Follower(db.Model):
    __tablename__ = "follower"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_from_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user_to_id: Mapped[int] = mapped_column(ForeignKey("user.id"))

    user_from: Mapped["User"] = relationship( foreign_keys=[user_from_id],back_populates="following")
    user_to: Mapped["User"] = relationship( foreign_keys=[user_to_id],back_populates="followers")
class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    
    comment: Mapped[List['Comment']] = relationship(back_populates="user")
    
    post:  Mapped[List['Post']] = relationship(back_populates="author")
    
    following:  Mapped[List['Follower']] = relationship(foreign_keys="Follower.user_from_id", back_populates="user_from")
    followers:Mapped[List['Follower']] = relationship(foreign_keys="Follower.user_to_id",back_populates="user_to")

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }
class Comment (db.Model):
    __tablename__ = "comment"
    id: Mapped[int] = mapped_column(primary_key=True)
    commentext: Mapped[str] = mapped_column(String(120))
    
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    user: Mapped['User'] = relationship(back_populates="comment")
    
    post_id:Mapped[int] = mapped_column(ForeignKey('post.id'))
    post: Mapped['Post'] = relationship(back_populates="comment")

    
    
    def serialize(self):
        return {
            "id": self.id,
            "comment": self.commentext,
            # do not serialize the password, its a security breach
        }

class Post (db.Model) :
     __tablename__ = "post"
     id: Mapped[int] = mapped_column(primary_key=True)
     title: Mapped[str] = mapped_column(String(20), nullable=False)
     content: Mapped[str] = mapped_column(Text, nullable=False)
     
     user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
     author:  Mapped['User'] = relationship(back_populates="post")
     
     comment:Mapped[List['Comment']]= relationship(back_populates="post")
     
     media:Mapped[List['Media']]= relationship(back_populates="post")

class Media (db.Model) :
     __tablename__ = "media"
     id: Mapped[int] = mapped_column(primary_key=True)
     url: Mapped[str] = mapped_column(Text)
     
     post_id: Mapped[int]= mapped_column(ForeignKey('post.id'),nullable=False)
     post: Mapped['Post'] = relationship(back_populates="media")