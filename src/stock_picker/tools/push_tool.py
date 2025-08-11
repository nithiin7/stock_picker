from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import os
import requests
import logging

logger = logging.getLogger(__name__)

class PushNotification(BaseModel):
    """A message to be sent to the user"""
    message: str = Field(..., description="The message to be sent to the user.")

class PushNotificationTool(BaseTool):
    name: str = "Send a Push Notification"
    description: str = (
        "This tool is used to send a push notification to the user."
    )
    args_schema: Type[BaseModel] = PushNotification

    def _run(self, message: str) -> str:
        try:
            pushover_user = os.getenv("PUSHOVER_USER")
            pushover_token = os.getenv("PUSHOVER_TOKEN")
            
            if not pushover_user or not pushover_token:
                logger.warning("Push notification credentials not configured. Skipping notification.")
                return '{"notification": "skipped", "reason": "credentials_not_configured"}'
            
            pushover_url = "https://api.pushover.net/1/messages.json"
            
            logger.info(f"Sending push notification: {message}")
            
            payload = {
                "user": pushover_user, 
                "token": pushover_token, 
                "message": message,
                "title": "Stock Picker Decision"
            }
            
            response = requests.post(pushover_url, data=payload, timeout=10)
            response.raise_for_status()
            
            logger.info("Push notification sent successfully")
            return '{"notification": "sent", "status": "success"}'
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to send push notification: {e}")
            return '{"notification": "failed", "error": "request_error"}'
        except Exception as e:
            logger.error(f"Unexpected error sending push notification: {e}")
            return '{"notification": "failed", "error": "unexpected_error"}'