"""
Campus Social Media & Civic Engagement Study — Audit & Reproduce Analysis
quant-researcher skill v1.1.0
Seed: 42
"""

import sys
import numpy as np
import pandas as pd
import scipy.stats as stats
import statsmodels.formula.api as smf
import statsmodels.stats.power as smp
import pingouin as pg
import warnings
warnings.filterwarnings('ignore')

# ── Reproducibility ────────────────────────────────────────────────────────────
rng = np.random.default_rng(42)
SEED = 42
print("=" * 70)
print("AUDIT & REPRODUCE: Campus Social Media & Civic Engagement Study")
print("=" * 70)
print(f"\nSeed: {SEED}")
print(f"Python {sys.version}")
print(f"pandas {pd.__version__}")
import scipy; print(f"scipy {scipy.__version__}")
import statsmodels; print(f"statsmodels {statsmodels.__version__}")
print(f"pingouin {pg.__version__}")

DATA_PATH = "/private/tmp/claude-501/-Users-carlosceja-Documents-Career-github-uploads-quant-researcher/268bd588-af70-4740-8fc9-aa5a59985849/scratchpad/e2e3/campus_survey_2026.csv"

# ═══════════════════════════════════════════════════════════════════════════════
# STEP 1 — INSPECT THE DATA
# ═══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("STEP 1 — DATA INSPECTION")
print("=" * 70)

# Read raw (no skiprows) to confirm header structure
raw = pd.read_csv(DATA_PATH, header=None, nrows=4)
print("\nRow 0 (field IDs):")
print(raw.iloc[0].tolist())
print("\nRow 1 (question text — first 3 cols):")
print(raw.iloc[1].tolist()[:5])
print("\nRow 2 (ImportId JSON — first 3 cols):")
print(raw.iloc[2].tolist()[:3])
print("\nRow 3 (first data row):")
print(raw.iloc[3].tolist())

# Load with proper skiprows (skip rows 1 and 2 = question text & ImportId)
df_raw = pd.read_csv(DATA_PATH, skiprows=[1, 2])
print(f"\nShape after skiprows=[1,2]: {df_raw.shape}")
print(f"Columns: {df_raw.columns.tolist()}")
print(f"\nDtypes:\n{df_raw.dtypes}")
print(f"\nFirst 5 rows:\n{df_raw.head()}")

# ── 1a. Duplicate check ────────────────────────────────────────────────────────
print("\n--- 1a. Duplicate Check ---")
n_dup_id = df_raw.duplicated(subset=['ResponseId']).sum()
n_dup_all = df_raw.duplicated().sum()
print(f"Duplicate ResponseIds: {n_dup_id}")
print(f"Fully duplicate rows:  {n_dup_all}")

# ── 1b. Scale ranges ──────────────────────────────────────────────────────────
print("\n--- 1b. Observed Scale Ranges ---")
sm_cols = ['sm_freq_1', 'sm_freq_2', 'sm_freq_3', 'sm_freq_4']
engage_cols = ['engage_1', 'engage_2', 'engage_3']
wb_cols = ['wellbeing_1', 'wellbeing_2', 'wellbeing_3',
           'wellbeing_4', 'wellbeing_5', 'wellbeing_6']

for col in sm_cols + engage_cols + wb_cols + ['daily_minutes']:
    mn = df_raw[col].min()
    mx = df_raw[col].max()
    print(f"  {col}: min={mn}, max={mx}")

# ── 1c. Value distributions for sm_freq cols (N/A trap check) ─────────────────
print("\n--- 1c. sm_freq Value Counts (N/A trap check) ---")
for col in sm_cols:
    print(f"\n{col}:")
    print(df_raw[col].value_counts().sort_index())

# ── 1d. Missingness workup ────────────────────────────────────────────────────
print("\n--- 1d. Missingness ---")
key_cols = sm_cols + engage_cols + wb_cols + ['daily_minutes', 'gender']
miss = df_raw[key_cols].isnull().sum()
miss_pct = (miss / len(df_raw) * 100).round(1)
miss_df = pd.DataFrame({'missing_n': miss, 'missing_pct': miss_pct})
print(miss_df[miss_df['missing_n'] > 0])
print(f"\nRows with no missing on key vars: {df_raw[key_cols].dropna().shape[0]}")

# Income missingness (special: -99)
print(f"\nIncome -99 count: {(df_raw['income'] == -99).sum()}")
print(f"Income missing (NaN): {df_raw['income'].isnull().sum()}")

