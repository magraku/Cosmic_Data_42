from enum import Enum
from pydantic import BaseModel
from pydantic import Field
from pydantic import model_validator
from pydantic import ValidationError
from datetime import datetime


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validator(self) -> "SpaceMission":
        if self.mission_id[0] != 'M':
            raise ValueError(
                'Mission ID must start with \"M\"'
            )
        valid_crew = False
        for member in self.crew:
            if member.rank == "captain" or member.rank == "commander":
                valid_crew = True
        if not valid_crew:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        half_tripulation = len(self.crew) / 2
        exp_membr = 0
        if self.duration_days > 365:
            for member in self.crew:
                if member.years_experience >= 5:
                    exp_membr = exp_membr + 1
            if exp_membr < half_tripulation:
                raise ValueError(
                    "Long missions (> 365 days) need 50%"
                    " experienced crew (5+ years)"
                )
        for member in self.crew:
            if not member.is_active:
                raise ValueError(
                    "All crew members must be active"
                )
        return self

    def show(self) -> None:
        print(f"Mission: {self.mission_name}")
        print(f"ID: {self.mission_id}")
        print(f"Destination: {self.destination}")
        print(f"Duration: {self.duration_days} days")
        print(f"Budget: ${self.budget_millions:.1f}M")
        print(f"Crew size: {len(self.crew)}")
        print("Crew members:")
        for member in self.crew:
            print(
                f"- {member.name} ({member.rank.value})"
                f" - {member.specialization}"
            )


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    m1 = CrewMember(
        member_id="alop8",
        name="Sarah Connor", rank=Rank.COMMANDER,
        age=19, specialization="Mission Command",
        years_experience=7, is_active=True
        )
    m2 = CrewMember(
        member_id="alop69888",
        name="John Smith", rank=Rank.LIEUTENANT,
        age=18, specialization="Navigation",
        years_experience=6, is_active=True
        )
    m3 = CrewMember(
        member_id="alop6888",
        name="Alice Johnson", rank=Rank.OFFICER,
        age=29, specialization="Engineering",
        years_experience=5, is_active=True
        )

    mission1 = SpaceMission(
        mission_id="M2024_MARS", mission_name="Mars Colony Establishment",
        destination="Mars", launch_date=datetime.now(),
        duration_days=900, crew=[m1, m2, m3], mission_status="planned",
        budget_millions=2500
        )
    mission1.show()
    print("=========================================")
    print("Expected validation error:")
    try:
        m1 = CrewMember(
            member_id="alop8",
            name="Sarah Connor", rank=Rank.CADET,
            years_experience=7, is_active=True,
            age=19, specialization="Mission Command",
            )
        m2 = CrewMember(
            member_id="alop69888",
            name="John Smith", rank=Rank.LIEUTENANT,
            age=18, specialization="Navigation",
            years_experience=6, is_active=True
            )
        m3 = CrewMember(
            member_id="alop6888",
            name="Alice Johnson", rank=Rank.OFFICER,
            age=29, specialization="Engineering",
            years_experience=5, is_active=True
            )

        mission1 = SpaceMission(
            mission_id="M2024_MARS", mission_name="Mars Colony Establishment",
            destination="Mars", launch_date=datetime.now(),
            duration_days=900, crew=[m1, m2, m3], mission_status="planned",
            budget_millions=2500
            )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
