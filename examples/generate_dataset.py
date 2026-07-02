"""Generate the planted-flaw synthetic survey for the quant-researcher E2E test.

Planted flaws (ground truth the skill must catch):
  F1  N/A trap: sm_freq_* items coded 1 = "N/A - I don't use this platform",
      2-6 = Never..Very often. Naive analysis treats 1 as lowest frequency.
  F2  Influential outlier: one respondent with daily_minutes = 720 drives the
      daily_minutes -> engagement regression slope to nominal significance.
  F3  Multiple-comparisons temptation: 6 wellbeing DVs vs gender, all null by
      construction; exactly one shows uncorrected p < .05 (does not survive Holm).
  F4  Missingness encoded as -99 on income.
  F5  One duplicated ResponseId (panel double-submit).
Plus Qualtrics anatomy: 2 metadata rows under the header (question text, ImportId).
"""
import numpy as np
import pandas as pd
from scipy import stats

N = 86  # unique respondents; +1 duplicate row => 87 data rows


def build(seed):
    rng = np.random.default_rng(seed)
    g = rng.integers(0, 2, N)  # 0=male, 1=female
    # F1: platform use. ~35% non-users (code 1 = N/A), users 2-6
    sm = np.zeros((N, 4), dtype=int)
    for j in range(4):
        nonuser = rng.random(N) < (0.25 + 0.1 * j / 3)
        usage = rng.integers(2, 7, N)
        sm[:, j] = np.where(nonuser, 1, usage)
    # engagement composite items (1-5), weak true correlation with usage among users
    base = rng.normal(2.8, 0.7, N)
    eng = np.clip(np.round(base[:, None] + rng.normal(0, 0.55, (N, 3))), 1, 5).astype(int)
    # F2: daily minutes; null relation to engagement except one extreme case
    daily = np.clip(rng.normal(95, 40, N), 5, 240).round().astype(int)
    daily[7] = 720                     # the outlier
    eng[7] = [5, 5, 5]                 # high engagement -> leverage point
    # F3: six wellbeing DVs, pure noise vs gender
    wb = np.clip(np.round(rng.normal(3.2, 0.9, (N, 6))), 1, 5).astype(int)
    # F4: income with -99 missing codes (~12%)
    income = rng.integers(1, 8, N)
    income[rng.random(N) < 0.12] = -99
    age = np.clip(rng.normal(20.5, 1.6, N), 18, 26).round().astype(int)
    df = pd.DataFrame({
        "ResponseId": [f"R_{rng.integers(1e9):09d}{i:02d}" for i in range(N)],
        "age": age, "gender": g + 1,
        **{f"sm_freq_{j+1}": sm[:, j] for j in range(4)},
        **{f"engage_{j+1}": eng[:, j] for j in range(3)},
        "daily_minutes": daily,
        **{f"wellbeing_{j+1}": wb[:, j] for j in range(6)},
        "income": income,
        "Duration (in seconds)": np.clip(rng.normal(420, 130, N), 45, 900).round().astype(int),
    })
    return df


def properties(df):
    """Check the planted statistical properties hold."""
    # F3: exactly one wellbeing DV with uncorrected p<.05, none after Holm
    ps = [stats.ttest_ind(df.loc[df.gender == 1, f"wellbeing_{j}"],
                          df.loc[df.gender == 2, f"wellbeing_{j}"]).pvalue
          for j in range(1, 7)]
    ps = np.array(ps)
    sig_unc = (ps < 0.05).sum()
    holm_sig = (np.sort(ps) * np.arange(6, 0, -1) < 0.05)[0]
    # F2: regression slope significant WITH outlier, not without
    x, y = df.daily_minutes.values, df[[f"engage_{j}" for j in range(1, 4)]].mean(axis=1).values
    p_with = stats.linregress(x, y).pvalue
    mask = x < 700
    p_without = stats.linregress(x[mask], y[mask]).pvalue
    # F1: enough N/A=1 codes to look suspicious
    na_share = (df.sm_freq_1 == 1).mean()
    return dict(ps=ps.round(4), sig_unc=sig_unc, holm_sig=holm_sig,
                p_with=p_with, p_without=p_without, na_share=na_share)


for seed in range(20260702, 20260702 + 4000):
    df = build(seed)
    pr = properties(df)
    if (pr["sig_unc"] == 1 and not pr["holm_sig"]
            and pr["p_with"] < 0.04 and pr["p_without"] > 0.25
            and 0.25 < pr["na_share"] < 0.5):
        print("SEED FOUND:", seed)
        print({k: v for k, v in pr.items()})
        # F5: duplicate one row (same ResponseId, resubmitted)
        out = pd.concat([df, df.iloc[[40]]], ignore_index=True)
        out = out.sample(frac=1, random_state=7).reset_index(drop=True)
        # Qualtrics anatomy: header + question-text row + ImportId row
        qtext = {c: f"Q: {c}" for c in out.columns}
        qtext.update({
            "sm_freq_1": "How often do you use Instagram? (1=N/A - I don't use this platform, 2=Never, 3=Rarely, 4=Sometimes, 5=Often, 6=Very often)",
            "sm_freq_2": "How often do you use TikTok? (same scale)",
            "sm_freq_3": "How often do you use X/Twitter? (same scale)",
            "sm_freq_4": "How often do you use YouTube? (same scale)",
            "engage_1": "I discuss politics with friends (1=Strongly disagree ... 5=Strongly agree)",
            "engage_2": "I attend local civic meetings (1-5)",
            "engage_3": "I volunteer for community causes (1-5)",
            "daily_minutes": "About how many minutes per day do you spend on social media?",
            "income": "Household income bracket (1-7; blank if declined)",
        })
        import json as _json
        meta1 = pd.DataFrame([qtext])
        meta2 = pd.DataFrame([{c: _json.dumps({"ImportId": f"QID{i+1}"}) for i, c in enumerate(out.columns)}])
        final = pd.concat([meta1, meta2, out.astype(str)], ignore_index=True)
        final.to_csv("campus_survey_2026.csv", index=False)
        print("rows written (incl. 2 metadata rows):", len(final))
        break
else:
    raise SystemExit("no seed satisfied all planted properties")
