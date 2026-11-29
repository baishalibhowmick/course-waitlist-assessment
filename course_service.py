
class CourseService:
    """Manage enrollment and a FIFO waitlist for one course offering."""

    def __init__(self, capacity):
        if (
            not isinstance(capacity, int)
            or isinstance(capacity, bool)
            or capacity <= 0
        ):
            raise ValueError("Capacity must be a positive integer.")

        self.capacity = capacity
        self.enrolled = []
        self.waitlist = []

    def enroll(self, learner_id, prerequisite_met=True):
        """Enroll an eligible learner or add them to the waitlist."""

        if not isinstance(learner_id, str) or not learner_id.strip():
            return "Invalid learner ID."

        if not isinstance(prerequisite_met, bool):
            return "Invalid prerequisite status."

        learner_id = learner_id.strip()

        if learner_id in self.enrolled:
            return "Learner is already enrolled."

        if any(
            item["learner_id"] == learner_id
            for item in self.waitlist
        ):
            return "Learner is already on the waitlist."

        if not prerequisite_met:
            return "Prerequisite not met."

        if len(self.enrolled) < self.capacity:
            self.enrolled.append(learner_id)
            return "Enrollment successful."

        self.waitlist.append({
            "learner_id": learner_id,
            "prerequisite_met": prerequisite_met
        })

        return "Course full. Learner added to waitlist."

    def drop(self, learner_id):
        """Drop an enrolled learner and promote the next eligible learner."""

        if not isinstance(learner_id, str) or not learner_id.strip():
            return "Invalid learner ID."

        learner_id = learner_id.strip()

        if learner_id not in self.enrolled:
            return "Learner is not enrolled."

        self.enrolled.remove(learner_id)
        self._promote_from_waitlist()

        return "Learner dropped successfully."

    def _promote_from_waitlist(self):
        """Promote FIFO learners, skipping ineligible entries."""

        while len(self.enrolled) < self.capacity and self.waitlist:
            next_learner = self.waitlist.pop(0)

            if not next_learner["prerequisite_met"]:
                continue

            learner_id = next_learner["learner_id"]

            if learner_id not in self.enrolled:
                self.enrolled.append(learner_id)

    def get_status(self):
        """Return a snapshot of the current enrollment state."""

        return {
            "capacity": self.capacity,
            "enrolled": list(self.enrolled),
            "waitlist": [
                item["learner_id"]
                for item in self.waitlist
            ]
        }