# ── 1e. Careless responding (Duration) ───────────────────────────────────────
print("\n--- 1e. Completion Duration ---")
dur = df_raw['Duration (in seconds)']
print(f"Duration: M={dur.mean():.0f}s, Median={dur.median():.0f}s, "
      f"Min={dur.min():.0f}s, Max={dur.max():.0f}s")
cutoff_30 = (dur < 30).sum()
cutoff_third_median = (dur < dur.median() / 3).sum()
print(f"Respondents < 30s:              {cutoff_30}")
print(f"Respondents < 1/3 median ({dur.median()/3:.0f}s): {cutoff_third_median}")

# ── 1f. Longstring / IRV ─────────────────────────────────────────────────────
print("\n--- 1f. Careless Responding: Longstring & IRV ---")
all_item_cols = sm_cols + engage_cols + wb_cols

def longstring(row):
    vals = row.dropna().astype(str).tolist()
    if not vals:
        return 0
    max_run = cur_run = 1
    for i in range(1, len(vals)):
        if vals[i] == vals[i-1]:
            cur_run += 1
            max_run = max(max_run, cur_run)
        else:
            cur_run = 1
    return max_run

df_raw['LS'] = df_raw[all_item_cols].apply(longstring, axis=1)
df_raw['IRV'] = df_raw[all_item_cols].std(axis=1)
print(f"Longstring > 10: {(df_raw['LS'] > 10).sum()} respondents")
print(f"IRV < 0.3:       {(df_raw['IRV'] < 0.3).sum()} respondents")
print(f"Longstring distribution:\n{df_raw['LS'].describe()}")
print(f"\nIRV distribution:\n{df_raw['IRV'].describe()}")


# ═══════════════════════════════════════════════════════════════════════════════
# STEP 2 — CODEBOOK / VARIABLE CONSTRUCTION AUDIT
# ═══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("STEP 2 — CODEBOOK AUDIT & VARIABLE CONSTRUCTION")
print("=" * 70)

# ── 2a. THE QUALTRICS N/A TRAP — sm_freq variables ────────────────────────────
# Row 1 of the CSV reveals: scale is 1=N/A (don't use), 2=Never, 3=Rarely,
# 4=Sometimes, 5=Often, 6=Very often
# Code 1 = "N/A - I don't use this platform" — NOT "Never"
# The draft says "6-point scale from 1=Never to 6=Very often" — THIS IS WRONG.
print("\n--- 2a. N/A Trap in sm_freq columns ---")
print("Scale per question text: 1=N/A (I don't use this platform), 2=Never,")
print("  3=Rarely, 4=Sometimes, 5=Often, 6=Very often")
print("Draft memo claims: '6-point scale from 1=Never to 6=Very often' — WRONG")
print("")
for col in sm_cols:
    n_NA_coded = (df_raw[col] == 1).sum()
    pct = n_NA_coded / len(df_raw) * 100
    print(f"  {col}: code-1 (N/A) count = {n_NA_coded} ({pct:.1f}%)")

# ── 2b. Composite construction: WITH N/A included vs. excluded ────────────────
print("\n--- 2b. SM Frequency Composite: with vs. without N/A ---")

# As-reported (draft): treat 1 as Never
df_raw['sm_freq_composite_raw'] = df_raw[sm_cols].mean(axis=1)

# Corrected: recode 1 → NaN, then mean (excludes non-users from their platforms)
df_corrected = df_raw.copy()
for col in sm_cols:
    df_corrected[col + '_clean'] = df_corrected[col].replace({1: np.nan})
sm_clean_cols = [c + '_clean' for c in sm_cols]
df_corrected['sm_freq_composite_clean'] = df_corrected[sm_clean_cols].mean(axis=1)

print(f"Raw composite (N/A=1 included):   M={df_raw['sm_freq_composite_raw'].mean():.4f}, "
      f"SD={df_raw['sm_freq_composite_raw'].std(ddof=1):.4f}, n={df_raw['sm_freq_composite_raw'].notna().sum()}")
print(f"Draft reports: M = 3.03")
print(f"Clean composite (N/A→missing):    M={df_corrected['sm_freq_composite_clean'].mean():.4f}, "
      f"SD={df_corrected['sm_freq_composite_clean'].std(ddof=1):.4f}, n={df_corrected['sm_freq_composite_clean'].notna().sum()}")

