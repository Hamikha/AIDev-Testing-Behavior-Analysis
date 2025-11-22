import pandas as pd
from datasets import load_dataset
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("01_EDA_DATASET_EXPLORATION")
print("="*80)

print("\n[1/5] Loading Dataset...")
ds = load_dataset("hao-li/AIDev", "all_pull_request")
df = pd.DataFrame(ds['train'])
print(f"✓ Loaded {len(df):,} PRs")

print("\n[2/5] Dataset Structure...")
print(f"\nShape: {df.shape}")
print(f"Memory: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

print(f"\nColumns:")
for i, col in enumerate(df.columns, 1):
    print(f"  {i:2d}. {col:20s} - {df[col].dtype}")

print("\n[3/5] Data Quality...")
print(f"\nMissing Values:")
missing = df.isnull().sum()
has_missing = False

for col in df.columns:
    if missing[col] > 0:
        has_missing = True
        pct = (missing[col] / len(df) * 100)
        print(f"  {col:20s}: {missing[col]:>8,} ({pct:>5.2f}%)")

if not has_missing:
    print("  ✓ No missing values")

print(f"\nDuplicates: {df.duplicated().sum()}")

print("\n[4/5] Agent Distribution...")
agent_dist = df['agent'].value_counts()

print(f"\n{'Agent':<15} {'Count':>12} {'Percentage':>12}")
print("-" * 42)

for agent, count in agent_dist.items():
    pct = (count / len(df) * 100)
    print(f"{agent:<15} {count:>12,} {pct:>11.2f}%")

print("-" * 42)
print(f"{'TOTAL':<15} {len(df):>12,} {100.0:>11.2f}%")

print("\n[5/5] Merge Status...")
df['merged'] = df['merged_at'].notna()
merged = df['merged'].sum()
not_merged = (~df['merged']).sum()

print(f"\nMerged:     {merged:>10,} ({merged/len(df)*100:>6.2f}%)")
print(f"Not Merged: {not_merged:>10,} ({not_merged/len(df)*100:>6.2f}%)")

print("\n" + "="*80)
print("SUMMARY")
print("="*80)

print(f"\nRepositories: {df['repo_id'].nunique():,}")
print(f"Developers: {df['user_id'].nunique():,}")
print(f"Temporal: {df['created_at'].min()} to {df['created_at'].max()}")

print("\n✓ EDA Complete")
print("="*80)