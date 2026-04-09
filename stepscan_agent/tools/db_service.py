from typing import Dict, Any, List, Optional
import datetime

class StepScanDatabase:
    def __init__(self):
        self.sessions = {}
    
    def save_analysis(self, session_id: str, pressure_data: Dict, diagnosis: Dict, exercises: List) -> str:
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        record = {
            "timestamp": datetime.datetime.now().isoformat(),
            "pressure_data": pressure_data,
            "diagnosis": diagnosis,
            "exercises": exercises
        }
        self.sessions[session_id].append(record)
        return f"Analysis saved for session {session_id}"
    
    def get_history(self, session_id: str) -> List[Dict]:
        return self.sessions.get(session_id, [])
    
    def get_latest_analysis(self, session_id: str) -> Optional[Dict]:
        history = self.sessions.get(session_id, [])
        return history[-1] if history else None

db = StepScanDatabase()