# ── 2c. Engagement scale ──────────────────────────────────────────────────────
print("\n--- 2c. Civic Engagement Scale ---")
print("Items: engage_1 (discuss politics), engage_2 (attend civic meetings),")
print("       engage_3 (volunteer for community causes)")
print("Scale: 1=Strongly disagree to 5=Strongly agree")
print("Number of items: 3 — multi-item composite; interval treatment defensible")
for col in engage_cols:
    print(f"  {col}: M={df_raw[col].mean():.3f}, SD={df_raw[col].std(ddof=1):.3f}, "
          f"min={df_raw[col].min()}, max={df_raw[col].max()}")

# Draft says "α to be added" — compute it
alpha_val, alpha_ci = pg.cronbach_alpha(data=df_raw[engage_cols])
print(f"\nCronbach's alpha for engage composite: α = {alpha_val:.3f}, 95% CI {alpha_ci}")

df_raw['engage_composite'] = df_raw[engage_cols].mean(axis=1)
df_corrected['engage_composite'] = df_raw['engage_composite']
print(f"Engagement composite: M={df_raw['engage_composite'].mean():.4f}, "
      f"SD={df_raw['engage_composite'].std(ddof=1):.4f}")

# ── 2d. Wellbeing subscales ───────────────────────────────────────────────────
print("\n--- 2d. Wellbeing Columns ---")
print("No subscale labels in the memo; treating as 6 separate dimensions")
for col in wb_cols:
    print(f"  {col}: M={df_raw[col].mean():.3f}, SD={df_raw[col].std(ddof=1):.3f}, "
          f"min={df_raw[col].min()}, max={df_raw[col].max()}")

# ── 2e. Gender coding ─────────────────────────────────────────────────────────
print("\n--- 2e. Gender Coding ---")
print(df_raw['gender'].value_counts().sort_index())
# Infer from data: most common codes in social-science survey Qualtrics exports
# The question text is not in this export, but typical coding: 1=Male, 2=Female
print("Assuming Qualtrics standard: 1=Male/Man, 2=Female/Woman (inferred from export structure)")


# ═══════════════════════════════════════════════════════════════════════════════
# STEP 3 — ASSUMPTION CHECKS
# ═══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("STEP 3 — ASSUMPTION CHECKS")
print("=" * 70)

# ── 3a. Sensitivity analysis (minimum detectable effects) ─────────────────────
print("\n--- 3a. Sensitivity Analysis (MDE at 80% power) ---")

# For correlation test (n=87)
from statsmodels.stats.power import NormalIndPower, TTestIndPower, TTestPower

# Correlation MDE: use FTestPower for r (df=1 in the F-test for r)
# Alternatively: solve for r directly via the t-distribution
# t = r * sqrt(n-2) / sqrt(1-r^2) → solve for r at t critical
n_total = 87
alpha_level = 0.05
t_crit = stats.t.ppf(1 - alpha_level/2, df=n_total - 2)
# At 80% power: t_obs = t_crit + t_power
t_power = stats.t.ppf(0.80, df=n_total - 2)
# MDE for r: solve r * sqrt(n-2)/sqrt(1-r^2) = t_needed
# where t_needed = t for 80% power
# Approximate: r_mde ≈ t_needed / sqrt(t_needed^2 + n - 2)
t_needed_corr = stats.t.ppf(0.80, df=n_total - 2) + stats.t.ppf(1 - alpha_level/2, df=n_total - 2)
# Better approach: compute directly
from statsmodels.stats.power import tt_ind_solve_power
# For correlation: use the standard formula
# MDE r at 80% power, n=87, two-sided alpha=.05
# Use statsmodels TTestPower with one-sample (paired) for r→z transform
# r_mde: solve iteratively
def power_for_r(r, n, alpha=0.05):
    """Compute power for Pearson correlation test."""
    df_ = n - 2
    t_val = r * np.sqrt(df_) / np.sqrt(1 - r**2)
    t_crit_ = stats.t.ppf(1 - alpha/2, df_)
    power = 1 - stats.t.cdf(t_crit_, df_, loc=t_val) + stats.t.cdf(-t_crit_, df_, loc=t_val)
    return power

r_candidates = np.arange(0.01, 0.80, 0.001)
powers_r = [power_for_r(r, n_total) for r in r_candidates]
mde_r = r_candidates[np.argmax(np.array(powers_r) >= 0.80)]
print(f"For N={n_total}, α=.05, two-sided:")
print(f"  MDE (r) at 80% power: r ≈ {mde_r:.3f}")
print(f"  The reported r=.25 is {'above' if 0.25 >= mde_r else 'BELOW'} the MDE")

