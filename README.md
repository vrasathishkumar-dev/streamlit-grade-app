# 🎓 Streamlit Grade Evaluator Application

A modern, interactive **Streamlit web application** designed to evaluate numerical student scores, perform input validation, dynamically assign letter grades, and present rich visual feedback. The project includes a complete **automated Playwright testing suite** that validates UI behaviors across multiple test scenarios and automatically saves visual screenshot evidence.

---

## 📌 Features

- **Interactive Score Evaluator**: Accepts decimal and integer numerical scores via a Streamlit number input widget.
- **Input Validation**: Automatically catches out-of-bounds scores (`< 0` or `> 100`) and displays informative warning cards with range guidance.
- **Custom CSS UI/UX Styling**:
  - **Gradient Header Card**: Sleek dark-mode header with modern typography.
  - **Dynamic Grade Badges**: Color-coded badges for grades **A**, **B**, **C**, **D**, and **F**.
  - **Visual Score Gauge**: Real-time progress bar rendering score percentage.
  - **Performance Metrics Breakdown**: Side-by-side metric cards showing Score Entered, Letter Grade, and Result Status (`PASSED ✅` / `FAILED ❌`).
- **End-to-End Automated Testing**: Playwright test script (`test_grade_app_playwright.py`) verifies all 7 test scenarios headlessly and archives screenshots in `screenshots/`.

---

## 📊 Grading Scale Criteria

| Score Range | Letter Grade | Performance Feedback | Result Status | Theme Color |
| :--- | :---: | :--- | :---: | :---: |
| **90.0 – 100.0** | **A** | Excellent / Outstanding Performance! 🌟 | `PASSED` | Emerald Green (`#10B981`) |
| **80.0 – 89.9** | **B** | Very Good / Great Job! 👍 | `PASSED` | Vibrant Blue (`#3B82F6`) |
| **70.0 – 79.9** | **C** | Good / Satisfactory Effort! 👌 | `PASSED` | Warm Amber (`#F59E0B`) |
| **60.0 – 69.9** | **D** | Pass / Needs Improvement ⚠️ | `PASSED` | Vibrant Orange (`#F97316`) |
| **0.0 – 59.9** | **F** | Fail / Keep Trying! ❌ | `FAILED` | Coral Red (`#EF4444`) |
| **`< 0` or `> 100`** | **N/A** | Out-of-bounds error message | `ERROR` | Warning Yellow |

---

## 📁 Repository Structure

```
StreamlitGradeApp/
├── grade_app.py                   # Main Streamlit web application
├── test_grade_app_playwright.py   # Automated Playwright test runner & screenshot generator
├── README.md                      # Project documentation
└── screenshots/                   # Generated automated test screenshots
    ├── 1_invalid_high.png         # Out-of-bounds test (105.0)
    ├── 2_invalid_low.png          # Out-of-bounds test (-15.0)
    ├── 3_grade_A.png              # Grade A test (95.0)
    ├── 4_grade_B.png              # Grade B test (85.0)
    ├── 5_grade_C.png              # Grade C test (75.0)
    ├── 6_grade_D.png              # Grade D test (65.0)
    └── 7_grade_F.png              # Grade F test (45.0)
```

---

## 🚀 Getting Started

### Prerequisites

Ensure Python 3.8+ is installed along with the required Python libraries:

```bash
pip install streamlit playwright
playwright install chromium
```

### 1. Running the Streamlit Web Application

To launch the web interface locally:

```bash
streamlit run grade_app.py
```

The application will automatically launch in your default web browser at `http://localhost:8501`.

### 2. Running Automated Playwright Tests

The automated test script will automatically detect if the Streamlit app is running (or spawn a headless background instance), execute all test cases, verify assertions, and save full-page screenshots to the `screenshots/` directory:

```bash
python test_grade_app_playwright.py
```

#### Test Suite Output Example:
```text
✅ Streamlit app is already running on http://localhost:8501

🎭 Running Playwright Automation Tests & Screenshot Capture...
🌐 Navigating to http://localhost:8501...

🧪 Testcase [1/7]: Invalid_Score_High (Score: 105.0)
📸 Screenshot saved: .../screenshots/1_invalid_high.png
✅ Test PASSED: Invalid_Score_High

...

🎉 All Playwright automated tests completed successfully!
```

---

## 🧪 Test Scenarios & Screenshots

| # | Test Scenario | Score | Expected Behavior | Captured Screenshot |
|---|---|:---:|---|---|
| 1 | `Invalid_Score_High` | `105.0` | Displays invalid grade error alert & range info | `screenshots/1_invalid_high.png` |
| 2 | `Invalid_Score_Low` | `-15.0` | Displays invalid grade error alert & range info | `screenshots/2_invalid_low.png` |
| 3 | `Grade_A` | `95.0` | Renders Grade **A** badge & Excellent status | `screenshots/3_grade_A.png` |
| 4 | `Grade_B` | `85.0` | Renders Grade **B** badge & Great Job status | `screenshots/4_grade_B.png` |
| 5 | `Grade_C` | `75.0` | Renders Grade **C** badge & Satisfactory status | `screenshots/5_grade_C.png` |
| 6 | `Grade_D` | `65.0` | Renders Grade **D** badge & Pass status | `screenshots/6_grade_D.png` |
| 7 | `Grade_F` | `45.0` | Renders Grade **F** badge & Fail status | `screenshots/7_grade_F.png` |

---

## 📄 License

This project is licensed under the MIT License.
