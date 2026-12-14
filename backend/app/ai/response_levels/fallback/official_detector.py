import re
from typing import Tuple, Optional

class OfficialDetector:
    """
    Identifies questions requiring verified institutional information.
    If the question reaches here, it means Level 1 (Knowledge Base) lacked the answer.
    """
    CATEGORIES = {
        "Admissions": {"admission", "apply", "enroll", "cutoff", "eligibility", "intake"},
        "Fees": {"fee", "fees", "tuition", "cost", "payment", "challan"},
        "Departments": {"hod", "head of department", "dean", "principal", "director"},
        "Faculty": {"faculty", "professor", "lecturer", "staff"},
        "Placements": {"placement", "recruit", "salary", "package", "hired"},
        "Timetable": {"timetable", "schedule", "class timing", "period"},
        "Results": {"result", "marks", "grades", "gpa", "cgpa"},
        "Circulars": {"circular", "notice", "announcement", "update"},
        "Events": {"event", "fest", "hackathon", "workshop", "seminar"},
        "Academic Calendar": {"calendar", "holiday", "vacation", "exam date", "semester end"},
        "Rules & Policies": {"rule", "policy", "dress code", "mobile", "ragging"},
        "Scholarships": {"scholarship", "financial aid", "grant"},
        "Hostel & Transport": {"hostel", "bus", "transport", "route", "accommodation"},
        "Attendance": {"attendance", "absent", "condonation"}
    }

    @classmethod
    def detect(cls, question: str) -> Tuple[bool, Optional[str]]:
        clean_q = re.sub(r'[^\w\s]', '', question.lower())
        words = set(clean_q.split())
        
        for category, phrases in cls.CATEGORIES.items():
            for phrase in phrases:
                if phrase in clean_q:
                    if len(phrase.split()) == 1:
                        if phrase in words:
                            return True, category
                    else:
                        return True, category
                        
        return False, None
