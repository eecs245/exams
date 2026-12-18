A bike moves between North and Central stations according to the same Markov chain each day.

-   <span class="math-inline">\\(p\\)</span> is the probability that the bike is at North tomorrow, given that it's at North today.

-   <span class="math-inline">\\(q\\)</span> is the probability that the bike is at North tomorrow, given that it's at Central today.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> Write the adjacency matrix <span class="math-inline">\\(A\\)</span> in terms of <span class="math-inline">\\(p\\)</span> and <span class="math-inline">\\(q\\)</span>. Use the order North, Central.

<details markdown="1"><summary>Solution</summary>

The columns give tomorrow's probabilities starting from North and Central, respectively. Fill in the first row with <span class="math-inline">\\(p\\)</span> and <span class="math-inline">\\(q\\)</span>, then make each column sum to 1.

<div class="math-display">
$$
\boxed{A=\begin{bmatrix}p&q\\\\1-p&1-q\end{bmatrix}}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> For **this part only**, suppose <span class="math-inline">\\(p=\frac{3}{4}\\)</span> and <span class="math-inline">\\(q=\frac{1}{2}\\)</span>. In the long run, what fraction of the time does the bike spend at North?

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{4}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{3}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{2}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{3}{5}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2}{3}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{3}{4}\\)</span></span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{4}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{3}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{2}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{3}{5}\\)</span></span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2}{3}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{3}{4}\\)</span></span></div>

Let <span class="math-inline">\\(r\\)</span> be the long-run fraction of time spent at North. The steady state vector has to be unchanged by one more step.

<div class="math-display">
$$
\begin{bmatrix}3/4&1/2\\\\1/4&1/2\end{bmatrix}
\begin{bmatrix}r\\\\1-r\end{bmatrix}
=\begin{bmatrix}r\\\\1-r\end{bmatrix}
$$
</div>

 The first row accounts for both ways to be at North tomorrow. The bike either stays at North or arrives from Central.

<div class="math-display">
$$
\frac34r+\frac12(1-r)=r
\quad\Longrightarrow\quad 3r+2-2r=4r
\quad\Longrightarrow\quad\boxed{r=\frac23}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">6 pts</span> A **different** bike travels between the same stations with its own fixed values of <span class="math-inline">\\(p\\)</span> and <span class="math-inline">\\(q\\)</span>.

<div class="math-display">
$$
\begin{array}{c|ccc}
&\text{Monday}&\text{Tuesday}&\text{Wednesday}\\\\\hline
\text{Probability that the bike is at North}&0.80&0.60&0.50
\end{array}
$$
</div>

 Use the table to write two equations relating <span class="math-inline">\\(p\\)</span> and <span class="math-inline">\\(q\\)</span>. Then, find <span class="math-inline">\\(p\\)</span> and <span class="math-inline">\\(q\\)</span>. <em>Hint: Write the state vectors <span class="math-inline">\\(\vec x&#95;1\\)</span>, <span class="math-inline">\\(\vec x&#95;2\\)</span>, and <span class="math-inline">\\(\vec x&#95;3\\)</span> for the three days.</em>

<details markdown="1"><summary>Solution</summary>

The two probabilities each day sum to 1, so the three state vectors are

<div class="math-display">
$$
\vec x_1=\begin{bmatrix}0.8\\\\0.2\end{bmatrix}
\qquad
\vec x_2=\begin{bmatrix}0.6\\\\0.4\end{bmatrix}
\qquad
\vec x_3=\begin{bmatrix}0.5\\\\0.5\end{bmatrix}
$$
</div>

 Use the first row of this bike's adjacency matrix <span class="math-inline">\\(A\\)</span> for both transitions.

<div class="math-display">
$$
\begin{align*}
A\vec x_1=\vec x_2&\quad\Longrightarrow\quad 0.8p+0.2q=0.6\\\\
A\vec x_2=\vec x_3&\quad\Longrightarrow\quad 0.6p+0.4q=0.5
\end{align*}
$$
</div>

Subtract the second equation from the first to get <span class="math-inline">\\(0.2p-0.2q=0.1\\)</span>, or <span class="math-inline">\\(p=q+0.5\\)</span>. Substituting into the first equation gives

<div class="math-display">
$$
0.8(q+0.5)+0.2q=0.6
\ \Longrightarrow\ q+0.4=0.6
\ \Longrightarrow\ \boxed{q=0.2}
\ \Longrightarrow\ \boxed{p=0.2+0.5=0.7}
$$
</div>

</details>

</div>
</div>

</div>
