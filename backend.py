import uuid
from datetime import datetime
from typing import List, Dict, Optional, Any

class NotificationManager:
    """
    Professional Manager class for handling notification operations.
    Designed for the Campus Hiring Evaluation backend requirements.
    """

    def __init__(self, data: Optional[List[Dict[str, Any]]] = None):
        # Initialize with provided data or an empty list
        self._notifications: List[Dict[str, Any]] = data if data is not None else []

    def get_by_type(self, notification_type: str) -> List[Dict[str, Any]]:
        """Filters notifications by the Type field."""
        return [n for n in self._notifications if n.get("Type") == notification_type]

    def get_sorted_by_timestamp(self, descending: bool = True) -> List[Dict[str, Any]]:
        """
        Sorts notifications by Timestamp. 
        Expects format: YYYY-MM-DD HH:MM:SS
        """
        try:
            return sorted(
                self._notifications,
                key=lambda x: datetime.strptime(x.get("Timestamp", "2000-01-01 00:00:00"), "%Y-%m-%d %H:%M:%S"),
                reverse=descending
            )
        except ValueError as e:
            # Fallback to original order if parsing fails
            print(f"Error parsing timestamp: {e}")
            return self._notifications

    def add_notification(self, notification_type: str, message: str) -> Dict[str, Any]:
        """Creates a standardized notification record compliant with project requirements."""
        new_entry = {
            "ID": str(uuid.uuid4()),
            "Type": notification_type,
            "Message": message,
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self._notifications.append(new_entry)
        return new_entry

# Campus Hiring Evaluation - Seed Data
if __name__ == "__main__":
    # Data extracted from project requirements
    initial_data = [
        {"ID": "6283218f-ea5a-4b7c-9389-1f2f240d6468", "Type": "Placement", "Message": "CSX Corporation hiring", "Timestamp": "2026-04-22 17:51:18"},
        {"ID": "81589ada-0ad3-4477-9554-f52fb558e09d", "Type": "Event", "Message": "farewell", "Timestamp": "2026-04-22 17:51:06"},
        {"ID": "0005513a-142b-4bbc-8678-eefec65e1ede", "Type": "Result", "Message": "mid-sem", "Timestamp": "2026-04-22 17:50:54"},
        {"ID": "ea836726-c25e-4f21-a72f-544a6af8a37f", "Type": "Result", "Message": "project-review", "Timestamp": "2026-04-22 17:50:42"}
    ]
    
    manager = NotificationManager(initial_data)
    
    # Example Usage for Evaluation
    print("--- Campus Hiring Evaluation Backend Data ---")
    sorted_notifications = manager.get_sorted_by_timestamp(descending=True)
    for n in sorted_notifications:
        print(f"[{n['Timestamp']}] {n['Type'].ljust(10)} | {n['Message']}")
