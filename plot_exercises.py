from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

OUT = Path(__file__).parent / "graphs"
OUT.mkdir(exist_ok=True)

def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=180, bbox_inches="tight")
    plt.close(fig)

# Exercise 10: crisp regions in the Euclidean plane.
x = np.linspace(-1.5, 1.5, 500)
y = np.linspace(-1.5, 1.5, 500)
X, Y = np.meshgrid(x, y)
A = (X >= 0) & (Y > 0)
B = (X**2 + Y**2 <= 1)
regions = [
    (A | B, "Exercise 10a: A union B", "A ∪ B"),
    (A & B, "Exercise 10b: A intersection B", "A ∩ B"),
    (A & ~B, "Exercise 10c: A minus B", "A − B"),
    (A ^ B, "Exercise 10d: symmetric difference", "A ⊕ B"),
]
fig, axes = plt.subplots(2, 2, figsize=(10, 9))
for ax, (mask, title, _) in zip(axes.flat, regions):
    ax.contourf(X, Y, mask.astype(float), levels=[0.5, 1.5], alpha=0.45)
    ax.contour(X, Y, X**2 + Y**2, levels=[1], linewidths=1)
    ax.axhline(0, linewidth=0.8)
    ax.axvline(0, linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
    ax.set_title(title); ax.set_xlabel("x"); ax.set_ylabel("y")
save(fig, "exercise10.png")

# Exercise 13: triangular fuzzy sets and their min/max operations.
x = np.linspace(4.5, 8.5, 800)
def triangle(x, a, b, c):
    return np.maximum(0, np.minimum((x-a)/(b-a), (c-x)/(c-b)))
A13 = triangle(x, 5, 6, 7)
B13 = triangle(x, 6, 7, 8)
C13 = np.minimum(A13, B13)
D13 = np.maximum(A13, B13)
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(x, A13, label="A = triangle(5, 6, 7)")
ax.plot(x, B13, label="B = triangle(6, 7, 8)")
ax.plot(x, C13, label="C = A ∩ B = min(A, B)", linewidth=2.5)
ax.plot(x, D13, label="D = A ∪ B = max(A, B)", linewidth=2.5)
ax.set(xlabel="x", ylabel="Membership μ(x)", title="Exercise 13: fuzzy set operations", ylim=(-0.05, 1.05))
ax.grid(True); ax.legend()
save(fig, "exercise13.png")

# Exercise 14.
x = np.linspace(0.001, 6, 800)
def jumpdown(x, a, b):
    return np.where(x <= a, 1, np.where(x >= b, 0, (b-x)/(b-a)))
A14 = triangle(x, 2, 3, 4)
B14 = jumpdown(x, 2, 3)
C14 = np.maximum(A14, B14)
D14 = np.minimum(A14, B14)
E14 = np.maximum(1-A14, 1-B14)
fig, ax = plt.subplots(figsize=(9, 5))
for values, label in [(A14, "A: triangle(2,3,4)"), (B14, "B: jumpdown(2,3)"),
                      (C14, "C = A ∪ B"), (D14, "D = A ∩ B"), (E14, "E = ¬A ∪ ¬B")]:
    ax.plot(x, values, label=label)
ax.set(xlabel="x", ylabel="Membership μ(x)", title="Exercise 14: fuzzy set operations", ylim=(-0.05, 1.05))
ax.grid(True); ax.legend()
save(fig, "exercise14.png")

# Exercise 15.
x = np.linspace(0.001, 9.999, 1000)
def trapezoid(x, a, b, c, d):
    return np.maximum(0, np.minimum(np.minimum((x-a)/(b-a), 1), (d-x)/(d-c)))
def jumpup(x, a, b):
    return np.where(x <= a, 0, np.where(x >= b, 1, (x-a)/(b-a)))
A15 = trapezoid(x, 1, 3, 5, 7)
B15 = jumpup(x, 6, 8)
C15 = np.maximum(A15, B15)
D15 = np.minimum(A15, B15)
fig, ax = plt.subplots(figsize=(9, 5))
for values, label in [(A15, "A: trapezoid(1,3,5,7)"), (B15, "B: jumpup(6,8)"),
                      (C15, "C = A ∪ B"), (D15, "D = A ∩ B")]:
    ax.plot(x, values, label=label)
ax.set(xlabel="x", ylabel="Membership μ(x)", title="Exercise 15: fuzzy set operations", ylim=(-0.05, 1.05))
ax.grid(True); ax.legend()
save(fig, "exercise15.png")

print(f"Diagrams saved in: {OUT}")
