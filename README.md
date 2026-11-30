> **Unreviewed AI-generated prototype.** Passing generated tests does not establish feature completeness or production readiness.

# AI Release Readiness Gate Scorer

This project is a weighted release-gate calculator combining open severities, monthly DDR, and automation pass rates. It is designed to help QA teams make informed decisions about the readiness of software releases.

## How to Run

To run the project locally, you need to have Python installed. Follow these steps:

1. Clone the repository:
   git clone https://github.com/ankita-sathya/ai-release-readiness-gate-scorer.git
   cd ai-release-readiness-gate-scorer

2. Run the project using the following command:
   PYTHONPATH=. pytest -q
   or
   python -m src.main

## Live Trial

You can try the project live at [https://ankita-sathya.github.io/ai-release-readiness-gate-scorer/](https://ankita-sathya.github.io/ai-release-readiness-gate-scorer/).
