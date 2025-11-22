import pandas as pd
from datasets import load_dataset
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("03_RQ2_DEVELOPER_INTERVENTION_ANALYSIS")
print("="*80)

print("\n[1/6] Loading Dataset...")
ds = load_dataset("hao-li/AIDev", "all_pull_request")
df = pd.DataFrame(ds['train'])
print(f"✓ Loaded {len(df):,} PRs")

print("\n[2/6] Determining Merge Status...")
df['merged'] = df['merged_at'].notna()
merged_count = df['merged'].sum()
not_merged_count = (~df['merged']).sum()
print(f"  Merged: {merged_count:,} | Not Merged: {not_merged_count:,}")

print("\n[3/6] Classifying Tests...")
test_keywords = {
    'unit': ['unit', 'unit_test', 'unittest', 'spec', 'jest', 'pytest'],
    'integration': ['integration', 'integration_test', 'functional test', 'acceptance test'],
    'e2e': ['e2e', 'end-to-end', 'end_to_end', 'end to end'],
    'general': ['test', '_test.', '.test.', '.spec.', 'testing']
}

def classify_test_type(body, title):
    if pd.isna(body) or pd.isna(title):
        return "no_test"
    
    text = str(body).lower() + " " + str(title).lower()
    
    if any(kw in text for kw in test_keywords['e2e']):
        return "e2e"
    elif any(kw in text for kw in test_keywords['integration']):
        return "integration"
    elif any(kw in text for kw in test_keywords['unit']):
        return "unit"
    elif any(kw in text for kw in test_keywords['general']):
        return "general_test"
    else:
        return "no_test"

batch_size = 50000
for i in range(0, len(df), batch_size):
    end_idx = min(i + batch_size, len(df))
    df.loc[i:end_idx-1, 'test_type'] = df.loc[i:end_idx-1].apply(
        lambda r: classify_test_type(r['body'], r['title']), axis=1
    )

df['has_tests'] = df['test_type'] != 'no_test'
print("✓ Classification complete")

print("\n[4/6] Computing Merge Rates...")
rq2_results = []

print(f"\n{'Agent':<15} {'With Tests %':>12} {'No Tests %':>12} {'Difference':>12}")
print("-" * 55)

for agent in sorted(df['agent'].unique()):
    agent_df = df[df['agent'] == agent]
    
    no_tests_df = agent_df[agent_df['has_tests'] == False]
    with_tests_df = agent_df[agent_df['has_tests'] == True]
    
    no_tests_rate = (no_tests_df['merged'].sum() / len(no_tests_df) * 100) if len(no_tests_df) > 0 else 0
    with_tests_rate = (with_tests_df['merged'].sum() / len(with_tests_df) * 100) if len(with_tests_df) > 0 else 0
    
    test_impact = with_tests_rate - no_tests_rate
    
    rq2_results.append({
        'Agent': agent,
        'With_Tests_Count': len(with_tests_df),
        'With_Tests_Merged': with_tests_df['merged'].sum(),
        'With_Tests_Rate': with_tests_rate,
        'No_Tests_Count': len(no_tests_df),
        'No_Tests_Merged': no_tests_df['merged'].sum(),
        'No_Tests_Rate': no_tests_rate,
        'Test_Impact': test_impact
    })
    
    print(f"{agent:<15} {with_tests_rate:>11.2f}% {no_tests_rate:>11.2f}% {test_impact:>11.2f}%")

rq2_df = pd.DataFrame(rq2_results)

all_no_tests = df[df['has_tests'] == False]
all_with_tests = df[df['has_tests'] == True]

overall_untested_rate = (all_no_tests['merged'].sum() / len(all_no_tests) * 100)
overall_tested_rate = (all_with_tests['merged'].sum() / len(all_with_tests) * 100)

print(f"\nOverall: With Tests {overall_tested_rate:.2f}% | No Tests {overall_untested_rate:.2f}%")

print("\n[5/6] Creating Visualizations...")
sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(15, 11))

with_tests = rq2_df['With_Tests_Rate'].values
no_tests = rq2_df['No_Tests_Rate'].values
impact = rq2_df['Test_Impact'].values
agents = rq2_df['Agent'].values

ax1 = axes[0, 0]
x = np.arange(len(agents))
width = 0.35

ax1.bar(x - width/2, with_tests, width, label='With Tests', color='#2ca02c', alpha=0.85)
ax1.bar(x + width/2, no_tests, width, label='No Tests', color='#d62728', alpha=0.85)

