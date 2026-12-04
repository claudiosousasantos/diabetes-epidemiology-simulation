# Diabetes Epidemiology Simulation

A Python script that simulates a population of 1,000 adults (age, region, BMI, blood pressure, smoking, and diabetes status) and calculates the standard measures epidemiologists use to describe disease in a population.

## How it works
1. **Simulate a population** with a fixed random seed: three regions with different age profiles (the North is older, the South younger), BMI that rises slightly with age, blood pressure that depends on age, BMI, and smoking, and a diabetes probability that rises with age and BMI
2. **Describe it:** age mean, median, and standard deviation, BMI quartiles, and mean systolic blood pressure
3. **Prevalence** (the share of people who have diabetes) with a 95% confidence interval
4. **Prevalence by age band:** people, cases, and rate for 18-34, 35-49, 50-64, and 65+
5. **Incidence:** new cases among only the people who didn't already have diabetes, per 1,000
6. **Crude vs age-adjusted prevalence by region.** Regions differ in age, so each region's age-specific rates are applied to one common age distribution (direct standardization) to compare them fairly
7. **Risk factors:** the correlation between BMI and blood pressure, the share with systolic BP of 140 or higher, and the prevalence ratio for obese vs non-obese people

## Example results (sample data)

- Diabetes prevalence: 11.2% (95% CI 9.2% to 13.2%), which is 112 of 1,000 people
- By age band: 1.8% (18-34), 7.1% (35-49), 14.2% (50-64), 21.1% (65+)
- Incidence: 14 new cases among 888 at risk, or 15.8 per 1,000
- BMI and blood pressure correlation: 0.30. Systolic BP of 140 or higher: 12.8%
- Prevalence ratio, obese vs not: 1.40

| Region | Average age | Crude prevalence | Age-adjusted prevalence |
|--------|-------------|------------------|-------------------------|
| North | 59.1 | 15.4% | 11.0% |
| South | 44.5 | 7.9% | 9.0% |
| East | 48.2 | 11.1% | 12.1% |

**The key lesson:** the North looks like it has the most diabetes (15.4%), but mostly because its population is older. After adjusting for age, the North drops to 11.0%, East has the highest rate (12.1%), and the gap between the highest and lowest region shrinks from 7.5 points to 3.1.

## How to run
```bash
python epidemiology_simulation.py
```

## What I learned
- The difference between prevalence (existing cases) and incidence (new cases among people at risk)
- Calculating a 95% confidence interval for a proportion
- Why comparing raw (crude) rates across populations with different age mixes can mislead, and how age adjustment fixes it
- Direct standardization with `np.dot()`: weighting each region's age-specific rates by a common age distribution
- Grouping without loops using `np.digitize()` and `np.bincount()`, including the `weights` option to count cases per group
- Simulating realistic data with a seeded `RandomState`, `choice()` with probabilities, `normal()`, `clip()`, and a logistic function to turn risk factors into a probability
- Comparing subgroups with boolean masks, and calculating a prevalence ratio and a correlation with `np.corrcoef()`

## Limitations
- **Simulated data for learning only,** not real epidemiology or medical advice. The diabetes probability in the simulation depends only on age and BMI, not on region, so any regional differences left after age adjustment are due to chance.
- Age adjustment uses the sample's own age distribution as the standard. Real studies use a published standard population.
- Some region and age groups are small (as few as 9 people), which makes adjusted rates unstable. An empty group would produce NaN.
- The adjusted rates and the prevalence ratio have no confidence intervals.
- Incidence is shown per 1,000 without a time period, because the simulation doesn't define one.
- Sex is simulated but not used in any analysis yet.

## Dependencies
Requires NumPy:
```bash
pip install numpy
```
