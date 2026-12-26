class CardMachine:
    def __init__(self, confirm_time=1.0, candidate_timeout=0.3, active_timeout=1.0):
        self.confirm_time = confirm_time
        self.candidate_timeout = candidate_timeout
        self.active_timeout = active_timeout

        self.active_id = None
        self.active_last_seen = None
        self.candidate_id = None
        self.candidate_since = None
        self.candidate_last_seen = None

    def update(self, seen_id, now):
        just_activated = False

        if (self.active_id is not None and
                now - self.active_last_seen >= self.active_timeout):
            self.active_id = None
            self.active_last_seen = None

        if (self.candidate_id is not None and
                now - self.candidate_last_seen >= self.candidate_timeout):

            self.candidate_id = None
            self.candidate_last_seen = None
            self.candidate_since = None

        if (seen_id is not None and
                seen_id != self.active_id and
                seen_id != self.candidate_id):

            self.candidate_id = seen_id          
            self.candidate_since = now

        if seen_id is not None and seen_id == self.candidate_id:
            self.candidate_last_seen = now

        if seen_id is not None and seen_id == self.active_id:
            self.active_last_seen = now

        if (self.candidate_id is not None and
                seen_id == self.candidate_id and
                now - self.candidate_since >= self.confirm_time):

            self.active_id = self.candidate_id 
            self.active_last_seen = now
            self.candidate_id = None
            self.candidate_since = None
            self.candidate_last_seen = None
            just_activated = True

        return self.active_id, just_activated