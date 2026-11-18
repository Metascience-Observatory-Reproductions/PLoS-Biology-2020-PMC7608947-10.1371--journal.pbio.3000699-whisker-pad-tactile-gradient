# Reproducing data in "Gradient of tactile properties in the rat whisker pad" with a random number generator

**Summary**

- 3,950 numeric cells of the paper's S1 Data workbook (sheets `fig. 6`, `fig. 7`, `fig. s4`; 80 columns or parts of columns) equal `round(a + b·z)`, where `z` is one stream of MATLAB `randn` draws after `rng('default')` and `a`, `b` are round numbers.
- The 80 blocks are consecutive windows of that stream, read in sheet order (draws 446 to 5057), for example `36 + 4z` for Fig. 7A C3 P150 and `0.69 + 0.1z` for Fig. 6B left arc 1.
- The workbook is described as "all data in the figures", and the captions present the values as firing rates, firing-rate ratios and AUCs of recorded neurons. The paper does not say any were simulated or generated.
- Window lengths equal the paper's neuron counts, negative draws are printed as positive numbers, and AUC columns are held at 1 (observations 3, 5, 6).
- 23 other cells inside the same windows do not reproduce (see "Not explained").

## Paper

Erez Gugig, Hariom Sharma, Rony Azouz. "Gradient of tactile properties in the rat whisker pad". *PLoS Biology* 18(10): e3000699 (2020). DOI: [10.1371/journal.pbio.3000699](https://doi.org/10.1371/journal.pbio.3000699). Europe PMC: [PMC7608947](https://europepmc.org/article/PMC/PMC7608947).

## Dataset

S1 Data ("Data from all main and supporting figures", `pbio.3000699.s005.xlsx`) has one sheet per figure. This repository covers `fig. 6` (firing-rate ratios), `fig. 7` (firing rates, slopes, AUCs) and `fig. s4` (the same with the wheel closer to the pad); `s1_data_fig6_fig7_figs4.csv` transcribes every non-empty cell of the three sheets.

- Data Availability: "All relevant data are within the paper and its Supporting Information files. We have attached an Excel file containing all data in the figures."
- Fig 6 caption: "(B) Normalized firing rate ratio (the ratio between firing rates in response to edges and responses to textures normalized to the highest value across arcs) from the different arcs and at different conditions." and "The underlying data for this Figure can be found in S1 Data."
- Fig 7 caption: "(B) Normalized firing rates (normalized to the maximal firing rates) for all neurons innervating Greek and arc 3 whiskers in response to the different textures." and "(D) AUC for texture discrimination (blue bars) and texture-edge discrimination (red bars) for the different arcs."
- Results: "we recorded extracellularly from 57 TG neurons (Greek: n = 13; arc 1: n = 15; arc 2: n = 9; arc 3: n = 10; arc 4: n = 11)".
- Methods, Animals and surgery: "which is a Matlab-based (Mathworks, Natick, MA) spike-sorting software."

Nothing in the Methods, captions or Data Availability statement mentions simulated, random or generated values.

## Finding

```matlab
rng('default');                  % Mersenne Twister, seed 5489 (rng(0) is the same)
z = randn(5057, 1);              % one stream; each column below is a window of it
round1 = @(x) round(10*x)/10;  round4 = @(x) round(1e4*x)/1e4;
fig7_A_P150 = round1(36 + 4*z(805:879));          % sheet 'fig. 7',  A3:A77
fig7_A_P220 = round1(30 + 3*z(880:954));          %                  B3:B77
fig6B_left_arc1 = round4(0.69 + 0.1*z(446:460));  % sheet 'fig. 6',  D3:D17
fig7D_8 = round4(min(0.81 + 0.1*z(1929:1988), 1)); % sheet 'fig. 7', Z3:Z62, values above 1 held at 1
% a negative a + b*z is printed as its absolute value
```

- **Windows.** 80 blocks of consecutive draws, `a + b·z`. The 75-row firing-rate columns (Fig. 7A, S4A, S4C) print 1 decimal with integer `a`, `b` (`36 + 4z`, `58 + 10z`, `22 + 7z`, …); ratio, rate and AUC columns print 4 decimals with `a` from 0.07 to 1.0 and `b` from 0.01 to 0.2. Each `(a, b)` is the only pair near it that reproduces its cells (observation 11).
- **Rules.** 3,919 cells are `round(a + b·z)`; 20 cells, where `a + b·z` is negative, are its absolute value; 11 cells of the AUC and slope columns (Fig. 7C, 7D) equal 1 where the draw exceeds 1.
- **Order.** Draws 0–444 match no cell; the windows run from 445 to 5056 in sheet order, with 13 gaps.
- **Not derived.** Every column is a direct `a + b·z`, not a sum, ratio or average of others; the `greek` columns of `fig. 6` (39 cells, all 1) are not generated.
- The paper does not say these values were simulated or randomly generated.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m`. Both end with:

```
3950 of 3950 claimed cells reproduced exactly at their printed precision
```

"Claimed" cells are those in a window that the recipe reproduces; the other 23 are written to `not_reproduced.csv`.

## Published vs generated values

Generated values are `a + b·z` rounded as printed (`compare.csv` has the unrounded ones); first and last rows shown.

**Fig. 7A C3** (sheet `fig. 7`, A3:D77; a + b·z = 36 + 4z, 30 + 3z, 27 + 3z, 18 + 3z)

<table>
<tr><th rowspan="2">row</th><th colspan="2">P150</th><th colspan="2">P220</th><th colspan="2">P400</th><th colspan="2">P800</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>37.5</td><td>37.5</td><td>32.9</td><td>32.9</td><td>29.3</td><td>29.3</td><td>14.6</td><td>14.6</td></tr>
<tr><td>4</td><td>37.6</td><td>37.6</td><td>30.8</td><td>30.8</td><td>32.2</td><td>32.2</td><td>19.7</td><td>19.7</td></tr>
<tr><td>5</td><td>37.6</td><td>37.6</td><td>27.1</td><td>27.1</td><td>23.5</td><td>23.5</td><td>14.8</td><td>14.8</td></tr>
<tr><td colspan="9">…</td></tr>
<tr><td>76</td><td>28.1</td><td>28.1</td><td>26.9</td><td>26.9</td><td>23.0</td><td>23.0</td><td>21.2</td><td>21.2</td></tr>
<tr><td>77</td><td>46.4</td><td>46.4</td><td>29.0</td><td>29.0</td><td>27.4</td><td>27.4</td><td>18.6</td><td>18.6</td></tr>
</table>

**Fig. 6B left** (sheet `fig. 6`, rows 3-17; 0.69 + 0.1z, 0.4 + 0.1z, 0.2 + 0.07z, 0.07 + 0.07z)

<table>
<tr><th rowspan="2">row</th><th colspan="2">arc1</th><th colspan="2">arc2</th><th colspan="2">arc3</th><th colspan="2">Arc 4</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>0.8416</td><td>0.8416</td><td>0.3359</td><td>0.3359</td><td>0.1540</td><td>0.1540</td><td>0.0861</td><td>0.0861</td></tr>
<tr><td>4</td><td>0.6867</td><td>0.6867</td><td>0.5809</td><td>0.5809</td><td>0.1577</td><td>0.1577</td><td>0.1008</td><td>0.1008</td></tr>
<tr><td>5</td><td>0.8536</td><td>0.8536</td><td>0.2920</td><td>0.2920</td><td>0.2124</td><td>0.2124</td><td>0.0268</td><td>0.0268</td></tr>
<tr><td colspan="9">…</td></tr>
<tr><td>11</td><td>0.7513</td><td>0.7513</td><td>0.4942</td><td>0.4942</td><td>0.2229</td><td>0.2229</td><td>0.0184</td><td>0.0184</td></tr>
<tr><td>12</td><td>0.6845</td><td>0.6845</td><td></td><td></td><td>0.1833</td><td>0.1833</td><td>0.0525</td><td>0.0525</td></tr>
<tr><td>13</td><td>0.5781</td><td>0.5781</td><td></td><td></td><td></td><td></td><td>0.1337</td><td>0.1337</td></tr>
</table>

**Fig. 7D texture discrimination** (sheet `fig. 7`, rows 3-92; 0.81 + 0.1z, 0.73 + 0.1z, 0.64 + 0.1z, 0.59 + 0.1z; values above 1 held at 1)

<table>
<tr><th rowspan="2">row</th><th colspan="2">8</th><th colspan="2">7</th><th colspan="2">6</th><th colspan="2">5</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>0.7722</td><td>0.7722</td><td>0.8261</td><td>0.8261</td><td>0.6542</td><td>0.6542</td><td>0.4690</td><td>0.4690</td></tr>
<tr><td>4</td><td>0.8243</td><td>0.8243</td><td>0.6742</td><td>0.6742</td><td>0.8328</td><td>0.8328</td><td>0.4826</td><td>0.4826</td></tr>
<tr><td>5</td><td>0.9705</td><td>0.9705</td><td>0.7193</td><td>0.7193</td><td>0.7071</td><td>0.7071</td><td>0.5227</td><td>0.5227</td></tr>
<tr><td colspan="9">…</td></tr>
<tr><td>59</td><td>0.7611</td><td>0.7611</td><td></td><td></td><td>0.5111</td><td>0.5111</td><td>0.4893</td><td>0.4893</td></tr>
<tr><td>60</td><td>1.0000</td><td>1.0000</td><td></td><td></td><td>0.6458</td><td>0.6458</td><td>0.5287</td><td>0.5287</td></tr>
<tr><td>61</td><td>0.7477</td><td>0.7477</td><td></td><td></td><td>0.5879</td><td>0.5879</td><td>0.5241</td><td>0.5241</td></tr>
<tr><td>62</td><td>1.0000</td><td>1.0000</td><td></td><td></td><td>0.5121</td><td>0.5121</td><td>0.5067</td><td>0.5067</td></tr>
</table>


## Supporting observations (`python checks.py`, numbered as in its output)

1. **Coverage.** The three sheets hold 4,012 numeric cells (row 3 down); 3,973 lie in a window and 3,950 reproduce (`fig. 6` 249 of 250, `fig. 7` 1,376 of 1,395, `fig. s4` 2,325 of 2,328). The other 39 are the `greek` columns of `fig. 6`, all 1.
2. **One stream.** The windows do not overlap and follow the sheet order. The 13 gaps total 639 draws; three (150, 75, 150) are multiples of the 75-row column length.
3. **Window lengths equal neuron counts.** Fig. 6B windows have 15, 9, 10, 11 rows (arcs 1–4) and the `greek` column 13; Fig. 7C has 10, 9, 15, 13; the AUC windows of Fig. 7D, S4B and S4D have 60, 54, 90, 78 = 6 × (10, 9, 15, 13). The Results counts add to 13 + 15 + 9 + 10 + 11 = 58, while the text says 57.
5. **Negative draws.** 20 published cells equal the absolute value of a negative `a + b·z` (expected over the windows: 23.2). 17 are in the `fig. s4` columns with the smallest `a/b` (G, H, I, X); the smallest published value in the 1-decimal windows is 0.0.
6. **Upper limits.** AUC and slope columns hold 11 cells at exactly 1 where the draw exceeds 1. The Fig. 7B windows ("normalized to the maximal firing rates") have 16 draws above 1 with published values below 1. Fig. 6C, normalised "to the highest value across rows", has 27 published cells above 1.
10. **Re-implemented `randn`.** The first 20 draws of `replay.py` equal MATLAB R2026b's `randn(20,1)` after `rng('default')` at 4 decimals; the largest draw (3.742) uses the tail branch.
11. **Uniqueness.** For 80 of 80 windows, no other `(a, b)` within ±10 steps of the printed precision reproduces the same cells.

## Not explained

- **23 cells inside the windows** (`not_reproduced.csv`). 18 have a draw above 1 and a smaller published value: Fig. 7B arc 3 (K5, K13, K14, K18, K20, K21, L11), Fig. 7B Greek (P9, P16, P17, P19, P20, P24, P25, Q4, Q11), Fig. 7C V8 and Fig. 6B middle J17. Five are exactly 0.1 or 0.2 below the draw (J17, P9, K14, K18, V8), and four published values occur in two columns each (0.7747 in K13 and P17, 0.8942 in K14 and Q11, 0.8167 in K20 and P24, 0.8061 in K21 and P25). The other five: Fig. 7C V3 (published 1, draw 0.8616), S4A D14 (10.2 vs −1.41), and three cells one step above the rounded draw, which lies within 5·10⁻⁵ of a rounding boundary (Fig. 7A I54: 6.4 vs 6.3500; S4A D28: 14.6 vs 14.5500; S4A I14: 9.8 vs 9.7500).
- **Draws 0–444 and the 13 gaps** (639 draws) match no published cell.
- **`fig. 6` columns E, K, Q** (`greek`, 13 cells each, all 1): constants, not testable.
- **Other sheets** (`fig.1;S1;S2;S3`, `fig. 2`–`fig. 4`, `fig.5`): no window found; `window_search.py` (output in `screen/`) gives no correlation above 0.63 for runs of 20 or more cells, as chance does over about 5,900 windows. The 10-row columns of `fig. 4` cannot be excluded this way. The original screen (`screen/screen_findings.v2.json`) flagged only the three sheets used here.
- The `a`, `b` pairs and the abs and cap rules are fitted to the published cells; what applied them is not shown.

## Open checks

- `replay.m` was run in GNU Octave 8.4 only (Octave's `randn` differs, so `zig_randn_from_state.m` rebuilds MATLAB's); the MATLAB branch (`rng('default'); randn`) was not run here.
- The re-implemented `randn` matched a MATLAB R2026b export of 16,000 draws (largest difference 6·10⁻¹⁵); the export is not in this repository, and `checks.py` compares only 20 draws.
- The authors' bioRxiv preprint ([10.1101/2020.02.27.967778](https://doi.org/10.1101/2020.02.27.967778), 27 February 2020) was not retrieved (HTTP 429), so no earlier version was compared.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- `randn` is a 256-layer ziggurat (Marsaglia and Tsang) on the Mersenne Twister's 32-bit words. Each attempt takes two words `a`, `b`: layer = (`b` >> 24) + 1 mod 256; signed 53-bit mantissa = ((`a` >> 3) << 24 | `b` & 0xFFFFFF) − 2⁵²; value = mantissa × layer width. An attempt above the layer's bound takes two more words for a 53-bit uniform (wedge test); the base layer runs the tail algorithm. This matches MATLAB to about 1·10⁻¹⁴, so `generated` in `compare.csv` is exact only to that level.
- Stream positions in the CSVs are 0-based; MATLAB indices are one more. `rng(0)` and `rng('default')` both select seed 5489; `mt19937_seed5489_state.txt` is its initial state (624 words, then 1).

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
| F1B1 | pbio.3000699.s005.xlsx [fig. 6], column 'arc2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 647–665 | — of 19 |
| F1B2 | pbio.3000699.s005.xlsx [fig. 6], column 'arc3' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 743–758 | — of 16 |
| F1B3 | pbio.3000699.s005.xlsx [fig. 6], column 'arc2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 775–790 | — of 16 |
| F1B4 | pbio.3000699.s005.xlsx [fig. 6], column 'arc3' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 632–646 | — of 15 |
| F1B5 | pbio.3000699.s005.xlsx [fig. 6], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 445–459 | — of 15 |
| F1B6 | pbio.3000699.s005.xlsx [fig. 6], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 557–571 | — of 15 |
| F1B7 | pbio.3000699.s005.xlsx [fig. 6], column 'Fig. 6B left' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 602–615 | — of 14 |
| F1B8 | pbio.3000699.s005.xlsx [fig. 6], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 512–525 | — of 13 |
| F1B9 | pbio.3000699.s005.xlsx [fig. 6], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 791–803 | — of 13 |
| F1B10 | pbio.3000699.s005.xlsx [fig. 6], column 'Fig. 6B middle' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 707–718 | — of 12 |
| F1B11 | pbio.3000699.s005.xlsx [fig. 6], column 'Fig. 6B right' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 591–601 | — of 11 |
| F1B12 | pbio.3000699.s005.xlsx [fig. 6], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 685–694 | — of 10 |
| F1B13 | pbio.3000699.s005.xlsx [fig. 6], column 'arc3' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 536–545 | — of 10 |
| F1B14 | pbio.3000699.s005.xlsx [fig. 6], column 'arc3' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 581–590 | — of 10 |
| F1B15 | pbio.3000699.s005.xlsx [fig. 6], column 'arc2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 460–468 | — of 9 |
| F2B1 | pbio.3000699.s005.xlsx [fig. 7], column '6.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2042–2131 | — of 90 |
| F2B2 | pbio.3000699.s005.xlsx [fig. 7], column '2.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2324–2413 | — of 90 |
| F2B3 | pbio.3000699.s005.xlsx [fig. 7], column '5.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2132–2209 | — of 78 |
| F2B4 | pbio.3000699.s005.xlsx [fig. 7], column '1.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2414–2491 | — of 78 |
| F2B5 | pbio.3000699.s005.xlsx [fig. 7], column 'Fig. 7A C3' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 804–878 | — of 75 |
| F2B6 | pbio.3000699.s005.xlsx [fig. 7], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 879–953 | — of 75 |
| F2B7 | pbio.3000699.s005.xlsx [fig. 7], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 954–1028 | — of 75 |
| F2B8 | pbio.3000699.s005.xlsx [fig. 7], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1179–1253 | — of 75 |
| F2B9 | pbio.3000699.s005.xlsx [fig. 7], column 'Fig. 7A b' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1254–1328 | — of 75 |
| F2B10 | pbio.3000699.s005.xlsx [fig. 7], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1329–1403 | — of 75 |
| F2B11 | pbio.3000699.s005.xlsx [fig. 7], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1404–1478 | — of 75 |
| F2B12 | pbio.3000699.s005.xlsx [fig. 7], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1479–1553 | — of 75 |
| F2B13 | pbio.3000699.s005.xlsx [fig. 7], column 'Fig. 7D texture/edge discrimination' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2210–2269 | — of 60 |
| F2B14 | pbio.3000699.s005.xlsx [fig. 7], column 'Fig. 7D texture discrimination' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1928–1984 | — of 57 |
| F2B15 | pbio.3000699.s005.xlsx [fig. 7], column '3.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2270–2323 | — of 54 |
| F2B16 | pbio.3000699.s005.xlsx [fig. 7], column '7.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1988–2016 | — of 29 |
| F2B17 | pbio.3000699.s005.xlsx [fig. 7], column '7.0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2018–2041 | — of 24 |
| F2B18 | pbio.3000699.s005.xlsx [fig. 7], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1738–1760 | — of 23 |
| F2B19 | pbio.3000699.s005.xlsx [fig. 7], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1669–1691 | — of 23 |
| F2B20 | pbio.3000699.s005.xlsx [fig. 7], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1715–1737 | — of 23 |
| F2B21 | pbio.3000699.s005.xlsx [fig. 7], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1693–1714 | — of 22 |
| F2B22 | pbio.3000699.s005.xlsx [fig. 7], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1655–1668 | — of 14 |
| F2B23 | pbio.3000699.s005.xlsx [fig. 7], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1632–1645 | — of 14 |
| F2B24 | pbio.3000699.s005.xlsx [fig. 7], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1780–1792 | — of 13 |
| F2B25 | pbio.3000699.s005.xlsx [fig. 7], column 'greek' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1795–1807 | — of 13 |
| F3B1 | pbio.3000699.s005.xlsx [fig. s4], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3383–3472 | — of 90 |
| F3B2 | pbio.3000699.s005.xlsx [fig. s4], column 'arc1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3293–3382 | — of 90 |
| F3B3 | pbio.3000699.s005.xlsx [fig. s4], column 'row c' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4607–4696 | — of 90 |
| F3B4 | pbio.3000699.s005.xlsx [fig. s4], column 'row c' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4889–4978 | — of 90 |
| F3B5 | pbio.3000699.s005.xlsx [fig. s4], column 'greek' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3473–3550 | — of 78 |
| F3B6 | pbio.3000699.s005.xlsx [fig. s4], column 'greek' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3665–3742 | — of 78 |
| F3B7 | pbio.3000699.s005.xlsx [fig. s4], column 'row d' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4697–4774 | — of 78 |
| F3B8 | pbio.3000699.s005.xlsx [fig. s4], column 'row d' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4979–5056 | — of 78 |
| F3B9 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4A C3' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2504–2578 | — of 75 |
| F3B10 | pbio.3000699.s005.xlsx [fig. s4], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2579–2653 | — of 75 |
| F3B11 | pbio.3000699.s005.xlsx [fig. s4], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2654–2728 | — of 75 |
| F3B12 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4C row D' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3743–3817 | — of 75 |
| F3B13 | pbio.3000699.s005.xlsx [fig. s4], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3968–4042 | — of 75 |
| F3B14 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4C row A' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4193–4267 | — of 75 |
| F3B15 | pbio.3000699.s005.xlsx [fig. s4], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4268–4342 | — of 75 |
| F3B16 | pbio.3000699.s005.xlsx [fig. s4], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4343–4417 | — of 75 |
| F3B17 | pbio.3000699.s005.xlsx [fig. s4], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4418–4492 | — of 75 |
| F3B18 | pbio.3000699.s005.xlsx [fig. s4], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4043–4117 | — of 74 |
| F3B19 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4A b' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2804–2872 | — of 69 |
| F3B20 | pbio.3000699.s005.xlsx [fig. s4], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2741–2803 | — of 63 |
| F3B21 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4B texture discrimination' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3179–3238 | — of 60 |
| F3B22 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4B texture/edge discrimination' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3551–3610 | — of 60 |
| F3B23 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4D texture discrimination' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4493–4552 | — of 60 |
| F3B24 | pbio.3000699.s005.xlsx [fig. s4], column 'Fig. s4D texture/edge discrimination' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4775–4834 | — of 60 |
| F3B25 | pbio.3000699.s005.xlsx [fig. s4], column 'arc2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3239–3292 | — of 54 |
| F3B26 | pbio.3000699.s005.xlsx [fig. s4], column 'arc2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3611–3664 | — of 54 |
| F3B27 | pbio.3000699.s005.xlsx [fig. s4], column 'row b' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4553–4606 | — of 54 |
| F3B28 | pbio.3000699.s005.xlsx [fig. s4], column 'row b' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4835–4888 | — of 54 |
| F3B29 | pbio.3000699.s005.xlsx [fig. s4], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3113–3153 | — of 40 |
| F3B30 | pbio.3000699.s005.xlsx [fig. s4], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4129–4167 | — of 39 |
| F3B31 | pbio.3000699.s005.xlsx [fig. s4], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2978–3010 | — of 33 |
| F3B32 | pbio.3000699.s005.xlsx [fig. s4], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2886–2909 | — of 24 |
| F3B33 | pbio.3000699.s005.xlsx [fig. s4], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3155–3178 | — of 24 |
| F3B34 | pbio.3000699.s005.xlsx [fig. s4], column 'P400' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2962–2976 | — of 15 |
| F3B35 | pbio.3000699.s005.xlsx [fig. s4], column 'P800' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 4169–4183 | — of 15 |
| F3B36 | pbio.3000699.s005.xlsx [fig. s4], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2911–2924 | — of 14 |
| F3B37 | pbio.3000699.s005.xlsx [fig. s4], column 'P220' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2938–2953 | — of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `s1_data_fig6_fig7_figs4.csv` | every non-empty cell of the three sheets, with section and column headers |
| `replay.py` | rebuilds the stream (NumPy only), regenerates the 3,950 cells, writes `compare.csv` and `not_reproduced.csv` |
| `replay.m`, `zig_randn_from_state.m`, `mt19937_seed5489_state.txt` | the same recipe for MATLAB / GNU Octave |
| `compare.csv`, `not_reproduced.csv` | published, generated and difference per cell: reproduced cells, and the 23 that do not reproduce |
| `checks.py`, `readme_tables.py` | the supporting observations; the tables above |
| `window_search.py`, `screen/` | search of the other five sheets; the original screen's findings |
| `requirements.txt`, `.gitignore` | `numpy`; `sources/` is not committed |
| `sources/` | S1 Data workbook, article PDF and XML (local reference only) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
# optional, needs openpyxl and sources/: python window_search.py > screen/other_sheets_window_search.txt
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (funding statement). "This work was supported by a grant from the Israel Science Foundation 950/17 to RA (https://www.isf.org.il/). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
