In [Homework 11, Problem 4](https://eecs245.org/wn26/resources/homeworks/hw11/#problem-4-principal-components-analysis-15-pts) (and in [Chapter 10.4](https://notes.eecs245.org/singular-value-decomposition/principal-components-analysis/#example-from-mathbb-r-2-to-mathbb-r-2)), we plotted a 2-dimensional representation of a higher-dimensional dataset. Let $$\tilde X$$ be the mean-centered version of the dataset.

Fill in the blanks: to create this plot, we plotted the first 2 __(1)__ of __(2)__.

1. rows / columns
2. $$\tilde X \qquad U \qquad V \qquad V^T \qquad U \Sigma \qquad \Sigma V^T \qquad \tilde X V \qquad U \Sigma V^T$$

(there may be more than one correct answer; identify all of them)

<details markdown="1"><summary>Solution</summary>

1. The correct choice for blank (1) is **columns**.

2. The correct choices for blank (2) are

    $$U\Sigma \qquad \text{and} \qquad \tilde X V$$

    Why? Because the principal component values are

    $$\tilde X \vec v_j = \sigma_j \vec u_j$$

    so the $$j$$-th principal component is the $$j$$-th column of both $$\tilde X V$$ and $$U\Sigma$$. Therefore, the 2-dimensional PCA plot comes from the first two **columns** of either of those matrices.

</details>
