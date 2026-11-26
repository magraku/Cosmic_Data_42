from pydantic import BaseModel
from pydantic import Field
from pydantic import ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)

    def show(self) -> None:
        print(f"ID: {self.station_id}")
        print(f"Name: {self.name}")
        print(f"Crew: {self.crew_size} people")
        print(f"Power: {self.power_level}%")
        print(f"Oxygen: {self.oxygen_level}%")
        s = 'Operational' if self.is_operational else 'Not Operational'
        print(f"Status: {s}")


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    valid_test = SpaceStation(
        station_id="ISS001", name="International Space Station",
        crew_size=6, power_level=85.5, oxygen_level=92.3,
        last_maintenance=datetime.now()
        )
    valid_test.show()
    print("\n========================================")
    print("Expected validation error:")
    try:
        SpaceStation(
            station_id="ISS001", name="International Space Station",
            crew_size=26, power_level=89.9, oxygen_level=92.3,
            last_maintenance=datetime.now()
            )
    except ValidationError as e:
        errors_list = e.errors()
        for error in errors_list:
            print(error["msg"])


if __name__ == "__main__":
    main()
