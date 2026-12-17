from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "salary_data.csv"
OUT = ROOT / "outputs"
REQUIRED = {"salary_in_usd", "experience_level", "job_title", "company_location", "company_size", "work_year"}


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    df["salary_in_usd"] = pd.to_numeric(df["salary_in_usd"], errors="coerce")
    df["work_year"] = pd.to_numeric(df["work_year"], errors="coerce")
    df = df.dropna(subset=["salary_in_usd", "experience_level", "job_title", "company_location", "company_size", "work_year"])
    return df[df["salary_in_usd"] > 0].copy()


def summarize(df: pd.DataFrame) -> None:
    OUT.mkdir(exist_ok=True)
    by_experience = df.groupby("experience_level").agg(
        records=("salary_in_usd", "size"), median_salary=("salary_in_usd", "median"),
        mean_salary=("salary_in_usd", "mean"),
    ).sort_values("median_salary", ascending=False)
    by_experience.to_csv(OUT / "salary_by_experience.csv")
    by_year = df.groupby("work_year").agg(records=("salary_in_usd", "size"), median_salary=("salary_in_usd", "median"))
    by_year.to_csv(OUT / "salary_by_year.csv")
    # Top roles are ranked by median; exclude tiny groups to reduce noisy comparisons.
    by_role = df.groupby("job_title").agg(records=("salary_in_usd", "size"), median_salary=("salary_in_usd", "median"))
    by_role = by_role[by_role["records"] >= 10].sort_values("median_salary", ascending=False).head(15)
    by_role.to_csv(OUT / "top_roles_by_median.csv")

    fig, ax = plt.subplots(figsize=(9, 5))
    order = df.groupby("experience_level")["salary_in_usd"].median().sort_values(ascending=False).index
    ax.boxplot([df.loc[df["experience_level"] == level, "salary_in_usd"] for level in order], labels=order, showfliers=False)
    ax.set(title="Salary distribution by experience level", ylabel="Annual salary (USD)", xlabel="Experience level")
    fig.tight_layout()
    fig.savefig(OUT / "salary_by_experience.png", dpi=160)


def main() -> None:
    df = load_data()
    summarize(df)
    print(f"Records analyzed: {len(df):,}")
    print(f"Median salary (USD): {df['salary_in_usd'].median():,.0f}")
    print("Results saved under outputs/.")

if __name__ == "__main__":
    main()

