# Practice Lesson 1a — Sets and Fuzzy Sets

This repository contains worked answers to Exercises 1–15 from **Practice Lesson 1a: Sets and Fuzzy sets**, plus a Python script that creates the requested diagrams.

## What this assignment is about

The worksheet has two parts:

1. **Classical set theory (Exercises 1–10):** membership, union, intersection, difference, complement, symmetric difference, power sets, Cartesian products, intervals, and regions in the plane.
2. **Fuzzy set theory (Exercises 11–15):** membership values between 0 and 1, fuzzy union/intersection/complement, support, core, alpha-levels, and membership-function graphs.

A classical set has yes/no membership. A fuzzy set allows partial membership: 0 means not a member, 1 means fully a member, and values between them mean partial membership.

## Worked answers

### Exercise 1
Given `U` = all first names, `A = {Paul, Peter, Sarah}` and `B = {John, Paul, Henry}`.

- a) `A ∪ B = {Paul, Peter, Sarah, John, Henry}`
- b) `A ∩ B = {Paul}`
- c) `A − B = {Peter, Sarah}`
- d) `A ⊕ B = {Peter, Sarah, John, Henry}`
- e) `Ā = U − A` = all first names except Paul, Peter, and Sarah. The worksheet does not list all first names in `U`, so this is the most precise possible answer.

### Exercise 2
`U = R`, `A = (2, 5]`, `B = [3, 8)`.

- a) `A ∪ B = (2, 8)`
- b) `A ∩ B = [3, 5]`
- c) `A − B = (2, 3)`
- d) `A ⊕ B = (2, 3) ∪ (5, 8)`
- e) `Ā = (-∞, 2] ∪ [8, ∞)`

### Exercise 3
`X = {a, b, c}`.

- a) `|P(X)| = 2³ = 8`
- b) `P(X) = {∅, {a}, {b}, {c}, {a,b}, {a,c}, {b,c}, {a,b,c}}`
- c) The 2-element subsets are `{a,b}`, `{a,c}`, and `{b,c}`.

### Exercise 4
`A = {1, 2}`, `B = {x, y, z}`.

- a) `A × B = {(1,x), (1,y), (1,z), (2,x), (2,y), (2,z)}`
- b) `B × A = {(x,1), (x,2), (y,1), (y,2), (z,1), (z,2)}`
- c) `|A × B| = |A| × |B| = 2 × 3 = 6`

### Exercise 5
`S = {n ∈ Z | -3 < n ≤ 2, n even}`.

- a) `S = {-2, 0, 2}`
- b) `P(S) = {∅, {-2}, {0}, {2}, {-2,0}, {-2,2}, {0,2}, {-2,0,2}}`
- c) There are `3` one-element subsets: `{-2}`, `{0}`, `{2}`.

### Exercise 6
The universe is `Z`. Interpret the worksheet's interval notation as `A = Z ∩ [0,5)` and `B = Z ∩ [-3,7)`.

- a) `A = {0,1,2,3,4}` and `B = {-3,-2,-1,0,1,2,3,4,5,6}`
- b) `A ∪ B = {-3,-2,-1,0,1,2,3,4,5,6}`
- f) `A ∩ B = {0,1,2,3,4}`
- g) `A ⊆ B` (every element of A is also in B).

### Exercise 7
The universe is `Z`, with `A = Z ∩ [0,5)` and `B = Z ∩ [-2,4)`.

- a) `A = {0,1,2,3,4}` and `B = {-2,-1,0,1,2,3}`
- b) `Ā = Z − A = {...,-3,-2,-1,5,6,7,...}`
- c) `Ā ∩ B = {-2,-1}`

### Exercise 8
`A = {-5,-4,-3,-2,-1,0}`, `B = {-2,-1,0,1,2,3}`.

`A ⊕ B` contains elements in exactly one of the two sets:
`A ⊕ B = {-5,-4,-3,1,2,3}`.

### Exercise 9
The universe is `N₀ = {0,1,2,...}`. Interpret the intervals as `A = N₀ ∩ (-3,5]` and `B = N₀ ∩ (-20,4)`.

- a) `A = {0,1,2,3,4,5}` and `B = {0,1,2,3}`
- b) `A ∩ B = {0,1,2,3}`

### Exercise 10
The universe is the Euclidean plane. The second definition on the worksheet is printed as `A` again; it is evidently intended to define **B**:
- `A = {(x,y) | x ≥ 0 and y > 0}` (the open upper-right quadrant, including the positive y-axis)
- `B = {(x,y) | x² + y² ≤ 1}` (the closed unit disk)

The four requested regions are shown in `graphs/exercise10.png`:
- a) `A ∪ B`: points in either region.
- b) `A ∩ B`: points in both regions.
- c) `A − B`: points in A but outside the disk.
- d) `A ⊕ B`: points in exactly one of A and B.

