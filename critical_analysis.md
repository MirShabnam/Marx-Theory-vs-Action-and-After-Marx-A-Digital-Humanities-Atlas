# Marx — Theory vs Action, and After Marx: Critical Analysis

**Date:** 2025-10-28

## 1) Research Aim
To quantify how Karl Marx emphasized **theory**, **action**, and their **unity (praxis)** in his own writings, and to trace how **post‑Marx history** unfolded along those axes (revolutions, movements, institutes, and theory schools).

## 2) Core Finding on Marx (seed corpus)
Our seed annotation indicates the following **distribution by emphasis** (see `data/marx_seed_tag_share.csv`):
- A significant share is tagged **praxis** (unity), anchored by the *Theses on Feuerbach* and political interventions.
- **Theory** is substantial (e.g., *Capital*; 1859 *Preface*), but **oriented toward transformation**.
- **Action** appears explicitly in programmatic or agitational texts (e.g., *Manifesto*, *Gotha Critique*).

> **Interpretation:** Marx’s philosophy cannot be reduced to either contemplation or activism; it is a **dialectic of theory and action**, where theory is a *weapon* and action is *conscious practice*.

## 3) After Marx — What Happened?
Using `data/post_marx_events_enriched.csv`, we divide events and currents into **action‑leaning**, **theory‑leaning**, and **mixed** buckets, then segment by **period** and **region**.

### a) Period Dynamics
- **1917–1945:** High **action‑leaning** concentration (Russian Revolution, Comintern formation, inter‑war civil wars).
- **1946–1968:** Continues with **state‑socialist consolidations** and decolonization struggles (Yugoslavia, China, Cuba).
- **1969–1989:** Mix of **reforms/movements** (Prague Spring, May ’68, Eurocommunism) and **insurgencies** (Naxalite, Latin America).
- **1990–2008:** **Transitions** and **reappraisals** after 1989; emergence of **post‑Marxist** currents.
- **2009–present:** **Hybridization** — Pink Tide evolutions, eco‑Marxism, digital/AI‑era theory, Kurdish autonomy.

### b) Regional Patterns
- **Europe/USSR & Europe:** Dense early action, then pluralization (Eurocommunism, theory schools).
- **Asia:** Several state‑power events (China, Vietnam, Nepal), continued insurgencies.
- **Latin America:** Cycles of **revolution, electoral socialism,** and new constitutions (Cuba → Pink Tide).
- **Africa:** **Revolutions and wars** (Ethiopia, Angola, Mozambique) alongside anti‑colonial and anti‑apartheid struggles.
- **Transnational:** **Institutions** (Internationals) and **theoretical innovation** (Frankfurt School, post‑Marxism).

> **Synthesis:** Post‑Marx history is **not** merely ‘more theory.’ It alternates between **surges of revolutionary practice** and **waves of theoretical reconstruction**—each informing the other.

## 4) Key Visuals
- `visuals/counts_by_period.png` — Entries by historical period.  
- `visuals/counts_by_region.png` — Entries by region.  
- `visuals/period_stacked_action_theory.png` — Action vs theory across periods (stacked).  
- `visuals/region_stacked_action_theory.png` — Action vs theory by region (stacked).

## 5) Method & Reproducibility
- **Schema & Annotation Guide** ensure transparent coding of passages and events.
- **Buckets** are rule‑based; **disagreements** should be resolved via double‑coding and κ (Cohen) reliability.
- All plots are reproducible from CSVs in `data/`.

## 6) Limitations & Next Steps
- **Coverage** is wide but not exhaustive; add entries for **South Yemen (PDRY)**, **Grenada 1979**, **Rojava**, **Burkina Faso (Sankara)**, **South Yemen PDRY**, **PDRY reunification**, and **Afro‑Asian movements**.
- Build **interactive dashboards** (filters by period/region/tag) and **text‑event linkages** (TEI passages → event nodes).
- Add **full citations** per row for a scholarly release.

## 7) Conclusion
From Marx to the present, the **pendulum swings** between **action** and **theory**—but the **center of gravity** is **praxis**: theory that **changes** the world and action that is **self‑aware**. This project converts that dialectic into **data**, **visuals**, and **public scholarship**.
