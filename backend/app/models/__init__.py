"""
Database models package.

Why this file exists:
- Makes 'models' a proper Python package
- Exports all models for easy importing
- Ensures all models are registered with SQLAlchemy Base

Usage:
    from app import models  # Imports Base, Conversation, Message
    models.Base.metadata.create_all(bind=engine)
"""
from app.database import Base
from app.models.conversation import Conversation
from app.models.message import Message

# Export all models
__all__ = ["Base", "Conversation", "Message"]