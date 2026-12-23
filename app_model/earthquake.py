class Earthquake:
    def __init__(self, place, event_type, magnitude):
        self.place = place
        self.event_type = event_type
        self.magnitude = magnitude

    def is_strong(self):
        return self.magnitude >= 5.0