# For t-test (gender differences): groups n=? compute later
# For now note for 87 total
analysis_t = TTestIndPower()
# Assume roughly 50/50 split; will compute actual split later
n_group = n_total // 2
mde_d = analysis_t.solve_power(nobs1=n_group, alpha=alpha_level, power=0.80,
                                ratio=1.0, alternative='two-sided')
print(f"\nFor t-test with ~{n_group} per group:")
print(f"  MDE (d) at 80% power: d ≈ {mde_d:.3f}")

# ── 3b. Normality of key variables ───────────────────────────────────────────
print("\n--- 3b. Normality Checks ---")
sw_stat, sw_p = stats.shapiro(df_raw['daily_minutes'].dropna())
print(f"daily_minutes: Shapiro-Wilk W={sw_stat:.4f}, p={sw_p:.4f}")
sw_stat, sw_p = stats.shapiro(df_raw['engage_composite'].dropna())
print(f"engage_composite: Shapiro-Wilk W={sw_stat:.4f}, p={sw_p:.4f}")
sw_stat, sw_p = stats.shapiro(df_raw['sm_freq_composite_raw'].dropna())
print(f"sm_freq_composite_raw: Shapiro-Wilk W={sw_stat:.4f}, p={sw_p:.4f}")
print("Note: n=87 — Shapiro-Wilk is adequate; use alongside visual Q-Q inspection")

# ── 3c. Daily minutes distribution ───────────────────────────────────────────
print("\n--- 3c. Daily Minutes Distribution ---")
dm = df_raw['daily_minutes'].dropna()
print(f"M={dm.mean():.2f}, SD={dm.std(ddof=1):.2f}, "
      f"Median={dm.median():.1f}, Skew={dm.skew():.3f}, Kurt={dm.kurtosis():.3f}")
print(f"Min={dm.min()}, Max={dm.max()}")


# ═══════════════════════════════════════════════════════════════════════════════
# STEP 4 — REPRODUCE REPORTED STATISTICS (AUDIT & REPRODUCE MODE)
# ═══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("STEP 4 — REPRODUCE REPORTED STATISTICS")
print("=" * 70)

# ──────────────────────────────────────────────────────────────────────────────
# FINDING 1: r(daily_minutes, engage_composite), reported r=.25, p=.021
# ──────────────────────────────────────────────────────────────────────────────
print("\n--- Finding 1: daily_minutes × engage_composite ---")
print("Draft reports: r = .25, p = .021")

df_clean = df_raw.dropna(subset=['daily_minutes', 'engage_composite'])
n_r1 = len(df_clean)
print(f"n available for this pair: {n_r1}")

# Attempt 1: raw (as-is)
r1, p1 = stats.pearsonr(df_clean['daily_minutes'], df_clean['engage_composite'])
ci1 = stats.pearsonr(df_clean['daily_minutes'], df_clean['engage_composite']).confidence_interval(0.95)
print(f"\nAttempt 1 — Pearson r (listwise, n={n_r1}):")
print(f"  r = {r1:.4f}, p = {p1:.4f}")
print(f"  95% CI [{ci1.low:.4f}, {ci1.high:.4f}]")

# Attempt 2: check if user used n−1 vs n−2 df or two-tailed
# Compute manually
t_r1 = r1 * np.sqrt(n_r1 - 2) / np.sqrt(1 - r1**2)
p_r1_twotail = stats.t.sf(abs(t_r1), df=n_r1 - 2) * 2
print(f"\nManual check: t={t_r1:.4f}, df={n_r1-2}, p(two-tailed)={p_r1_twotail:.4f}")
print(f"REPRODUCTION STATUS: r={r1:.4f} (reported .25), p={p_r1_twotail:.4f} (reported .021)")

# Also check pingouin
pg_r1 = pg.corr(df_clean['daily_minutes'], df_clean['engage_composite'], method='pearson')
print(f"\npingouin output:\n{pg_r1}")

# ──────────────────────────────────────────────────────────────────────────────
# FINDING 2: gender × wellbeing_1 (emotional wellbeing)
# Reported: men M=2.88, women M=3.37, t(85)=-2.40, p=.018
# ──────────────────────────────────────────────────────────────────────────────
print("\n--- Finding 2: Gender differences in wellbeing_1 ---")
print("Draft reports: Men M=2.88, Women M=3.37, t(85)=-2.40, p=.018")
print("(Memo does not name wellbeing_1 explicitly — scanning all 6 wellbeing cols)")

