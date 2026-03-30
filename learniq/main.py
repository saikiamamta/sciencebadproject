import os
import sys

# Support running as a module or direct script:
#  - python3 -m learniq.main
#  - python3 learniq/main.py (from repo root)
if __package__ is None:
    package_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if package_root not in sys.path:
        sys.path.insert(0, package_root)

try:
    from learniq.tutor import Tutor
except ModuleNotFoundError:
    # Fallback for the case of direct script execution with missing PYTHONPATH
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from learniq.tutor import Tutor


def main():
    print("LearnIQ Class 8 Science Tutor")
    student_name = input("Enter student name: ")
    tutor = Tutor()
    tutor.run_tutor_session(student_name)


if __name__ == "__main__":
    main()