ax1.set_ylabel('Merge Rate (%)', fontsize=12, fontweight='bold')
ax1.set_title('RQ2: Merge Rate - With Tests vs Without Tests', fontsize=13, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(agents, rotation=45)
ax1.legend(fontsize=11)
ax1.set_ylim(0, 100)
ax1.axhline(y=50, color='gray', linestyle='--', linewidth=1, alpha=0.5)
ax1.grid(True, alpha=0.3, axis='y')

ax2 = axes[0, 1]
colors_diff = ['#2ca02c' if x > 0 else '#d62728' for x in impact]

ax2.barh(agents, impact, color=colors_diff, alpha=0.85)
ax2.set_xlabel('Merge Rate Difference (%)', fontsize=12, fontweight='bold')
ax2.set_title('RQ2: Impact of Tests on Merge Rate', fontsize=13, fontweight='bold')
ax2.axvline(x=0, color='black', linestyle='-', linewidth=1.5)
ax2.grid(True, alpha=0.3, axis='x')

for i, val in enumerate(impact):
    ax2.text(val + (0.3 if val > 0 else -0.3), i, f'{val:+.2f}%',
             ha='left' if val > 0 else 'right', va='center', fontsize=10, fontweight='bold')

ax3 = axes[1, 0]
colors_agents = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

ax3.bar(agents, with_tests, color=colors_agents, alpha=0.85)
ax3.set_ylabel('Merge Rate (%)', fontsize=12, fontweight='bold')
ax3.set_title('RQ2: Overall Agent Reliability', fontsize=13, fontweight='bold')
ax3.set_ylim(0, 100)
ax3.tick_params(axis='x', rotation=45)
ax3.grid(True, alpha=0.3, axis='y')

for i, val in enumerate(with_tests):
    ax3.text(i, val + 1, f'{val:.1f}%', ha='center', va='bottom', fontsize=10, fontweight='bold')

ax4 = axes[1, 1]
impact_colors = ['#2ca02c' if val > 0 else '#d62728' for val in (with_tests - no_tests)]

ax4.barh(agents, with_tests - no_tests, color=impact_colors, alpha=0.85)
ax4.set_xlabel('Merge Rate Improvement from Tests (%)', fontsize=12, fontweight='bold')
ax4.set_title('RQ2: Test Impact Classification', fontsize=13, fontweight='bold')
ax4.axvline(x=0, color='black', linestyle='-', linewidth=1.5)
ax4.grid(True, alpha=0.3, axis='x')

from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='#2ca02c', alpha=0.85, label='Positive Impact'),
    Patch(facecolor='#d62728', alpha=0.85, label='Negative Impact')
]
ax4.legend(handles=legend_elements, fontsize=10, loc='lower right')

plt.tight_layout()
plt.savefig('rq2_developer_intervention_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: rq2_developer_intervention_analysis.png")

print("\n[6/6] Saving Results...")
rq2_df.to_csv('rq2_merge_rates_analysis.csv', index=False)
print("✓ Saved: rq2_merge_rates_analysis.csv")

detail_results = []
for agent in df['agent'].unique():
    agent_df = df[df['agent'] == agent]
    
    with_tests = agent_df[agent_df['has_tests'] == True]
    no_tests = agent_df[agent_df['has_tests'] == False]
    
    detail_results.append({
        'Agent': agent,
        'Category': 'With_Tests',
        'Total': len(with_tests),
        'Merged': with_tests['merged'].sum(),
        'Merge_Rate': (with_tests['merged'].sum() / len(with_tests) * 100) if len(with_tests) > 0 else 0
    })
    
    detail_results.append({
        'Agent': agent,
        'Category': 'No_Tests',
        'Total': len(no_tests),
        'Merged': no_tests['merged'].sum(),
        'Merge_Rate': (no_tests['merged'].sum() / len(no_tests) * 100) if len(no_tests) > 0 else 0
    })

detail_df = pd.DataFrame(detail_results)
detail_df.to_csv('rq2_merge_rates_detailed.csv', index=False)
print("✓ Saved: rq2_merge_rates_detailed.csv")

df.to_csv('rq2_data_with_merge_status.csv', index=False)
print("✓ Saved: rq2_data_with_merge_status.csv")

print("\n" + "="*80)
print("✓ RQ2 ANALYSIS COMPLETE")
print("="*80)