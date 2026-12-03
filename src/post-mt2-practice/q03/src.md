As we've seen several times, the variance of a dataset $$x_1, x_2, ..., x_n$$ is defined by

$$\sigma_x^2 = \frac{1}{n}\sum_{i=1}^n (x_i - \bar{x})^2$$

where $$\bar{x} = \text{Mean}(x_1, x_2, ..., x_n)$$. By expanding the summation, we find that

$$\sigma_x^2 = \frac{1}{n}\sum_{i=1}^n x_i^2 - \bar{x}^2$$

Another way of writing this is

$$\sigma_x^2 = \text{Mean}(x_1^2, ..., x_n^2) - (\text{Mean}(x_1, ..., x_n))^2$$

Since $$\sigma_x^2 \geq 0$$, this implies

$$\text{Mean}(x_1^2, ..., x_n^2) \geq (\text{Mean}(x_1, ..., x_n))^2$$

The inequality above can be expressed more generally as

$$\boxed{\text{Mean}(g(x_1), g(x_2), ..., g(x_n)) \ge g(\text{Mean}(x_1, ..., x_n))}$$

This is known as Jensen's inequality, and it is true for all convex functions $$g(x)$$.

1. Using the second derivative test, prove that $$g(x) = -\log(x)$$ is convex on $$(0, \infty)$$.
2. Suppose $$x_1, x_2, ..., x_n$$ are all positive. Using Jensen's inequality with $$g(x) = -\log(x)$$, prove the AM-GM inequality:

   $$\frac{x_1 + x_2 + ... + x_n}{n} \geq (x_1 \cdot x_2 \cdot ... \cdot x_n)^{1/n}$$

3. Suppose $$x_1, x_2, ..., x_n$$ are all positive. Using Jensen's inequality with some convex function $$g(x)$$, prove the AM-HM inequality:

   $$\frac{x_1 + x_2 + ... + x_n}{n} \geq \frac{n}{\frac{1}{x_1} + \frac{1}{x_2} + ... + \frac{1}{x_n}}$$

<details markdown="1"><summary>Solution</summary>

**Part 1**

We compute derivatives of $$g(x) = -\log(x)$$:

$$g'(x) = -\frac{1}{x}, \qquad g''(x) = \frac{1}{x^2}$$

For all $$x > 0$$, we have $$g''(x) \ge 0$$. So $$g$$ is convex on $$(0, \infty)$$.

**Part 2**

Apply Jensen's inequality to $$g(x) = -\log(x)$$:

$$\frac{-\log(x_1) - \cdots - \log(x_n)}{n} \ge -\log\left(\frac{x_1 + \cdots + x_n}{n}\right)$$

Multiply by $$-1$$, which flips the inequality:

$$\frac{\log(x_1) + \cdots + \log(x_n)}{n} \le \log\left(\frac{x_1 + \cdots + x_n}{n}\right)$$

Use log rules:

$$\log\left((x_1x_2\cdots x_n)^{1/n}\right) \le \log\left(\frac{x_1 + \cdots + x_n}{n}\right)$$

Exponentiating both sides gives

$$e^{\log\left((x_1x_2\cdots x_n)^{1/n}\right)} \le e^{\log\left(\frac{x_1 + \cdots + x_n}{n}\right)}$$

so

$$ (x_1x_2\cdots x_n)^{1/n} \le \frac{x_1 + x_2 + \cdots + x_n}{n} $$

$$\boxed{\frac{x_1 + x_2 + \cdots + x_n}{n} \ge (x_1x_2\cdots x_n)^{1/n}}$$

Lots of logarithm rules were used above. Make sure you understand the rule used at each step.

**Part 3**

Choose $$g(x) = \frac{1}{x}$$, which is convex on $$(0, \infty)$$ because

$$g'(x) = -\frac{1}{x^2}, \qquad g''(x) = \frac{2}{x^3} > 0 \quad \text{for all } x > 0$$

Apply Jensen's inequality:

$$\frac{1}{n}\left(\frac{1}{x_1} + \frac{1}{x_2} + \cdots + \frac{1}{x_n}\right) \ge \frac{1}{\frac{x_1 + x_2 + \cdots + x_n}{n}}$$

Multiply both sides by $$\text{Mean}(x_1, ..., x_n) = \frac{x_1 + \cdots + x_n}{n}$$:

$$\text{Mean}(x_1, ..., x_n)\cdot \frac{1}{n}\left(\frac{1}{x_1} + \frac{1}{x_2} + \cdots + \frac{1}{x_n}\right) \ge 1$$

So,

$$\text{Mean}(x_1, ..., x_n) \ge \frac{1}{\frac{1}{n}\left(\frac{1}{x_1} + \frac{1}{x_2} + \cdots + \frac{1}{x_n}\right)}$$

and simplifying the right-hand side gives

$$\text{Mean}(x_1, ..., x_n) \ge \frac{n}{\frac{1}{x_1} + \frac{1}{x_2} + \cdots + \frac{1}{x_n}}$$

So,

$$\boxed{\frac{x_1 + x_2 + \cdots + x_n}{n} \ge \frac{n}{\frac{1}{x_1} + \frac{1}{x_2} + \cdots + \frac{1}{x_n}}}$$

</details>
