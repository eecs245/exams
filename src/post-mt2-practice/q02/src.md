Suppose $$f: \mathbb{R} \to \mathbb{R}$$ is a convex function.

1. Find scalars $$a$$ and $$b$$ such that $$f(3) \leq a f(2) + b f(6)$$.
2. Using the result from part 1, prove that $$f(3) + f(5) \leq f(2) + f(6)$$.

<details markdown="1"><summary>Solution</summary>

**Part 1**

Recall the definition of convexity:

$$f((1-t)x + ty) \leq (1-t)f(x) + tf(y)$$

We want to write $$3$$ as a convex combination of $$2$$ and $$6$$:

$$3 = (1-t)\cdot 2 + t \cdot 6 = 2 + 4t$$

So $$t = \frac{1}{4}$$, meaning

$$a = 1-t = \frac{3}{4}, \qquad b = t = \frac{1}{4}$$

Thus,

$$\boxed{f(3) \leq \frac{3}{4}f(2) + \frac{1}{4}f(6)}$$

**Part 2**

Now write $$5$$ as a convex combination of $$2$$ and $$6$$:

$$5 = (1-t)\cdot 2 + t \cdot 6 = 2 + 4t$$

So here $$t = \frac{3}{4}$$, which gives

$$f(5) \leq \frac{1}{4}f(2) + \frac{3}{4}f(6)$$

Adding this to the inequality from Part 1,

$$f(3) + f(5) \leq \left(\frac{3}{4} + \frac{1}{4}\right)f(2) + \left(\frac{1}{4} + \frac{3}{4}\right)f(6) = f(2) + f(6)$$

Therefore,

$$\boxed{f(3) + f(5) \leq f(2) + f(6)}$$

</details>
