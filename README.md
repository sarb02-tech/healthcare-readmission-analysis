# Healthcare Readmission Analysis

## Project Overview
This project analyzes hospital readmission patterns using diabetic patient data.  
Goal: Identify key factors that contribute to patient readmission and provide actionable insights for hospitals.

## Dataset
- Source: Diabetic patient data (CSV format)  
- Location: `data/diabetic_data.csv`  
- Key Columns:
  - `patient_nbr` → unique patient ID
  - `race`, `gender`, `age` → demographics
  - `time_in_hospital` → length of stay
  - `num_medications`, `num_lab_procedures` → treatment intensity
  - `readmitted` → target variable (`NO`, `<30`, `>30`)
  - Other columns: `weight`, `payer_code`, `medical_specialty`, `diag_1`, `diag_2`, `diag_3`, `A1Cresult`, `max_glu_serum`  

**Note:** Missing values handled using `fillna` for categorical variables (`Unknown` / `Not Tested`).


## Project Structure

**Tip:** Helps reviewer see **organization / professionalism**  

---

### 4️⃣ Steps Performed
```markdown
## Steps Performed

### 1. Data Loading & Cleaning
- Loaded CSV with Pandas
- Handled missing values:
  - Categorical columns → "Unknown"
  - Lab results → "Not Tested"

### 2. Exploratory Data Analysis (EDA)
- Checked distributions of age, gender, race, hospital stay
- Visualized readmission counts across demographics
- Boxplots and histograms for numerical variables

### 3. Feature Analysis
- **Numerical correlation**: Identify numeric features correlated with readmission
- **Categorical analysis**: Crosstab (%) of gender, age, race vs readmission
- **Visualizations**:
  - Boxplots for `time_in_hospital` and `num_medications`
  - Heatmap for numeric correlations

### 4. Insights
1. Longer hospital stay → higher readmission risk
2. Age group 70–80 → highest readmission → targeted intervention
3. Female patients slightly higher readmission than males
4. More medications → higher readmission probability
5. Missing lab results → potential risk unknown → follow-up needed
6. Certain payer types → readmission patterns

### 5. Optional: Predictive Modeling
- Target variable: `readmitted_num` (NO=0, >30=1, <30=2)
- Models: Logistic Regression, Random Forest, XGBoost
- Predict high-risk patients → proactive care

## Tools & Libraries
- Python 3.14.2
- Pandas → data manipulation
- NumPy → numerical computations
- Matplotlib & Seaborn → visualization
- Jupyter Notebook → step-by-step exploration


## Project Outcome
- Provides actionable insights for hospitals
- Identifies high-risk patient groups
- Supports data-driven decision making for healthcare providers

## License
This project is for educational & portfolio purposes.

# Initial analysis performed in Jupyter Notebook. Script version under refinement.
