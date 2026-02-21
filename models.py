from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()


class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(150), nullable=False)

    # PQC Keys
    enc_public = db.Column(db.Text, nullable=False)
    enc_private = db.Column(db.Text, nullable=False)
    sig_public = db.Column(db.Text, nullable=False)
    sig_private = db.Column(db.Text, nullable=False)

    sent_messages = db.relationship(
        "Message", back_populates="sender", foreign_keys="Message.sender_id"
    )
    received_messages = db.relationship(
        "Message", back_populates="receiver", foreign_keys="Message.receiver_id"
    )


class Message(db.Model):
    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    kem_ciphertext = db.Column(db.Text, nullable=False)
    ciphertext = db.Column(db.Text, nullable=False)
    nonce = db.Column(db.Text, nullable=False)
    tag = db.Column(db.Text, nullable=False)
    signature = db.Column(db.Text, nullable=False)

    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    sender = db.relationship("User", back_populates="sent_messages", foreign_keys=[sender_id])
    receiver = db.relationship("User", back_populates="received_messages", foreign_keys=[receiver_id])
