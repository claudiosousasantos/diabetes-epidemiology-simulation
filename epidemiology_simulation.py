import numpy as np

# ---------- Simulate a population ----------
rs = np.random.RandomState(42)
n = 1000

region_names = np.array(["North", "South", "East"])
region_idx = rs.choice(3, size=n, p=[0.3, 0.4, 0.3])
region = region_names[region_idx]

mean_age = np.array([58, 42, 49])[region_idx]
age = np.clip(rs.normal(mean_age, 15), 18, 95).astype(int)

sex = rs.choice(["F", "M"], size=n)
smoker = rs.rand(n) < 0.18
bmi = np.clip(rs.normal(27, 4.5, n) + 0.04 * (age - 48), 16, 50)
sbp = 105 + 0.5 * (age - 18) + 0.7 * (bmi - 25) + 3 * smoker + rs.normal(0, 12, n)

p_diabetes = 1 / (1 + np.exp(-(-6.5 + 0.045 * age + 0.07 * bmi)))
diabetes = rs.rand(n) < p_diabetes
new_diabetes = (rs.rand(n) < (0.003 + 0.0003 * age)) & ~diabetes

# ---------- Descriptive summary ----------
print("SUMMARY")
print(f"Age: mean {age.mean():.1f}, median {np.median(age):.1f}, std {age.std():.1f}")
print(f"BMI quartiles: {np.round(np.percentile(bmi, [25, 50, 75]), 1)}")
print(f"Systolic BP: mean {sbp.mean():.1f}")

# ---------- Prevalence with confidence interval ----------
prevalence = diabetes.mean()
standard_error = np.sqrt(prevalence * (1 - prevalence) / n)
print(f"\nDiabetes prevalence: {prevalence * 100:.1f}% "
      f"(95% CI {(prevalence - 1.96 * standard_error) * 100:.1f}% "
      f"to {(prevalence + 1.96 * standard_error) * 100:.1f}%)")

# ---------- Prevalence by age band ----------
edges = np.array([35, 50, 65])
band_names = ["18-34", "35-49", "50-64", "65+"]
band = np.digitize(age, edges)
counts = np.bincount(band, minlength=4)
band_cases = np.bincount(band, weights=diabetes, minlength=4)

print("\nPREVALENCE BY AGE BAND")
for i in range(4):
    print(f"  {band_names[i]}: {counts[i]} people | {int(band_cases[i])} cases | "
          f"{band_cases[i] / counts[i] * 100:.1f}%")

# ---------- Incidence ----------
at_risk = ~diabetes
new_cases = new_diabetes[at_risk].sum()
print(f"\nINCIDENCE: {new_cases} new cases among {at_risk.sum()} at risk "
      f"= {new_cases / at_risk.sum() * 1000:.1f} per 1,000")

# ---------- Crude vs age-adjusted prevalence by region ----------
standard_weights = counts / counts.sum()

print("\nREGIONAL PREVALENCE: CRUDE vs AGE-ADJUSTED")
for r in region_names:
    mask = region == r
    region_counts = np.bincount(band[mask], minlength=4)
    region_cases = np.bincount(band[mask], weights=diabetes[mask], minlength=4)
    region_band_prev = region_cases / region_counts

    crude = diabetes[mask].mean()
    adjusted = np.dot(region_band_prev, standard_weights)
    print(f"  {r:<6} avg age {age[mask].mean():.1f} | crude {crude * 100:.1f}% | "
          f"age-adjusted {adjusted * 100:.1f}%")

# ---------- Risk factors ----------
obese = bmi >= 30
ratio = diabetes[obese].mean() / diabetes[~obese].mean()
print(f"\nBMI-BP correlation: {np.corrcoef(bmi, sbp)[0, 1]:.2f}")
print(f"Systolic BP of 140 or higher: {(sbp >= 140).mean() * 100:.1f}%")
print(f"Diabetes prevalence ratio, obese vs not: {ratio:.2f}")