from dataclasses import dataclass
import json

@dataclass
class TeamAdoption:
    team: str
    eligible_users: int
    active_users: int
    trained_users: int
    weekly_tasks_automated: int = 0

    def validate(self):
        if self.eligible_users <= 0:
            raise ValueError("eligible_users must be positive")
        if self.active_users > self.eligible_users or self.trained_users > self.eligible_users:
            raise ValueError("active and trained users cannot exceed eligible users")

def adoption_rate(record):
    record.validate()
    return round(record.active_users / record.eligible_users, 3)

def training_rate(record):
    record.validate()
    return round(record.trained_users / record.eligible_users, 3)

def health_score(record):
    """Adoption weighted above training; training alone is not value."""
    return round(0.7 * adoption_rate(record) + 0.3 * training_rate(record), 3)

def at_risk_teams(records, threshold=0.45):
    return [{"team": r.team, "health": health_score(r),
             "action": "coaching_and_champion_support" if training_rate(r) < 0.6
                       else "workflow_redesign_review"}
            for r in records if health_score(r) < threshold]

if __name__ == "__main__":
    demo = [TeamAdoption("Service operations", 120, 84, 96, 1400),
            TeamAdoption("Finance", 80, 24, 40, 180),
            TeamAdoption("Supply chain", 60, 45, 54, 620)]
    print(json.dumps({"health": {r.team: health_score(r) for r in demo},
                      "at_risk": at_risk_teams(demo)}, indent=2))