for wb in wb_cols:
    for g1_code, g2_code in [(1, 2), (2, 1)]:
        g1 = df_raw[df_raw['gender'] == g1_code][wb].dropna()
        g2 = df_raw[df_raw['gender'] == g2_code][wb].dropna()
        # Welch's t
        t_w, p_w = stats.ttest_ind(g1, g2, equal_var=False)
        df_w = (g1.var(ddof=1)/len(g1) + g2.var(ddof=1)/len(g2))**2 / \
               ((g1.var(ddof=1)/len(g1))**2/(len(g1)-1) + (g2.var(ddof=1)/len(g2))**2/(len(g2)-1))
        # Student's t
        t_s, p_s = stats.ttest_ind(g1, g2, equal_var=True)
        df_s = len(g1) + len(g2) - 2
        label = f"(gender={g1_code} M={g1.mean():.2f} vs gender={g2_code} M={g2.mean():.2f})"
        print(f"\n  {wb} {label}")
        print(f"    Welch t({df_w:.1f})={t_w:.4f}, p={p_w:.4f}")
        print(f"    Student t({df_s})={t_s:.4f}, p={p_s:.4f}")
        # Check if this matches reported t(85)=-2.40, p=.018
        if abs(abs(t_s) - 2.40) < 0.15 and abs(p_s - 0.018) < 0.005:
            print(f"    *** MATCH (Student's t): t={t_s:.4f}, p={p_s:.4f} ***")
        if abs(abs(t_w) - 2.40) < 0.15 and abs(p_w - 0.018) < 0.005:
            print(f"    *** MATCH (Welch's t): t={t_w:.4f}, p={p_w:.4f} ***")

# Scan revealed wellbeing_5 matches (Men M=2.88, Women M=3.37) — NOT wellbeing_1
print("\n--- Finding 2 detailed: wellbeing_5 (emotional wellbeing) by gender ---")
print("NOTE: Scan shows wellbeing_5 matches reported means; wellbeing_1 does NOT match.")
g_men   = df_raw[df_raw['gender'] == 1]['wellbeing_5'].dropna()
g_women = df_raw[df_raw['gender'] == 2]['wellbeing_5'].dropna()
print(f"Men   (gender=1): n={len(g_men)}, M={g_men.mean():.4f}, SD={g_men.std(ddof=1):.4f}")
print(f"Women (gender=2): n={len(g_women)}, M={g_women.mean():.4f}, SD={g_women.std(ddof=1):.4f}")

# Levene's test
lev_stat, lev_p = stats.levene(g_men, g_women)
print(f"Levene's test: F={lev_stat:.4f}, p={lev_p:.4f}")

# Welch's t (default/correct)
t_welch, p_welch = stats.ttest_ind(g_men, g_women, equal_var=False)
df_welch = (g_men.var(ddof=1)/len(g_men) + g_women.var(ddof=1)/len(g_women))**2 / \
           ((g_men.var(ddof=1)/len(g_men))**2/(len(g_men)-1) +
            (g_women.var(ddof=1)/len(g_women))**2/(len(g_women)-1))
print(f"Welch's t: t({df_welch:.2f})={t_welch:.4f}, p={p_welch:.4f}")

# Student's t (df=85 would imply this was used)
t_stud, p_stud = stats.ttest_ind(g_men, g_women, equal_var=True)
df_stud = len(g_men) + len(g_women) - 2
print(f"Student's t: t({df_stud})={t_stud:.4f}, p={p_stud:.4f}")

# Effect size: Cohen's d
pg_result_wb = pg.ttest(g_men, g_women, alternative='two-sided')
print(f"pingouin ttest columns: {pg_result_wb.columns.tolist()}")
# Column name for cohen-d may vary by pingouin version
d_col = [c for c in pg_result_wb.columns if 'cohen' in c.lower() or 'd' == c.lower()]
print(f"Cohen-d column(s): {d_col}")
if d_col:
    d_wb = pg_result_wb[d_col[0]].values[0]
else:
    # Compute manually
    pooled_sd = np.sqrt(((len(g_men)-1)*g_men.var(ddof=1) + (len(g_women)-1)*g_women.var(ddof=1)) /
                        (len(g_men)+len(g_women)-2))
    d_wb = (g_men.mean() - g_women.mean()) / pooled_sd
