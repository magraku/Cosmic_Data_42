from enum import Enum
from pydantic import BaseModel
from pydantic import Field
from pydantic import model_validator
from pydantic import ValidationError
from datetime import datetime
from typing import Optional


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def check_rules(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError(
                "Contact ID must start with 'AC' (Alien Contact)"
                )
        if self.contact_type == "physical" and not self.is_verified:
            raise ValueError(
                "Physical contact reports must be verified"
            )
        if self.contact_type == "telepathic" and self.witness_count < 3:
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        elif self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages"
            )
        return self

    def show(self) -> None:
        print(f"ID: {self.contact_id}")
        print(f"Type: {self.contact_type.value}")
        print(f"Location: {self.location}")
        print(f"Signal: {self.signal_strength}/10")
        print(f"Duration: {self.duration_minutes} minutes")
        print(f"Witnesses: {self.witness_count}")
        print(f"Message: '{self.message_received}'")


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")
    try:
        saturnino = AlienContact(
            contact_id="AC_Saturnino", timestamp=datetime.now(),
            location="Paris",
            contact_type=ContactType.PHYSICAL, signal_strength=9.0,
            duration_minutes=88, witness_count=4,
            message_received="Greetings from Saturnino",
            is_verified=True
            )
        saturnino.show()
    except ValidationError as e:
        print(e)

    print("======================================")
    print("Expected validation error:")
    try:
        AlienContact(
            contact_id="ACXY123", timestamp=datetime.now(),
            location="Paris",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=9.0,
            duration_minutes=88, witness_count=1,
            message_received="", is_verified=True
            )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