### Exercise 11
Use the standard fuzzy operations from the worksheet: complement `1 − μ`, union `max`, intersection `min`.

`A = [0.3, 0.6, 0.7, 0.2]`, `B = [0.9, 0.8, 0, 0.1]`, `C = [0.4, 0.5, 1, 0]`.

- `¬A = [0.7, 0.4, 0.3, 0.8]`
- `¬C = [0.6, 0.5, 0, 1]`
- a) `D = (¬A ∪ B) ∩ ¬C = [0.6, 0.5, 0, 0.8]`
- b) `E = ¬A ∪ (B ∩ C) = [0.7, 0.5, 0.3, 0.8]`
- c) `F = B ∪ ¬B = [1, 1, 1, 1]`
- d) `G = B ∩ ¬B = [0, 0, 0, 0]`
- e) `sup(D) = {x₁, x₂, x₄}`; `core(D) = ∅` (no membership value is 1).
- f) Neither `B ⊆ C` nor `C ⊆ B`; therefore neither is a fuzzy subset of the other.
- g) Among the given and calculated sets: `C` and `F` are normal. `A`, `B`, `D`, `E`, and `G` are subnormal.

### Exercise 12
`A = [0.1, 0.2, 0.8, 0.3]`, `B = [0.4, 0.5, 0.6, 0.1]`.
Thus `¬A = [0.9, 0.8, 0.2, 0.7]`.

- a) With the S-norm `a ⊕ b = min(1, a+b)`, `¬A ⊕ B = [1, 1, 0.8, 0.8]`.
- b) With the T-norm `a ⊗ b = max(0, a+b−1)`, `¬A ⊗ B = [0.3, 0.3, 0, 0]`.
- c) The 0.5-level set of B includes values greater than or equal to 0.5: `{x₁, x₂, x₃}`.

### Exercise 13
`A = triangle(x; 5,6,7)` and `B = triangle(x; 6,7,8)`.

- a) `C = A ∩ B` uses the minimum of the two membership functions. It is zero outside `[6,7]`; between 6 and 7 it rises from 0 to 0.5 at `x=6.5`, then falls to 0. It has no core because its maximum membership is only 0.5. See `graphs/exercise13.png`.
- b) For `C`, `sup(C) = (6,7)` and `core(C) = ∅`. For `D = A ∪ B`, `sup(D) = (5,8)` and `core(D) = {6,7}`.

### Exercise 14
Universe `(0,∞)`. `A = triangle(x; 2,3,4)` and `B = jumpdown(x; 2,3)`.

- a) `A` rises linearly from 0 at `x=2` to 1 at `x=3`, then falls linearly to 0 at `x=4`. `B` is 1 for `0 < x ≤ 2`, decreases linearly to 0 between 2 and 3, and is 0 for `x ≥ 3`.
- b) `C = A ∪ B` is the pointwise maximum of A and B.
- c) `D = A ∩ B` is the pointwise minimum of A and B.
- d) `E = ¬A ∪ ¬B = max(1−A, 1−B)`.
- Graphs are in `graphs/exercise14.png`.

### Exercise 15
Universe `(0,10)`. `A = trapezoid(x; 1,3,5,7)` and `B = jumpup(x; 6,8)`.

- a) `A` is 0 up to x=1, rises to 1 from x=1 to x=3, stays at 1 from x=3 to x=5, falls to 0 from x=5 to x=7, and is 0 afterwards. `B` is 0 up to x=6, rises to 1 between x=6 and x=8, and remains 1 afterwards.
- b) `C = A ∪ B = max(A,B)`.
- c) `D = A ∩ B = min(A,B)`.
- Graphs are in `graphs/exercise15.png`.

## Run the graph script

Install Python 3 and the dependencies, then run:

```bash
python -m pip install -r requirements.txt
python plot_exercises.py
```

The script saves the diagrams in the `graphs/` folder.

## Upload this project to GitHub

1. Sign in to GitHub and create a **new public repository** (for example, `sets-and-fuzzy-sets-exercises`). Do not initialize it with another README if you plan to upload this folder as-is.
2. Download or copy this project folder to your computer and extract it if it is zipped.
3. Open a terminal in the project folder.
4. Run these commands, replacing the example URL with your repository's URL:

```bash
git init
git add .
git commit -m "Complete sets and fuzzy sets exercises"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/sets-and-fuzzy-sets-exercises.git
git push -u origin main
```

5. Refresh the GitHub repository page. You should see `README.md`, `plot_exercises.py`, `requirements.txt`, and the `graphs` folder.

**Important:** Review the answers and make sure you understand them before submitting. Exercise 10 contains a likely typo in the worksheet (the second set is labelled A instead of B), and Exercises 6–7 use interval notation to define integer sets; the answers interpret those as the integers inside each interval.
