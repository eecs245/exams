Suppose we fit a multiple linear regression model **with** an intercept term that predicts the `height` of a wolverine given its `weight` and `color`. The model is fit by minimizing mean squared error.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">2 pts</span> If we one hot encode the color feature **without** dropping any categories, the design matrix <span class="math-inline">\\(X\\)</span> has 6 columns.

How many unique `color`s are there? Give your answer as an integer with no variables.

There are <span class="math-inline">\\(\&#95;\&#95;\&#95;\&#95;\&#95;\&#95;\\)</span> unique `color`s.

<details markdown="1"><summary>Solution</summary>

The 6 columns are:

-   1 intercept column

-   1 `weight` column

-   1 column for each color after one hot encoding without dropping any categories

So the number of unique colors is

<div class="math-display">
$$
6 - 2 = \boxed{4}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Assume that there is at least one wolverine of each color, and that at least two wolverines of the **same color** have different weights.

What impact would dropping one of the color categories' columns from the design matrix <span class="math-inline">\\(X\\)</span> have? **Select all that apply.**

<span class="mc-square" aria-hidden="true"></span> It would decrease the rank of <span class="math-inline">\\(X\\)</span>.

<span class="mc-square" aria-hidden="true"></span> It would guarantee that <span class="math-inline">\\(X\\)</span> is invertible.

<span class="mc-square" aria-hidden="true"></span> It would guarantee that <span class="math-inline">\\(X^TX\\)</span> is invertible.

<span class="mc-square" aria-hidden="true"></span> It would guarantee the existence of a unique optimal parameter vector <span class="math-inline">\\(\vec w^{\ast}\\)</span>.

<span class="mc-square" aria-hidden="true"></span> It would change <span class="math-inline">\\(\text{nullsp}(X)\\)</span>.

<span class="mc-square" aria-hidden="true"></span> It would change <span class="math-inline">\\(\text{colsp}(X)\\)</span>.

<details markdown="1"><summary>Solution</summary>

<span class="mc-square" aria-hidden="true"></span> It would decrease the rank of <span class="math-inline">\\(X\\)</span>.

<span class="mc-square" aria-hidden="true"></span> It would guarantee that <span class="math-inline">\\(X\\)</span> is invertible.

<span class="mc-square mc-correct" aria-hidden="true"></span> It would guarantee that <span class="math-inline">\\(X^TX\\)</span> is invertible.

<span class="mc-square mc-correct" aria-hidden="true"></span> It would guarantee the existence of a unique optimal parameter vector <span class="math-inline">\\(\vec w^{\ast}\\)</span>.

<span class="mc-square mc-correct" aria-hidden="true"></span> It would change <span class="math-inline">\\(\text{nullsp}(X)\\)</span>.

<span class="mc-square" aria-hidden="true"></span> It would change <span class="math-inline">\\(\text{colsp}(X)\\)</span>.

The 4 color columns add up to the intercept column. So, if we drop, say, the fourth color column, we can get it back by subtracting the first 3 color columns from the intercept column. This means that <span class="math-inline">\\(\text{colsp}(X)\\)</span> doesn't change.

Why are the remaining columns linearly independent? Suppose a linear combination of the intercept and the first 3 color columns is <span class="math-inline">\\(\vec 0\\)</span>. Looking at a wolverine of the fourth color tells us that the coefficient on the intercept is 0. Looking at a wolverine of each of the other 3 colors tells us that the other 3 coefficients are all 0, too. We'll see below why the `weight` column isn't in the span of these 4 columns.

With that in mind, let's look at the options:

-   It would decrease the rank of <span class="math-inline">\\(X\\)</span>. **False**: <span class="math-inline">\\(\text{colsp}(X)\\)</span> doesn't change, so <span class="math-inline">\\(\text{rank}(X)\\)</span> doesn't change.

-   It would guarantee that <span class="math-inline">\\(X\\)</span> is invertible. **False**: <span class="math-inline">\\(X\\)</span> is not necessarily square!

-   It would guarantee that <span class="math-inline">\\(X^TX\\)</span> is invertible. **True**: If <span class="math-inline">\\(X\\)</span>'s columns are linearly independent, then <span class="math-inline">\\(X^TX\\)</span> is invertible, since <span class="math-inline">\\(\text{rank}(X) = \text{rank}(X^TX) = \text{\# columns in } X^TX\\)</span>.

-   It would guarantee the existence of a unique optimal parameter vector <span class="math-inline">\\(\vec w^{\ast}\\)</span>. **True**: If <span class="math-inline">\\(X\\)</span>'s columns are linearly independent, there is a unique <span class="math-inline">\\(\vec w^{\ast}\\)</span>.

-   It would change <span class="math-inline">\\(\text{nullsp}(X)\\)</span>: **True**. With the redundant column, <span class="math-inline">\\(X\\)</span> has a non-trivial null space, but without it, <span class="math-inline">\\(X\\)</span>'s null space is <span class="math-inline">\\(\lbrace  \vec 0 \rbrace \\)</span>.

-   It would change <span class="math-inline">\\(\text{colsp}(X)\\)</span>: **False**, as discussed above.

**Why is the assumption that at least two wolverines of the same color have different weights necessary?**

When we originally gave this exam, we just said that not all wolverines had the same weight. A student on Ed pointed out that this wasn't quite enough, and gave the following counterexample.

Suppose all of the wolverines of the first color weigh 10, all of the wolverines of the second color weigh 20, all of the wolverines of the third color weigh 30, and all of the wolverines of the fourth color weigh 40. Certainly, the wolverines don't all weigh the same!

Now, suppose we drop the fourth color column. Can we still write the `weight` column as a linear combination of the remaining columns?

Yes! Start everyone off at 40. Subtract 30 for wolverines of the first color, 20 for wolverines of the second color, and 10 for wolverines of the third color. In other words, if <span class="math-inline">\\(\vec c&#95;1\\)</span>, <span class="math-inline">\\(\vec c&#95;2\\)</span>, and <span class="math-inline">\\(\vec c&#95;3\\)</span> are the first 3 color columns, then

<div class="math-display">
$$
\texttt{weight} = 40\vec 1 - 30\vec c_1 - 20\vec c_2 - 10\vec c_3.
$$
</div>

 So, even after dropping a color column, the columns of <span class="math-inline">\\(X\\)</span> are still linearly dependent, <span class="math-inline">\\(X^TX\\)</span> isn't invertible, and there's no unique <span class="math-inline">\\(\vec w^{\ast}\\)</span>. With the original wording, we could only check the fifth box!

So, how does the new assumption help? Take two wolverines of the same color with different weights. They have the same entries in the intercept and color columns, so **any** linear combination of those columns gives them the same value. But the `weight` column gives them different values!
</details>

</div>
</div>

</div>
