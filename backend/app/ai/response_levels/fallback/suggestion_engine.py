class SuggestionEngine:
    """
    Generates useful alternatives and suggestions based on the missing official category.
    """
    SUGGESTIONS = {
        "Admissions": "Suggest checking the official NNRG admissions portal or calling the admissions office.",
        "Fees": "Suggest contacting the accounts department for the exact fee structure or checking the latest fee notification.",
        "Departments": "Offer to identify the HOD if they provide the latest department notice.",
        "Faculty": "Suggest checking the official department page on the website for the current faculty list.",
        "Placements": "Suggest checking the college placement cell notice board, but offer to explain how placement percentages are generally calculated.",
        "Timetable": "Suggest uploading the timetable PDF or sharing the notice so you can explain it. Offer to explain how timetables are generally organized.",
        "Results": "Suggest checking the university/college examination portal.",
        "Circulars": "State that you don't have real-time circular access, but offer to summarize a circular if they paste the text or upload it.",
        "Events": "Suggest checking the college social media pages or student notice boards for live event updates.",
        "Academic Calendar": "Suggest looking at the JNTUH or NNRG official academic calendar PDF.",
        "Rules & Policies": "Suggest referring to the official student handbook.",
        "Scholarships": "Suggest contacting the college scholarship cell or administration block.",
        "Hostel & Transport": "Suggest calling the transport or hostel warden for exact routes/availability.",
        "Attendance": "Suggest logging into the student ERP portal to view real-time attendance."
    }

    @classmethod
    def generate_suggestion(cls, category: str) -> str:
        # Default fallback suggestion if category isn't explicitly mapped
        default = "Suggest checking the official college website or contacting the administration."
        return cls.SUGGESTIONS.get(category, default)
