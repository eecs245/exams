Let $$f: \mathbb{R} \to \mathbb{R}$$ be convex, and suppose $$f(0)=0$$.

Prove that for all **non-negative** values of $$x$$ and $$y$$,

$$
f(x)+f(y) \leq f(x+y)
$$

_Hints:_

- First, handle the easy case, $$x+y=0$$.
- If $$x+y>0$$, define
  $$
  t=\frac{x}{x+y}.
  $$
  Why must $$t\in[0,1]$$?

- Rewrite $$x$$ as
  $$x=t(x+y)$$ using the definition of $$t$$ above. Then, use the fact from [Lab 10](https://eecs245.org/wn26/resources/labs/lab10/lab10.pdf) that for a convex function with $$f(0)=0$$,

  $$f(tu)\leq t\,f(u)\qquad\text{for }t\in[0,1]$$

- Do the same for $$y$$ by writing $$y=(1-t)(x+y)$$.

- Add the two inequalities you get.

<details markdown="1"><summary>Solution</summary>

If $$x+y=0$$, then since $$x,y\ge 0$$, we must have $$x=y=0$$. So

$$
f(x+y)=f(0)=0=f(0)+f(0)=f(x)+f(y)
$$

Now assume $$x+y>0$$, and let

$$
t=\frac{x}{x+y}
$$

Because $$x$$ and $$y$$ are both non-negative and $$x + y > 0$$, it must be that $$x + y \geq x$$, so $$0 \leq \frac{x}{x+y} \leq 1$$.

Also, as the hint suggestions, we can write

$$
x=t(x+y)
$$

Since $$f$$ is convex and $$f(0)=0$$, we know that for any $$u\in\mathbb{R}$$ and any $$t\in[0,1]$$,

$$
f(tu)\le t\,f(u)
$$

Applying this with $$u=x+y$$, we get

$$
f(x)=f(t(x+y))\le t\,f(x+y)
$$

Also,

$$
y=(1-t)(x+y)
$$

and $$1-t\in[0,1]$$, so similarly,

$$
f(y)=f((1-t)(x+y))\le (1-t)\,f(x+y)
$$

Adding these inequalities gives

$$
f(x)+f(y)\le t\,f(x+y)+(1-t)\,f(x+y)=f(x+y)
$$

Therefore,

$$
f(x) + f(y) \leq f(x+y)
$$

as needed!

One way this is phrased is that $$f$$ is **superadditive** on the nonnegative reals, as long as it is convex and $$f(0)=0$$. "Super" means "greater than" in this context. (If $$f$$ were a linear transformation, it would just be additive: $$f(x+y) = f(x) + f(y)$$.)

</details>
