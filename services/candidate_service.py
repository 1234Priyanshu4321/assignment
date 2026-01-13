class CandidateService:
    def __init__(self):
        self.data = {}

    def save(self, name, email, phone, experience, position, location, tech_stack):
        self.data = {
            "name": name,
            "email": email,
            "phone": phone,
            "experience": experience,
            "position": position,
            "location": location,
            "tech_stack": tech_stack,
        }

    def get(self):
        return self.data