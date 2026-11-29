
import unittest

from src.course_service import CourseService


class TestCourseService(unittest.TestCase):

    def setUp(self):
        self.course = CourseService(capacity=2)

    def test_enroll_when_seat_available(self):
        result = self.course.enroll("A")

        self.assertEqual(result, "Enrollment successful.")
        self.assertEqual(self.course.enrolled, ["A"])

    def test_waitlist_when_course_full(self):
        self.course.enroll("A")
        self.course.enroll("B")

        result = self.course.enroll("C")

        self.assertEqual(
            result,
            "Course full. Learner added to waitlist."
        )
        self.assertEqual(
            self.course.get_status()["waitlist"],
            ["C"]
        )

    def test_duplicate_enrollment(self):
        self.course.enroll("A")

        result = self.course.enroll("A")

        self.assertEqual(result, "Learner is already enrolled.")
        self.assertEqual(self.course.enrolled, ["A"])

    def test_duplicate_waitlist_request(self):
        self.course.enroll("A")
        self.course.enroll("B")
        self.course.enroll("C")

        result = self.course.enroll("C")

        self.assertEqual(
            result,
            "Learner is already on the waitlist."
        )
        self.assertEqual(
            self.course.get_status()["waitlist"],
            ["C"]
        )

    def test_prerequisite_failure(self):
        result = self.course.enroll(
            "A",
            prerequisite_met=False
        )

        self.assertEqual(result, "Prerequisite not met.")
        self.assertEqual(self.course.enrolled, [])
        self.assertEqual(self.course.waitlist, [])

    def test_fifo_promotion(self):
        self.course.enroll("A")
        self.course.enroll("B")
        self.course.enroll("C")
        self.course.enroll("D")

        self.course.drop("A")

        self.assertEqual(self.course.enrolled, ["B", "C"])
        self.assertEqual(
            self.course.get_status()["waitlist"],
            ["D"]
        )

    def test_invalid_drop(self):
        result = self.course.drop("A")

        self.assertEqual(result, "Learner is not enrolled.")
        self.assertEqual(self.course.enrolled, [])

    def test_repeated_drop(self):
        self.course.enroll("A")
        self.course.drop("A")

        result = self.course.drop("A")

        self.assertEqual(result, "Learner is not enrolled.")
        self.assertEqual(self.course.enrolled, [])

    def test_skip_ineligible_waitlisted_learner(self):
        self.course.enroll("A")
        self.course.enroll("B")
        self.course.enroll("C")
        self.course.enroll("D")

        # Simulate a prerequisite change after waitlisting.
        self.course.waitlist[0]["prerequisite_met"] = False

        self.course.drop("A")

        self.assertEqual(self.course.enrolled, ["B", "D"])
        self.assertEqual(self.course.waitlist, [])

    def test_invalid_learner_id(self):
        result = self.course.enroll("")

        self.assertEqual(result, "Invalid learner ID.")
        self.assertEqual(self.course.enrolled, [])

    def test_invalid_drop_learner_id(self):
        result = self.course.drop("")

        self.assertEqual(result, "Invalid learner ID.")

    def test_invalid_prerequisite_status(self):
        self.course.enroll("A")
        before = self.course.get_status()

        result = self.course.enroll(
            "B",
            prerequisite_met="yes"
        )
        self.assertEqual(result, "Invalid prerequisite status.")
        self.assertEqual(self.course.get_status(), before)

    def test_invalid_course_capacity(self):
        with self.assertRaises(ValueError):
            CourseService(capacity=0)

    def test_capacity_is_never_exceeded(self):
        self.course.enroll("A")
        self.course.enroll("B")
        self.course.enroll("C")
        self.course.enroll("D")

        self.assertLessEqual(
            len(self.course.enrolled),
            self.course.capacity
        )

    def test_invalid_drop_does_not_change_state(self):
        self.course.enroll("A")
        self.course.enroll("B")
        self.course.enroll("C")

        before = self.course.get_status()

        result = self.course.drop("UNKNOWN")

        self.assertEqual(result, "Learner is not enrolled.")
        self.assertEqual(self.course.get_status(), before)

    def test_learner_id_whitespace_is_normalized(self):
        result1 = self.course.enroll(" A ")
        result2 = self.course.enroll("A")

        self.assertEqual(result1, "Enrollment successful.")
        self.assertEqual(result2, "Learner is already enrolled.")
        self.assertEqual(self.course.enrolled, ["A"])

    def test_multiple_ineligible_waitlist_learners_are_skipped(self):
        self.course.enroll("A")
        self.course.enroll("B")
        self.course.enroll("C")
        self.course.enroll("D")
        self.course.enroll("E")

        # Simulate prerequisite status changing after waitlisting.
        self.course.waitlist[0]["prerequisite_met"] = False
        self.course.waitlist[1]["prerequisite_met"] = False

        self.course.drop("A")

        self.assertEqual(self.course.enrolled, ["B", "E"])
        self.assertEqual(
            self.course.get_status()["waitlist"],
            []
        )

if __name__ == "__main__":
    unittest.main()
