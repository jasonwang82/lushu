"""
Lushu - 旅游路书管理系统
A Travel Itinerary Management System
"""

from .models import (
    TravelItinerary,
    DaySchedule,
    Place,
    Transportation,
    Accommodation,
    Activity,
    ActivityType,
    TransportationType
)
from .manager import ItineraryManager

__version__ = "0.1.0"
__all__ = [
    "TravelItinerary",
    "DaySchedule",
    "Place",
    "Transportation",
    "Accommodation",
    "Activity",
    "ActivityType",
    "TransportationType",
    "ItineraryManager"
]
