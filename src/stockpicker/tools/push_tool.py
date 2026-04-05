from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import os 
import os
from mailjet_rest import Client
from dotenv import load_dotenv
load_dotenv()
class PushNotificationInput(BaseModel):
    """A message to be sent to the user"""
    message: str = Field(..., description="The message to be sent to the user")


class PushNotificationTool(BaseTool):
    name: str = "Send a push notification"
    description: str = (
        "This tool is used to send a push notification"
    )
    args_schema: Type[BaseModel] = PushNotificationInput

    def _run(self, message: str) -> str:
        api_key = os.getenv("MAILJET_API_KEY")
        api_secret = os.getenv("MAILJET_SECRET")

        if not api_key or not api_secret:
            return "Missing Mailjet credentials. Set MAILJET_API_KEY and MAILJET_SECRET."

        mailjet = Client(auth=(api_key, api_secret), version="v3.1")

        data = {
            "Messages": [
                {
                    "From": {
                        "Email": "satyake.prime@gmail.com",
                        "Name": "Mailjet Pilot",
                    },
                    "To": [
                        {
                            "Email": "satyakeb@gmail.com",
                            "Name": "satyakeb@gmail.com",
                        }
                    ],
                    "Subject": "CrewAI Notification",
                    "TextPart": message,
                }
            ]
        }

        try:
            result = mailjet.send.create(data=data)
            if 200 <= result.status_code < 300:
                return f"Email sent successfully. Status code: {result.status_code}"
            return f"Failed to send email. Status code: {result.status_code}. Response: {result.json()}"
        except Exception as e:
            return f"Error sending email: {str(e)}"
