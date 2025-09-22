from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from src.chains.itinerary_chain import generate_itinerary
from src.utils.logger import get_logger
from src.utils.custom_exception import CustomException


logger = get_logger(__name__)

class TravelPlanner:
    def __init__(self):
        self.messages = []
        self.city = ""
        self.interests = []
        self.itinerary = ""
        logger.info("AI Travel Planner initialized.")

    def set_city(self,city: str):
        """Set the city for the trip."""
        try:
            self.city = city
            self.messages.append(HumanMessage(content=city))
            logger.info(f"City set to: {city}")
        except Exception as e:
            logger.error(f"Error setting city: {e}")
            raise CustomException(f"Failed to set city: {e}") from e

    def set_interests(self,interests_str: str):
        try:
            self.interests = [i.strip() for i in interests_str.split(',')]
            self.messages.append(HumanMessage(content=interests_str))
            logger.info(f"Interest also set")
        except Exception as e:
            logger.error(f"Error setting interests: {e}")
            raise CustomException(f"Failed to set interests: {e}") from e

    def create_itinerary(self):
        """Plan a trip for a given city and interests."""
        try:
            logger.info(f"Generating itinerary for {self.city} with interests: {self.interests}")
            itinerary = generate_itinerary(self.city, self.interests)
            self.itinerary = itinerary
            self.messages.append(AIMessage(content=itinerary))
            logger.info("Itinerary generated successfully.")
            return itinerary
        except Exception as e:
            logger.error(f"Error generating itinerary: {e}")
            raise CustomException(f"Failed to generate itinerary: {e}") from e