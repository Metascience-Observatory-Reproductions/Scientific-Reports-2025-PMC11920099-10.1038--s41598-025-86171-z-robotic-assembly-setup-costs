# Reproducing data in "Cost-efficient design and optimization of robotic assembly lines using a non-dominated sorting genetic algorithm framework" with a random number generator

**Summary**

- All 30 "Setup cost" values in Table 2 (case study problem-1: 10 tasks, robots r1, r2 and r3) equal the output of NumPy's legacy Mersenne Twister, seed 5489 (MATLAB's default stream), scaled as `50000 + 50000 * u` and rounded to an integer: 30 of 30 cells.
- The 30 values are consecutive draws, stream positions 3949-3978 (zero-based), taken column by column (r1, then r2, then r3). 3,949 earlier draws are not matched to anything published.
- The paper presents Table 2 as the data of a case study that, according to its abstract, was "taken from the literature". It does not say the setup costs were drawn at random.
- The Table 3 setup costs (case study problem-2) and the Table 2 task times are not reproduced by this stream (see "Not explained"). Table 5 repeats Table 3's rows 35 to 11, in reverse order, for robots r1-r4.

## Paper

R. Naresh, G. Kanagaraj, Jayant Giri, Vincent F. Yu, Amanullah Fatehmulla, Saurav Mallik. "Cost-efficient design and optimization of robotic assembly lines using a non-dominated sorting genetic algorithm framework". *Scientific Reports* 15, article 9367 (2025). DOI: [10.1038/s41598-025-86171-z](https://doi.org/10.1038/s41598-025-86171-z). Europe PMC: [PMC11920099](https://europepmc.org/article/PMC/PMC11920099).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 2, "The data for the case study Problem-1." It has 10 tasks and, for each of three robots, a "Task Time" and a "Setup cost" column. The paper describes it in the section "Computational experiments and numerical insights", subsection "Case study problem-1": "Table 2 displays the task time and setup cost required for each robot to complete every task." The same section opens: "This section evaluates the effectiveness of the proposed total cost approach for the robotic assembly line balancing problem by applying it to two case studies: one based on the work of Yoosefelahi et al." The abstract says: "The effectiveness of the proposed approach is validated through three case study problems taken from the literature". The Data availability statement says: "The datasets used and/or analysed during the current study available from the corresponding author on reasonable request."

The setup costs enter the paper's cost objective (the section "Problem description": "the first term represents the robot setup cost").

## Finding

```matlab
rng('default');                      % Mersenne Twister, seed 5489
rand(3949, 1);                       % 3,949 draws not matched to anything published
u = rand(10, 3);                     % one column per robot r1, r2, r3
setup_cost = round(50000 + 50000*u); % Table 2, "Setup cost" columns
```

- Range: uniform on [50,000, 100,000), printed as integers. The published values lie between 51,307 and 99,695.
- Stream positions 3949-3978: robot r1 uses 3949-3958, r2 uses 3959-3968, r3 uses 3969-3978. The 30 cells are one block read in column order.
- Published minus generated (before rounding) lies between -0.489 and 0.417 in every cell, as rounding to an integer requires.
- The paper does not say that the setup costs were simulated or drawn at random. The only randomness it describes belongs to the genetic algorithm: random chromosomes, crossover points and mutation points.
- There are no derived columns here. The task-time columns are not reproduced (see below).

`python replay.py` regenerates the cells and writes `compare.csv`; it ends with `30 of 30 published Table 2 setup-cost cells reproduced (numpy RandomState(5489), draws 3949-3978).` (`octave --no-gui --quiet replay.m` ends with the same count.)

## Published vs generated values

Generated values are `50000 + 50000*u`, rounded to an integer as printed. `compare.csv` holds the unrounded values and the differences.

<table>
<tr><th rowspan="2">Tasks</th><th colspan="2">r1 Setup cost</th><th colspan="2">r2 Setup cost</th><th colspan="2">r3 Setup cost</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>51,307</td><td>51,307</td><td>60,651</td><td>60,651</td><td>87,203</td><td>87,203</td></tr>
<tr><td>2</td><td>89,289</td><td>89,289</td><td>76,116</td><td>76,116</td><td>72,145</td><td>72,145</td></tr>
<tr><td>3</td><td>96,128</td><td>96,128</td><td>69,868</td><td>69,868</td><td>52,650</td><td>52,650</td></tr>
<tr><td>4</td><td>74,616</td><td>74,616</td><td>73,955</td><td>73,955</td><td>54,391</td><td>54,391</td></tr>
<tr><td>5</td><td>91,701</td><td>91,701</td><td>99,695</td><td>99,695</td><td>89,899</td><td>89,899</td></tr>
<tr><td>6</td><td>56,568</td><td>56,568</td><td>80,224</td><td>80,224</td><td>82,779</td><td>82,779</td></tr>
<tr><td>7</td><td>87,989</td><td>87,989</td><td>97,245</td><td>97,245</td><td>51,617</td><td>51,617</td></tr>
<tr><td>8</td><td>96,287</td><td>96,287</td><td>74,522</td><td>74,522</td><td>77,853</td><td>77,853</td></tr>
<tr><td>9</td><td>91,635</td><td>91,635</td><td>71,897</td><td>71,897</td><td>85,990</td><td>85,990</td></tr>
<tr><td>10</td><td>62,970</td><td>62,970</td><td>88,633</td><td>88,633</td><td>55,520</td><td>55,520</td></tr>
</table>

## Supporting observations

`python checks.py` prints each of these.

1. **Range.** The 30 Table 2 setup costs lie between 51,307 and 99,695; the 175 Table 3 setup costs lie between 5,172 and 99,761. Table 2's task times lie between 7 and 30, Table 3's between 25 and 183.
2. **Residuals.** Published minus generated lies between -0.489 and 0.417 in all 30 cells. The generated values run from 51,307.32 to 99,695.18.
3. **Reused data.** Table 5 (case study problem-3, 25 tasks, robots r1-r4) equals Table 3 rows 35 down to 11 for robots r1-r4, in task time and setup cost: 200 of 200 cells. The paper says case study 3 is "derived from Case Study Problem 3 presented in Ref." 35.
4. **Search for other columns.** An affine search over the first 2,000,000 draws of this seed (strides 1, 2, 5, 10) finds Table 2 robot r1's setup costs at position 3949, and finds none of the five Table 3 setup-cost columns. `rngdetect screen` on the Table 3 columns also reported no match (`screen/`).
5. **Task times.** The 30 Table 2 task times, compared with every 30-draw window of the first 200,000 draws, give a largest correlation of 0.74 (a linear map would give 1.00).
6. **The paper's own counts.** In Table 11 the NSGA-mCAP total cost is lower than Yoosefelahi et al.'s in 40 of 47 rows (equal in 5) and uses fewer workstations in 17; the abstract says 42 of 47 and 16 of 47. In Table 12 the counts are 108 of 112 and 67 of 112; the abstract says 108 and 66. Whether these differences come from the way the cells were read here or from the paper is not established.

## Not explained

- **Table 2 task times** (30 integers, 7 to 30): not reproduced by any stream tried (item 5). They may come from the cited source.
- **Table 3 setup costs** (175 values): not found in contiguous or strided runs of the seed-5489 NumPy stream (item 4) and not flagged by `rngdetect` (`screen/t3.csv.*.json`, `screen/t3_setup_concat.csv.*.json`). Table 3 is the table of case study 2, which the paper also attributes to Yoosefelahi et al. Other generators, seeds, mappings or sources were not exhaustively tried.
- **The 3,949 earlier draws.** Nothing published matches them. Another part of the same program may have used them.
- **Origin of the Table 2 setup costs.** If they appear in the cited source (Yoosefelahi et al., J. Manuf. Syst. 31, 139-151, 2012), the match would point to that source rather than to this paper. This was not checked.

## Open checks

- Compare Tables 2 and 3 with Yoosefelahi et al. (2012), and Table 5 with Nilakantan et al. (2015, Ref. 35 of the paper). Neither was fetched.
- Ask the authors how the setup costs were obtained. They have not been contacted.
- Whether the Table 11 and 12 counts in item 6 are a reading difference.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'Setup cost' | `np.random.seed(5489)`, then `50000 + 50000 * np.random.random_sample(3959)` | `rng('default')`, then `50000 + 50000 * rand(3959, 1)` | 3949–3958 | 10 of 10 |
| F1B2 | Table 2, column 'Setup cost' | `np.random.seed(5489)`, then `50000 + 50000 * np.random.random_sample(3969)` | `rng('default')`, then `50000 + 50000 * rand(3969, 1)` | 3959–3968 | 10 of 10 |
| F1B3 | Table 2, column 'Setup cost' | `np.random.seed(5489)`, then `50000 + 50000 * np.random.random_sample(3979)` | `rng('default')`, then `50000 + 50000 * rand(3979, 1)` | 3969–3978 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table2_case_study_problem_1.csv` | Table 2 as published (task times and setup costs) |
| `table3_case_study_problem_2.csv`, `table5_case_study_problem_3.csv` | Tables 3 and 5 as published, for `checks.py` |
| `table11_pareto_comparison_case1.csv`, `table12_pareto_comparison_case2.csv` | first five columns of Tables 11 and 12, for `checks.py` |
| `replay.py` | NumPy replay of the 30 setup costs; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `compare.csv` | published, generated (unrounded) and difference per cell |
| `checks.py` | the supporting observations above |
| `screen/` | input CSVs and saved `rngdetect screen` output for Table 3 |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "The authors extend their appreciation to Researchers Supporting Project number (RSPD2025R1041), King Saud University, Riyadh, Saudi Arabia, for financial assistance."