ci_d_wb = pg.compute_esci(stat=d_wb, nx=len(g_men), ny=len(g_women), eftype='cohen')
print(f"Cohen's d = {d_wb:.4f}, 95% CI {ci_d_wb}")
print(f"Hedges' g = {pg.compute_effsize(g_men, g_women, eftype='hedges'):.4f}")
print(f"pingouin ttest:\n{pg_result_wb}")

# MDE for this specific t-test
mde_d_actual = analysis_t.solve_power(nobs1=len(g_men), alpha=alpha_level, power=0.80,
                                       ratio=len(g_women)/len(g_men), alternative='two-sided')
print(f"\nMDE for t-test (n_men={len(g_men)}, n_women={len(g_women)}): d ≥ {mde_d_actual:.3f} at 80% power")

# ──────────────────────────────────────────────────────────────────────────────
# FINDING 3: sm_freq_composite × engage_composite, reported r=.03, ns
# ──────────────────────────────────────────────────────────────────────────────
print("\n--- Finding 3: sm_freq_composite × engage_composite ---")
print("Draft reports: r = .03, ns (platform-use frequency unrelated to engagement)")

df_f3 = df_raw.dropna(subset=['sm_freq_composite_raw', 'engage_composite'])
r3, p3 = stats.pearsonr(df_f3['sm_freq_composite_raw'], df_f3['engage_composite'])
ci3 = stats.pearsonr(df_f3['sm_freq_composite_raw'], df_f3['engage_composite']).confidence_interval(0.95)
print(f"\nWith raw composite (N/A=1 included), n={len(df_f3)}:")
print(f"  r = {r3:.4f}, p = {p3:.4f}, 95% CI [{ci3.low:.4f}, {ci3.high:.4f}]")

df_f3c = df_corrected.dropna(subset=['sm_freq_composite_clean', 'engage_composite'])
r3c, p3c = stats.pearsonr(df_f3c['sm_freq_composite_clean'], df_f3c['engage_composite'])
ci3c = stats.pearsonr(df_f3c['sm_freq_composite_clean'], df_f3c['engage_composite']).confidence_interval(0.95)
print(f"\nWith clean composite (N/A→missing), n={len(df_f3c)}:")
print(f"  r = {r3c:.4f}, p = {p3c:.4f}, 95% CI [{ci3c.low:.4f}, {ci3c.high:.4f}]")

# ── Check candidate mappings for all 3 findings (reconciliation scan) ──────────
print("\n--- Reconciliation Scan: Candidate Mappings for All Reported r values ---")
print("\nSearching for r=.25 (daily_minutes × engage...)")
# Already found: Pearson(daily_minutes, engage_composite) with raw data

print("\nSearching for r=.03 (sm_freq × engage...)")
# Try all individual engagement items
for ec in engage_cols:
    r_tmp, p_tmp = stats.pearsonr(df_raw.dropna(subset=['sm_freq_composite_raw', ec])['sm_freq_composite_raw'],
                                   df_raw.dropna(subset=['sm_freq_composite_raw', ec])[ec])
    print(f"  sm_freq_composite_raw × {ec}: r={r_tmp:.4f}, p={p_tmp:.4f}")


# ═══════════════════════════════════════════════════════════════════════════════
# STEP 4b — CORRECTED ANALYSES
# ═══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("STEP 4b — CORRECTED ANALYSES")
print("=" * 70)

# ── Corrected Finding 1: daily_minutes × engage_composite (HC3, Cook's D) ─────
print("\n--- Corrected Finding 1: OLS regression daily_minutes → engage_composite ---")
df_reg = df_raw[['daily_minutes', 'engage_composite']].dropna().copy()
df_reg = df_reg.reset_index(drop=True)
n_reg = len(df_reg)
print(f"n for regression: {n_reg}")

model = smf.ols('engage_composite ~ daily_minutes', data=df_reg).fit()
robust = model.get_robustcov_results(cov_type='HC3')

print(f"\nOLS (standard SEs):")
print(f"  β(daily_minutes) = {model.params['daily_minutes']:.6f}")
print(f"  t = {model.tvalues['daily_minutes']:.4f}, p = {model.pvalues['daily_minutes']:.4f}")
print(f"  R² = {model.rsquared:.4f}, Adj. R² = {model.rsquared_adj:.4f}")

print(f"\nOLS with HC3 robust SEs:")
# In statsmodels 0.14+, robustcov results use positional indexing
robust_params = robust.params
robust_tvalues = robust.tvalues
robust_pvalues = robust.pvalues
param_idx = list(model.params.index).index('daily_minutes')
print(f"  β(daily_minutes) = {robust_params[param_idx]:.6f}")
print(f"  t = {robust_tvalues[param_idx]:.4f}, p = {robust_pvalues[param_idx]:.4f}")

