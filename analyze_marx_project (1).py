#!/usr/bin/env python3
import os
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx

HERE = os.path.dirname(__file__)
EFILE = os.path.join(HERE, '..', 'data', 'marx_events.csv')
CFILE = os.path.join(HERE, '..', 'data', 'marx_concepts.csv')
OUT   = os.path.join(HERE, '..', 'output')
os.makedirs(OUT, exist_ok=True)

events = pd.read_csv(EFILE)
concepts = pd.read_csv(CFILE)

# --- Timeline: intensity over time
ax = events.sort_values('year').set_index('year')['intensity'].plot(kind='line', title='Historical Intensity over Time')
ax.set_xlabel('Year'); ax.set_ylabel('Intensity (0-1)')
fig = ax.get_figure(); fig.tight_layout()
fig.savefig(os.path.join(OUT, 'intensity_over_time.png')); plt.close(fig)

# --- Composition by type
comp = events.groupby('type')['intensity'].mean().sort_index()
ax = comp.plot(kind='bar', title='Average Intensity: Action vs Publication')
ax.set_xlabel('Type'); ax.set_ylabel('Avg Intensity')
fig = ax.get_figure(); fig.tight_layout()
fig.savefig(os.path.join(OUT, 'avg_intensity_by_type.png')); plt.close(fig)

# --- Events per decade (count)
events['decade'] = (events['year'] // 10) * 10
dec_ct = events.groupby(['decade','type']).size().unstack(fill_value=0)
ax = dec_ct.plot(kind='bar', title='Events per Decade (Action vs Publication)')
ax.set_xlabel('Decade'); ax.set_ylabel('Count')
fig = ax.get_figure(); fig.tight_layout()
fig.savefig(os.path.join(OUT, 'events_per_decade.png')); plt.close(fig)

# --- Concept frequency by era
for era in concepts['era'].unique():
    sub = concepts[concepts['era']==era].sort_values('count', ascending=False)
    ax = sub.set_index('concept')['count'].plot(kind='bar', title=f'Key Concepts — {era}')
    ax.set_xlabel('Concept'); ax.set_ylabel('Count')
    fig = ax.get_figure(); fig.tight_layout()
    fig.savefig(os.path.join(OUT, f'key_concepts_{era.lower()}.png')); plt.close(fig)

# --- Concept shift comparison (stacked)
pivot = concepts.pivot(index='concept', columns='era', values='count').fillna(0)
ax = pivot.plot(kind='bar', title='Concept Shift: Marx → Post-Marx')
ax.set_xlabel('Concept'); ax.set_ylabel('Relative Count')
fig = ax.get_figure(); fig.tight_layout()
fig.savefig(os.path.join(OUT, 'concept_shift.png')); plt.close(fig)

# --- Simple "schools/thinkers" demo network
# Nodes = concepts & eras; Edges connect concepts to their dominant era
G = nx.Graph()
for _, row in concepts.iterrows():
    era = row['era']
    concept = row['concept']
    weight = int(row['count'] // 5) + 1
    G.add_node(era)
    G.add_node(concept)
    if G.has_edge(era, concept):
        G[era][concept]['weight'] += weight
    else:
        G.add_edge(era, concept, weight=weight)

pos = nx.spring_layout(G, seed=7)
plt.figure()
nx.draw_networkx_nodes(G, pos)
nx.draw_networkx_edges(G, pos, width=[G[u][v]['weight'] for u,v in G.edges()])
nx.draw_networkx_labels(G, pos, font_size=8)
plt.axis('off'); plt.tight_layout()
plt.savefig(os.path.join(OUT, 'era_concept_network.png')); plt.close()

# --- Export summary tables
events.to_csv(os.path.join(OUT, 'events_enriched.csv'), index=False)
pivot.to_csv(os.path.join(OUT, 'concept_shift_table.csv'))
print("Analysis complete. Outputs written to output/.")
