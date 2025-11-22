import pandas as pd
from datasets import load_dataset
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("02_RQ1_TESTING_CONTRIBUTION_ANALYSIS")
print("="*80)

print("\n[1/6] Loading Dataset...")
ds = load_dataset("hao-li/AIDev", "all_pull_request")
df = pd.DataFrame(ds['train'])
print(f"✓ Loaded {len(df):,} PRs")

print("\n[2/6] Defining Test Keywords...")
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

print("✓ Keywords defined")

print("\n[3/6] Classifying Tests (Batch Processing)...")
batch_size = 50000
total_batches = (len(df) + batch_size - 1) // batch_size

for i in range(0, len(df), batch_size):
    batch_num = (i // batch_size) + 1
    end_idx = min(i + batch_size, len(df))
    df.loc[i:end_idx-1, 'test_type'] = df.loc[i:end_idx-1].apply(
        lambda r: classify_test_type(r['body'], r['title']), axis=1
    )

print("✓ Classification complete")

print("\n[4/6] Computing Test Contribution Rates...")
rq1_results = []

print(f"\n{'Agent':<15} {'With Tests':>12} {'Total':>12} {'Percentage':>12}")
print("-" * 55)

for agent in sorted(df['agent'].unique()):
    agent_df = df[df['agent'] == agent]
    with_tests = len(agent_df[agent_df['test_type'] != 'no_test'])
    total = len(agent_df)
    pct = (with_tests / total * 100)
    
    rq1_results.append({
        'Agent': agent,
        'With_Tests': with_tests,
        'Total': total,
        'Percentage': pct
    })
    
    print(f"{agent:<15} {with_tests:>12,} {total:>12,} {pct:>11.2f}%")

rq1_df = pd.DataFrame(rq1_results)

print("\n[5/6] Test Type Distribution...")
overall = df['test_type'].value_counts()
overall_pct = (overall / len(df) * 100)

print(f"\n{'Test Type':<15} {'Count':>12} {'Percentage':>12}")
print("-" * 42)

for test_type in ['unit', 'integration', 'e2e', 'general_test', 'no_test']:
    if test_type in overall.index:
        print(f"{test_type:<15} {overall[test_type]:>12,} {overall_pct[test_type]:>11.2f}%")

print("\n[6/6] Creating Visualizations...")
sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(15, 11))

test_types_by_agent = pd.crosstab(df['agent'], df['test_type'])
test_types_pct = pd.crosstab(df['agent'], df['test_type'], normalize='index') * 100

agents = sorted(df['agent'].unique())
test_types = ['unit', 'integration', 'e2e', 'general_test', 'no_test']
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

ax1 = axes[0, 0]
x_pos = np.arange(len(agents))
bar_width = 0.15

for idx, test_type in enumerate(test_types):
    percentages = [test_types_pct.loc[agent, test_type] if agent in test_types_pct.index else 0 for agent in agents]
    ax1.bar(x_pos + idx*bar_width, percentages, bar_width, label=test_type, color=colors[idx])

ax1.set_xlabel('Agent', fontsize=11, fontweight='bold')
ax1.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax1.set_title('RQ1: Test Type Distribution by Agent', fontsize=12, fontweight='bold')
ax1.set_xticks(x_pos + bar_width * 2)
ax1.set_xticklabels(agents, rotation=45, ha='right')
ax1.legend(loc='upper right', fontsize=9)
ax1.grid(True, alpha=0.3)

ax2 = axes[0, 1]
overall_counts = df['test_type'].value_counts()
overall_counts = overall_counts.reindex(test_types)

wedges, texts, autotexts = ax2.pie(overall_counts, labels=test_types, autopct='%1.1f%%',
                                     colors=colors, startangle=90, textprops={'fontsize': 10})
ax2.set_title('RQ1: Overall Test Type Distribution', fontsize=12, fontweight='bold')

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')

ax3 = axes[1, 0]
agent_rates = rq1_df.sort_values('Percentage', ascending=True)
y_pos = np.arange(len(agent_rates))

ax3.barh(y_pos, agent_rates['Percentage'], color='#2ca02c', alpha=0.8)
ax3.set_yticks(y_pos)
ax3.set_yticklabels(agent_rates['Agent'])
ax3.set_xlabel('Percentage of PRs with Tests (%)', fontsize=11, fontweight='bold')
ax3.set_title('RQ1: Test Contribution Rate by Agent', fontsize=12, fontweight='bold')
ax3.set_xlim(0, 100)

for i, (idx, row) in enumerate(agent_rates.iterrows()):
    ax3.text(row['Percentage'] + 1, i, f"{row['Percentage']:.1f}%", va='center', fontsize=10, fontweight='bold')

ax3.grid(True, alpha=0.3, axis='x')

ax4 = axes[1, 1]
stacked_data = test_types_by_agent.reindex(columns=test_types)[test_types]

stacked_data.plot(kind='barh', stacked=True, ax=ax4, color=colors)
ax4.set_xlabel('Number of PRs', fontsize=11, fontweight='bold')
ax4.set_title('RQ1: Test Type Counts by Agent (Stacked)', fontsize=12, fontweight='bold')
ax4.legend(title='Test Type', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
ax4.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig('rq1_test_types_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: rq1_test_types_analysis.png")

print("\nSaving Results...")
rq1_df.to_csv('rq1_test_contribution_by_agent.csv', index=False)
print("✓ Saved: rq1_test_contribution_by_agent.csv")

test_detail = []
for agent in df['agent'].unique():
    for test_type in test_types:
        count = len(df[(df['agent'] == agent) & (df['test_type'] == test_type)])
        total_for_agent = len(df[df['agent'] == agent])
        pct = (count / total_for_agent * 100) if total_for_agent > 0 else 0
        test_detail.append({
            'Agent': agent,
            'Test_Type': test_type,
            'Count': count,
            'Percentage': pct
        })

test_detail_df = pd.DataFrame(test_detail)
test_detail_df.to_csv('rq1_test_types_by_agent_detailed.csv', index=False)
print("✓ Saved: rq1_test_types_by_agent_detailed.csv")

df.to_csv('rq1_data_with_classifications.csv', index=False)
print("✓ Saved: rq1_data_with_classifications.csv")

print("\n" + "="*80)
print("✓ RQ1 ANALYSIS COMPLETE")
print("="*80)