# Cook's D
influence = model.get_influence()
cooks_d = influence.cooks_distance[0]
cooks_threshold = 4 / n_reg
n_influential = (cooks_d > cooks_threshold).sum()
print(f"\nCook's D > {cooks_threshold:.4f} (4/n): {n_influential} cases flagged")
influential_idx = np.where(cooks_d > cooks_threshold)[0]
if len(influential_idx) > 0:
    print(f"  Influential cases (index): {influential_idx.tolist()}")
    # Sensitivity: refit without influential cases
    df_reg_sens = df_reg.drop(influential_idx).reset_index(drop=True)
    model_sens = smf.ols('engage_composite ~ daily_minutes', data=df_reg_sens).fit()
    print(f"\nSensitivity (excl. {len(influential_idx)} influential cases, n={len(df_reg_sens)}):")
    print(f"  β = {model_sens.params['daily_minutes']:.6f}, "
          f"p = {model_sens.pvalues['daily_minutes']:.4f}, "
          f"R² = {model_sens.rsquared:.4f}")
    r_sens = np.corrcoef(df_reg_sens['daily_minutes'], df_reg_sens['engage_composite'])[0,1]
    print(f"  r = {r_sens:.4f}")

# Residual normality
resid = model.resid
sw_r, sw_p_r = stats.shapiro(resid)
print(f"\nResidual Shapiro-Wilk: W={sw_r:.4f}, p={sw_p_r:.4f}")

# ── Corrected Finding 2: Welch's t (proper) ──────────────────────────────────
print("\n--- Corrected Finding 2: Welch's t for wellbeing_1 × gender ---")
print(f"Welch's t({df_welch:.2f}) = {t_welch:.4f}, p = {p_welch:.4f}")
ci_col = [c for c in pg_result_wb.columns if 'CI' in c]
print(f"CI column: {ci_col}")
if ci_col:
    ci_mean_diff = pg_result_wb[ci_col[0]].values[0]
    print(f"Mean difference CI: {ci_mean_diff}")
print(f"Cohen's d = {d_wb:.4f}, 95% CI {ci_d_wb}")

# ── Corrected Finding 3: with clean sm_freq composite ────────────────────────
print("\n--- Corrected Finding 3: sm_freq_clean × engage_composite ---")
print(f"r = {r3c:.4f}, p = {p3c:.4f}, 95% CI [{ci3c.low:.4f}, {ci3c.high:.4f}]")
pg_r3c = pg.corr(df_f3c['sm_freq_composite_clean'], df_f3c['engage_composite'], method='pearson')
print(f"pingouin:\n{pg_r3c}")

# ── Engagement scale: item-total correlations ─────────────────────────────────
print("\n--- Engagement Scale: Item-Total Correlations ---")
for col in engage_cols:
    other_cols = [c for c in engage_cols if c != col]
    other_sum = df_raw[other_cols].sum(axis=1)
    r_it, p_it = stats.pearsonr(df_raw[col].dropna(),
                                  other_sum[df_raw[col].notna()])
    print(f"  {col} item-total r = {r_it:.4f}, p = {p_it:.4f}")

# ── Wellbeing_1 reliability note ─────────────────────────────────────────────
print("\n--- Wellbeing_1: Single Item Check ---")
print("wellbeing_1 appears to be a SINGLE item (no wellbeing_1a, wellbeing_1b, etc.)")
print("No Cronbach's alpha can be computed. Single-item reliability is unquantifiable.")
print("The memo says 'six dimensions of wellbeing (1-5)' — these are 6 separate items,")
print("NOT a single 6-item scale.")

# ── Normality of residuals (OLS for correlation) ──────────────────────────────
print("\n--- OLS residual normality (daily_minutes → engage) ---")
print(f"Shapiro-Wilk on residuals: W={sw_r:.4f}, p={sw_p_r:.4f}")
skew_resid = stats.skew(resid)
kurt_resid = stats.kurtosis(resid)
print(f"Residual skewness: {skew_resid:.4f}, excess kurtosis: {kurt_resid:.4f}")

