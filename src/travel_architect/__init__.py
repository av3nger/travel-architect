from pathlib import Path
import json

def get_activities() -> list:
	file_path = Path(__file__).resolve().parents[2] / "fixtures/activities.json"
	return json.loads(file_path.read_text(encoding="utf-8"))

def group_cost(price_cents: int, travelers: int) -> int:
	return price_cents * travelers

def index_activities(activities: list) -> dict:
	indexed_activities = {}

	for activity in activities:
		if activity["id"] not in indexed_activities:
			indexed_activities[activity["id"]] = activity
		else:
			raise ValueError(f"Duplicate activity ID: {activity["id"]}")

	return indexed_activities

def format_activities(activities: list, category: str, travelers: int) -> dict:
	indexed_activities = index_activities(activities)

	formatted_activities = {
		activity_id: {
			"name": activity["name"],
			"group_cost_cents": group_cost(activity["cost_cents"], travelers)
		}
		for activity_id, activity in indexed_activities.items()
		if activity["category"] == category
	}

	return formatted_activities

def main() -> None:
	activities = get_activities()
	print(json.dumps(format_activities(activities, "culture", 2), indent=2))