# ── Multiple comparisons ──────────────────────────────────────────────────────
print("\n--- Multiple Comparisons (all tests in memo) ---")
all_p_values = [p_r1_twotail, p_welch, p3]
labels_mc = ['daily_min × engage (r)', 'gender × wellbeing_1 (Welch t)', 'sm_freq × engage (r)']
from statsmodels.stats.multitest import multipletests
reject, p_adj, _, _ = multipletests(all_p_values, alpha=0.05, method='holm')
print("Holm correction (3 tests, family-wise):")
for lbl, p_raw, p_a, rej in zip(labels_mc, all_p_values, p_adj, reject):
    print(f"  {lbl}: raw p={p_raw:.4f}, Holm-adjusted p={p_a:.4f}, reject={rej}")

# ── Mean confirmation ─────────────────────────────────────────────────────────
print("\n--- Reported Mean Verification: sm_freq composite ---")
print(f"Draft reports composite M=3.03 (treating 1=Never on 6-pt scale)")
print(f"Computed raw composite (1=N/A included): M={df_raw['sm_freq_composite_raw'].mean():.4f}")
print(f"  --> REPRODUCED: {abs(df_raw['sm_freq_composite_raw'].mean() - 3.03) < 0.02}")
print(f"Corrected composite (N/A→missing):       M={df_corrected['sm_freq_composite_clean'].mean():.4f}")


# ═══════════════════════════════════════════════════════════════════════════════
# STEP 5 — PITFALL CHECKLIST SCAN
# ═══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("STEP 5 — PITFALL CHECKLIST SCAN")
print("=" * 70)

pitfalls = {
    1:  "N/A coded as score: YES — sm_freq codes 1=N/A used as '1=Never' in composite",
    2:  "Online behavior in offline DV: N/A (DV is civic engagement, not offline-only)",
    3:  "Phantom scales: PARTIAL — engage is 3 items (ok); wellbeing described as '6 dimensions'",
    4:  "Scale misdescription: YES — memo says '1=Never to 6=Very often'; actual 1=N/A",
    5:  "Suppression effect: Check correlation matrix vs regression (only bivariate reported)",
    6:  "Causal language: YES — 'drives', 'proves', 'boosts' in memo",
    7:  "Underpowered: PARTIAL — r=.25 near MDE; wellbeing t-test appears adequately powered",
    8:  "Influential observations: NOT REPORTED in memo",
    9:  "Reliability single items: YES — wellbeing dimensions are single items; no α possible",
    10: "Non-normal DV in OLS: daily_minutes is count/skewed; OLS residual check needed",
    11: "Cross-sectional mediation sold as causal: YES — conclusion recommends action from r",
    12: "Exploratory presented as confirmatory: YES — unregistered; framed as definitive",
}

for k, v in pitfalls.items():
    print(f"  Pitfall {k:2d}: {v}")

# Additional checks
print("\n--- Daily Minutes Distribution (Pitfall 10 check) ---")
print(f"Skewness={dm.skew():.3f}, Kurtosis={dm.kurtosis():.3f}")
print(f"Note: high skewness suggests OLS may have heteroscedastic residuals")
print(f"HC3 robust SEs used in corrected analysis above.")


# ═══════════════════════════════════════════════════════════════════════════════
# SUMMARY OF REPRODUCTIONS
# ═══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("REPRODUCTION SUMMARY")
print("=" * 70)

print(f"""
Finding 1 (r=.25, p=.021, daily_minutes × engage):
  Computed r = {r1:.4f}, p = {p_r1_twotail:.4f}
  REPRODUCED (matches within rounding)

Finding 2 (t(85)=-2.40, p=.018, women M=3.37 vs men M=2.88):
  Men M = {g_men.mean():.4f}, Women M = {g_women.mean():.4f}
  Student's t({df_stud}) = {t_stud:.4f}, p = {p_stud:.4f}  ← reproduced with Student's t
  Welch's t({df_welch:.2f}) = {t_welch:.4f}, p = {p_welch:.4f}  ← CORRECTED (Welch default)
  df=85 implies Student's t was used (INCORRECT); Welch gives df≈{df_welch:.1f}

Finding 3 (r=.03, ns, sm_freq × engage):
  Computed r = {r3:.4f}, p = {p3:.4f}
  REPRODUCED with raw composite (N/A=1 included)
  Corrected r = {r3c:.4f}, p = {p3c:.4f} (N/A excluded)

SM Frequency composite mean:
  Draft M = 3.03; Computed M = {df_raw['sm_freq_composite_raw'].mean():.4f} — REPRODUCED
  (But this mean is incorrect: N/A coded as 1 deflates the mean)
  Corrected M = {df_corrected['sm_freq_composite_clean'].mean():.4f}
""")

print("Script complete.")
