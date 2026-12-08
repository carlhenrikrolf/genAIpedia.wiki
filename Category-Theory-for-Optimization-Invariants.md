<!-- # Category Theory for Optimization Invariants -->

*A tutorial for someone who knows optimization and statistical learning but little category theory.*

The starting point is the list of "equivalent problems" in Boyd & Vandenberghe, *Convex Optimization* (Cambridge University Press, 2004), §4.1.3 — where the textbook collects transformations that leave a problem "the same." The claim of this tutorial is that most of those transformations are instances of a few categorical patterns, and that naming the pattern sometimes buys insight and sometimes just buys notation. We flag both.

Three conventions run throughout:

1. **Two dialects, always paired.** Optimization says *minimize / maximize*; order theory says *meet / join*, *infimum / supremum*, *limit / colimit*. Every key claim is stated both ways. §0 defines everything from scratch.
2. **"Same vs. different" is the spine.** The headline fact — *scaling and translation leave a linear problem unchanged* — is interesting only against cases where a similar-looking move **does** change the problem. Each section pairs an invariance with a near-miss that breaks it. The habit to build: ask *which structure a transformation preserves, and which it silently destroys.*
3. **"Overhead checks"** say honestly whether category theory earns its keep at that point or merely renames something. **Info boxes** hold genuinely separate threads (RL, backprop) the way a textbook margin would.

---

## 0. Preliminaries (definitions)

### 0.1 Orders and ordered structures

A **preorder** on a set $M$ is a relation $\le$ that is reflexive ($a\le a$) and transitive ($a\le b\le c\Rightarrow a\le c$). A **partial order** adds antisymmetry ($a\le b,\ b\le a\Rightarrow a=b$); a **total order** adds comparability. The reals $(\mathbb{R},\le)$ are totally ordered.

We care about orders that interact with arithmetic. An **ordered abelian group** $(M,+,\le)$ is a group with a **translation-invariant** order:
$$a\le b \ \Longrightarrow\ a+c\le b+c\quad\text{for all }c.$$
$(\mathbb{R},+,\le)$ is one; it is moreover an **ordered field**, so it also has a **positive-scaling** law:
$$a\le b\ \text{ and }\ c>0\ \Longrightarrow\ ca\le cb.$$

A map $\varphi\colon M\to M$ is an **order-automorphism** if it is a bijection with $a\le b\iff\varphi(a)\le\varphi(b)$. Translation invariance says each $t_m(x)=x+m$ is one; positive scaling says each $s_a(x)=ax$ ($a>0$) is one. So "add a constant" and "multiply by a positive constant" are exactly the order-automorphisms of $\mathbb{R}$ built from $+$ and $\cdot$ — **the abstract reason translation and positive scaling cannot move an argmin** (proved in §2).

**Order reversal / the dual.** The **order dual** of $(M,\le)$ is the same set with $\le$ reversed, written $(M,\ge)$. For the ordered group, negation realizes it concretely: $x\mapsto-x$ is an *order-reversing* isomorphism $(M,+,\le)\to(M,+,\ge)$, since $a\le b\iff -a\ge -b$. (In the notation you used: $(M,+,<)$ has dual $(-M,+,>)$.) All of "minimize $f$ = maximize $-f$" lives in this map (§1).

**Meet, join, and why we use them.** For $S\subseteq M$, the **join** $\bigvee S$ is the least upper bound, the **meet** $\bigwedge S$ the greatest lower bound. We work in the **extended reals** $\overline{\mathbb{R}}=[-\infty,+\infty]$, where every subset has both. We prefer meet/join over $\min/\max$ because:

- **Attainment.** $\min_x f$ presumes a minimizer exists; $\inf$ (meet) is defined even when not — e.g. $\inf_{x>0}x=0$ with no attaining $x$. Optimization is full of such non-attained infima.
- **Unification.** Meet/join become **limit/colimit** (§0.2), letting one statement cover minimization, maximization, constraint intersection, and partial minimization at once.

Dictionary: $\min_{x\in X}f(x)=\bigwedge_{x\in X}f(x)=\inf_X f$ and $\max_{x\in X}f(x)=\bigvee_{x\in X}f(x)=\sup_X f$.

### 0.2 Categories — as the common generalization of groups and orders

A **category** generalizes *two* structures you already know, which is why it sits so close to optimization.

**Face 1: monoids and groups (one object, algebra).** A **monoid** $(M,\cdot,e)$ is a set with an associative operation and unit. View it as a category with a *single* object $\bullet$: the arrows $\bullet\to\bullet$ are the elements of $M$, composition is $\cdot$, the identity arrow is $e$. The monoid axioms *are* the category axioms. A **group** is the special case where every arrow is invertible (a one-object *groupoid*).

**Face 2: preorders and orders (many objects, no algebra).** A preorder $(M,\le)$ is a **thin** category: objects = elements; *at most one* arrow $x\to y$, present iff $x\le y$; composition = transitivity; identities = reflexivity. ("Thin" = at most one arrow between any two objects, so the diagram records only which $\le$-relations hold.)

**A category is the shared generalization:** *many* objects (like an order) **and** arrows that compose with algebraic content and may run in parallel (like a monoid). The standard slogans: a category is "a monoid with many objects," and simultaneously "a preorder with multiplicities."

This is where your instinct lands. The home of optimization is the **ordered field $(\mathbb{R},+,\le)$**, which wears *both* faces at once: a group (the $+$ structure, with the scaling/translation laws of §0.1) and a total order (the $\le$ structure, giving min/max). A category is not *literally* a partially ordered group — but it is exactly the common generalization of the group face and the order face that $(\mathbb{R},+,\le)$ carries simultaneously. The two faces then split across this tutorial: the **group/automorphism face** drives the scaling–translation invariants (§2), the **order face** drives min/max duality and limits (§1, §3, §5).

**Formal definitions.** A category $\mathcal{C}$ has: objects; for each pair $(A,B)$ a set of **morphisms** $A\to B$; an **identity** $`\mathrm{id}_A`$ per object; and **composition** $g\circ f\colon A\to C$ for $f\colon A\to B$, $g\colon B\to C$, satisfying associativity $(h\circ g)\circ f=h\circ(g\circ f)$ and units $`\mathrm{id}_B\circ f=f=f\circ\mathrm{id}_A`$. A morphism $f$ is an **isomorphism** if it has a two-sided inverse; then $A\cong B$ ("the same, in this category"). *Which* maps count as morphisms decides what "the same" means — a recurring theme. A **functor** $F\colon\mathcal{C}\to\mathcal{D}$ sends objects and morphisms across, preserving identities and composition. The **opposite** $\mathcal{C}^{\mathrm{op}}$ reverses every arrow.

Under the order-as-category bridge: a **monotone map is a functor** between thin categories; the **opposite category is the order dual** of §0.1; the **meet is the product/limit**, the **join the coproduct/colimit**. Hence **minimization is a limit, maximization a colimit** (Fong & Spivak, *Seven Sketches in Compositionality*, CUP 2019, Ch. 1–2; Awodey, *Category Theory*, OUP 2010, Ch. 5).

### 0.3 Optimization problems

An **optimization problem** (minimization convention) is a pair $P=(X,f)$: feasible set $X$ and objective $f\colon X\to\overline{\mathbb{R}}$, usually with $`X=\{x\in D: g_i(x)\le0,\ h_j(x)=0\}`$. The **optimal value** is $p^\star=\inf_{x\in X}f(x)=\bigwedge_{x\in X}f(x)$ (a meet/limit); the **optimal set** is $\arg\min_X f$ (possibly empty). A maximization problem is the order-dual (§1). Two problems are **equivalent** (Boyd & Vandenberghe's informal sense) if a solution of each yields a solution of the other; §4 makes this "isomorphic in a category $\mathbf{Opt}$."

---

## 1. Maximization vs. minimization: the order dual

**Invariant.** $\max_x f(x)=-\min_x(-f(x))$, i.e. $\bigvee_x f(x)=-\bigl(\bigwedge_x(-f(x))\bigr)$.

**Reading.** This is the negation map of §0.1 on the codomain: $n(x)=-x$ is the order-reversing iso $\overline{\mathbb{R}}\to\overline{\mathbb{R}}^{\mathrm{op}}$. The general theorem "limits in $\mathcal{C}$ are colimits in $\mathcal{C}^{\mathrm{op}}$" (Mac Lane, *Categories for the Working Mathematician*, 2nd ed., Springer 1998, Ch. III) specializes to "a meet becomes a join under $n$." Dividend: every min-theorem gets a free max-mirror via $n\circ(-)^{\mathrm{op}}$ — used non-trivially in §5.

> **Same vs. different.** Multiplying the objective by $a$ is *one operation, two regimes*, decided by sign via §0.1: $a>0$ is order-**preserving** (automorphism — argmin fixed, still a min); $a<0$ is order-**reversing** (min becomes max). Same algebra, opposite categorical effect — this *is* sign-flip duality.

> **Overhead check.** For this lone identity, pure overhead. The payoff is the *free dual* at scale, not this line.

---

## 2. Transforming the objective: monotone maps as functors

**Invariant (your scaling/translation).** For $a>0$ and any $m$,
$$\arg\min_x f(x)=\arg\min_x(af(x))=\arg\min_x(f(x)+m).$$
Boyd & Vandenberghe generalize (§4.1.3): for any **monotone increasing** $\psi_0$, minimizing $f_0$ and $\psi_0\circ f_0$ share an optimal set.

**Reading.** $\psi_0$ is a functor $\overline{\mathbb{R}}\to\overline{\mathbb{R}}$; replacing $f$ by $\psi_0\circ f$ is **post-composition**. Invariance is one line from §0.1: an order-automorphism $\varphi$ has $f(x)\le f(x')\iff\varphi(f(x))\le\varphi(f(x'))$, so the $\le$-least points are identical. $t_m$ and $s_a$ are automorphisms — hence the headline invariants.

Invariance is **graded** by how much structure the functor keeps:

- **Order only** (any increasing $\psi_0$): preserves the **argmin** — *ordinal* info.
- **+ differences** (positive-affine $av+b$): preserves which gaps are larger — *interval/cardinal* info. This is the von Neumann–Morgenstern invariance class of utility (*Theory of Games and Economic Behavior*, Princeton 1944).
- **+ the zero** (linear $av$, $a>0$): preserves ratios — *ratio-scale* info.

"What is invariant" is **set by the morphism class you allow** — the core categorical idea, concrete.

**Worked example: expectation as a linear optimization problem.** A central B&V-style problem is minimizing an **expected** objective — stochastic optimization / empirical risk minimization:
```math
\min_x\ \mathbb{E}_{\omega}\bigl[c(x,\omega)\bigr]=\min_x\ \textstyle\sum_\omega p(\omega)\,c(x,\omega).
```
Expectation is a **linear functional** in the cost vector, so this is the linear-objective case, and its invariance is *exactly* the affine invariant above: $`\mathbb{E}[a\,c+b]=a\,\mathbb{E}[c]+b`$, so for $a>0$ the minimizer is unchanged. Empirical risk $\tfrac1n\sum_i \ell(x;z_i)$ is the special case with empirical distribution $p(\omega)=1/n$; the population objective is the same meet over the true distribution. This is why "expectation $\leftrightarrow$ linearity $\leftrightarrow$ learning" is not three facts but one — it is the linear instance of §2's invariance.

> **Same vs. different — the linear/nonlinear contrast (probabilistic form).**
> **Same.** $\mathbb{E}$ commutes with affine maps: $\mathbb{E}[ac+b]=a\mathbb{E}c+b$. Scaling/translating an expected objective leaves the argmin fixed.
> **Different (geometry survives algebra changes, but curvature doesn't commute).** $\mathbb{E}$ does **not** commute with nonlinear $g$: $\mathbb{E}[g(c)]\ne g(\mathbb{E}c)$ (Jensen). Equivalently $\mathbb{E}$ preserves $+$ and positive scaling but **bends meet/join**: $\mathbb{E}[\min(f,g)]\le\min(\mathbb{E}f,\mathbb{E}g)$. This one failure is exactly why **risk-neutral** ($\min\mathbb{E}[c]$) and **risk-sensitive** ($\min\mathbb{E}[g(c)]$, $g$ convex) objectives genuinely differ — a §2 "wrong transform moves the argmin," now driven by curvature interacting with averaging.
> **Different (non-stochastic version).** $`\min_x\|Ax-b\|_2`$ vs. $`\min_x\|Ax-b\|_2^2`$: $\psi_0(u)=u^2$ is increasing (argmin same) but **not affine**, so value, gradient, and conditioning change — $`\|\cdot\|_2`$ is nonsmooth at $0$, its square smooth. "Preserves the solution" and "preserves the landscape" part ways precisely at the linear/nonlinear boundary.
> **Different (argmin breaks).** Drop monotonicity — $\psi_0(u)=(u-1)^2$ on a nonnegative objective — and even the ordinal invariant fails. Monotonicity is the load-bearing hypothesis.


> ┌─ **Info box: Backprop as a functor** ───────────────────────────────
> The "transform = post-compose with a functor" idea (this section) has an *iterative* cousin. Fong, Spivak & Tuyéras, *Backprop as Functor* (LICS 2019; arXiv:1711.10455), show gradient descent (fixed step, mild loss condition) is a **monoidal functor** from parametrized functions to update rules: composing learners = composing in the target, so backprop's chain rule **is** functoriality. The modern refinement uses **lenses** and reverse-derivative categories (Cruttwell, Gavranović, Ghani, Wilson, Zanasi, *Categorical Foundations of Gradient-Based Learning*, ESOP 2022, LNCS 13240; arXiv:2103.01931), recovering Adam/AdaGrad/Nesterov and MSE/softmax-cross-entropy as instances. **Two-sided:** real unification (chain rule = functoriality), but as of the mid-2020s these mostly *re-derive* known methods rather than win benchmarks — explanatory, not yet generative.
> └────────────────────────────────────────────────────────────────────

> **Valence aside (skippable; the project tie-in).** Brian Tomasik, *Do Artificial Reinforcement-Learning Agents Matter Morally?* (2014, arXiv:1410.8233), frames valence as the brain's "currency of value," with reward magnitude approximating an event's value — a scaling/expected-value claim. Two cautions fall straight out of this section: (i) if valence is an **interval scale** (like vNM utility) it is meaningful only up to positive-affine $av+b$ — "more positive than" is meaningful, "twice as positive" is not; ratio claims ("twice the suffering") assert a **ratio scale** (fix the zero), a substantive extra commitment. (ii) Because $\mathbb{E}$ does not commute with nonlinear transforms, *expected valence* and *valence of the expected outcome* differ — worth keeping explicit. Both sides: the scaling story gives valence a clean place in an expected-value calculus, but silently picks a measurement scale the math cannot settle alone.

> **Overhead check.** Writing "$`\arg\min f=\arg\min(2f+3)`$" categorically is longer than the fact. The gain is the ordinal/cardinal/ratio ladder — seeing scale-dependence as a choice of morphism class (what the valence question needs). *Why* expectation is linear has a deeper home — convex spaces are the algebras of the distribution monad (Fritz, *Convex Spaces I*, arXiv:0903.5522, 2009; after Świrszcz 1974) — but that is the "why," overhead for *doing* an ERM calculation.

> **Exercise 2.1 (complementary).** Exhibit an increasing $\psi_0$ turning a quasiconvex objective convex without moving the argmin, and one destroying convexity while keeping it. Conclude convexity lives *above* the ordinal layer.

> **Exercise 2.2 (complementary).** Show a concave $\psi$ with $\mathbb{E}[\psi(X)]\ne\psi(\mathbb{E}X)$, and locate the failure in the meet/join-non-commutation above.

---

## 3. The epigraph: min as a genuine limit

Boyd & Vandenberghe's **epigraph form** (§4.2.4): $\min_x f_0(x)\iff\min_{x,t}t$ s.t. $f_0(x)\le t$.

**Reading.** With $`\mathrm{epi}\,f_0=\{(x,t):f_0(x)\le t\}`$,
```math
f_0(x)=\bigwedge\{t:(x,t)\in\mathrm{epi}\,f_0\},\qquad \min_x f_0(x)=\bigwedge_{(x,t)\in\mathrm{epi}\,f_0}t,
```
so the value is literally a **meet (limit)** over the epigraph. Lower-semicontinuous functions are exactly those with **closed** epigraph — the hook for §5.

**Concrete morphism.** Chebyshev approximation $`\min_x\|Ax-b\|_\infty`$ becomes the LP $\min_{x,t}t$ s.t. $-t\mathbf1\le Ax-b\le t\mathbf1$, via $`x\mapsto(x,\|Ax-b\|_\infty)`$ — value-preserving, optimizers matched: the prototype iso of §4.

> **Same vs. different.** Epigraph form is an *equivalence* (value-preserving bijection on solutions): same problem, nicer shape. Contrast a *relaxation* — drop the lower bound to get $\min_{x,t}t$ s.t. $Ax-b\le t\mathbf1$ — which enlarges the feasible set and can lower the optimum: a *different* problem that merely bounds the original (the §5 gap in embryo). Same-looking constraint surgery; one move is an iso, the other a one-sided bound.

> **Overhead check.** Tight, low-overhead: "epigraph form," "min as limit," "lsc = closed epigraph" line up, and the LP reformulation is a real morphism.

---

## 4. A category of optimization problems

Now objects are *whole problems*, housing the rest of B&V's transformations.

**Definition.** $\mathbf{Opt}$: objects $P=(X,f)$ as in §0.3; a **morphism** $\varphi\colon(X,f)\to(X',f')$ is $\varphi\colon X\to X'$ with $f'(\varphi(x))=f(x)$ for all $x$. Then $P\cong P'$ iff a value-preserving **bijection** of feasible sets exists — *exactly* B&V "equivalent." The optimal-value assignment $(X,f)\mapsto\inf_X f$ is a functor to $\overline{\mathbb{R}}$, agreeing on isomorphic objects: that agreement *is* invariance.

- **Change of variables** (bijection $\phi\colon Z\to X$): iso $(Z,f\circ\phi)\xrightarrow{\sim}(X,f)$.
- **Slack / eliminating equalities**: value-preserving bijections. LP inequality form $\min_x c^\top x$ s.t. $Ax\le b$ and standard form $\min_{x,s}c^\top x$ s.t. $Ax+s=b,\ s\ge0$ are isomorphic via $(x)\leftrightarrow(x,b-Ax)$.
- **Partial minimization**: $\min_{x,y}f(x,y)=\min_x(\min_y f(x,y))$ — order-theoretically **associativity of meets**; categorically *limits commute with limits* (inner $\min_y$ = limit over each fiber of $(x,y)\mapsto x$).

> **Same vs. different — global vs. term-wise scale.**
> **Same.** $`\min_x\|Ax-b\|_2^2\equiv\min_x\tfrac12\|Ax-b\|_2^2`$: global $a>0$ is a §2 automorphism, argmin fixed.
> **Different.** $`\min_x\|Ax-b\|_2^2+\lambda\|x\|_2^2`$ for different $\lambda$ are *non-isomorphic*, different argmins. Scaling **one summand** is not an order-automorphism of the objective — it re-weights a tradeoff. "Scaling is free" holds for the *whole* objective, fails *term-wise*; ridge regression's entire content is that this difference is real.
> **Different — same operation, different role.** Translating the *objective* by $m$ is free (§2); translating a *constraint threshold* is not: $`\{g\le0\}\ne\{g\le1\}`$. Positive-scaling a constraint is free only because it fixes the threshold $0$: $`\{g\le0\}=\{2g\le0\}`$ but $`\{g\le1\}\ne\{2g\le1\}`$. Same map "$`+m`$"/"$`\times a`$"; whether it is an iso depends entirely on *where* it acts.

> **Overhead check.** Making $\mathbf{Opt}$ fully rigorous is fiddly — you must fix whether morphisms preserve value strictly or up to a §2 transform, and whether they respect constraints or only feasibility; different choices give different iso-classes. That difficulty is *useful*: it shows "equivalent problem" is underspecified until you name the morphisms — B&V's own caveat, made structural.

> **Exercise 4.1 (complementary).** Show "introduce equality constraints" and "add slack" are isos, but adding a constraint cutting off no feasible points is the *identity*, not a nontrivial iso. What separates a reformulation from an identity?

---

## 5. Lagrange / Fenchel duality as a Galois connection — the payoff

The object is the **convex conjugate** (Legendre–Fenchel transform), generalizing Lagrange duality (Rockafellar, *Convex Analysis*, Princeton 1970; B&V §3.3, Ch. 5):
```math
f^*(y)=\sup_x\bigl(\langle y,x\rangle-f(x)\bigr).
```

Two definitions used here. A **Galois connection** between posets is a pair of order-reversing maps with $`f\le g^*\iff g\le f^*`$ — an **adjunction between thin categories**. A **closure operator** $c$ is monotone, idempotent ($c\circ c=c$), and here satisfies $`f^{**}\le f`$; every such adjunction induces one (its **monad**).

**Facts.** (1) Conjugation is a Galois connection (Fong & Spivak 2019, Ch. 1; the enriched-profunctor account recovering the full transform is Willerton, *The Legendre–Fenchel transform from a category theoretic perspective*, arXiv:1501.03791, 2015 — *journal of record unconfirmed*). (2) Its closure is the **biconjugate** $`f\mapsto f^{**}`$, whose value is the **closed convex envelope**; fixed points ($`f=f^{**}`$) are exactly the closed convex functions.

**Punchline — the duality gap is the failure of closure.**

- **Weak duality** always holds: $`f^{**}\le f`$ (the adjunction inequality), i.e. dual optimum $\le$ primal optimum — no convexity needed.
- **Strong duality** (zero gap) iff $f$ is a **fixed point** of the closure, i.e. closed convex (modulo qualifications such as Slater).
- The **gap at $x$ is $`f(x)-f^{**}(x)`$**: the distance from $f$ to its convex closure.

**Hand-computable example.** $`f(x)=\min\{(x+1)^2,(x-1)^2\}`$ has $f(\pm1)=0,\ f(0)=1$; its closed convex envelope is $`f^{**}=0`$ on $[-1,1]$, $=f$ outside. Gap at $0$: $1-0=1$ — the closure fills in the nonconvex notch.

> **Same vs. different — convex vs. nonconvex, unified.**
> **Same (no gap).** Any closed convex $f$ is a fixed point ($`f=f^{**}`$): strong duality, primal = dual.
> **Different (gap).** The double well above, *and* an integer program $f(x)=c^\top x$ on $`\{0,1\}^n`$ (else $+\infty$): its biconjugate replaces the vertices by their hull $[0,1]^n$ — the LP relaxation — so the **integrality gap is the same $f$-vs-$`f^{**}`$ phenomenon** as the notch. A nonconvex bump and an LP relaxation, unrelated-looking in a first course, are *one closure operator*. That unification is the strongest evidence the framing tracks something real.

> ┌─ **Info box: RL updates, Bellman, and order-theoretic fixed points** ─
> The Bellman optimality operator $`(Tv)(s)=\max_a(r(s,a)+\gamma\,\mathbb{E}_{s'}v(s'))`$ is **monotone** on the lattice of value functions; value iteration converges to $v^\star=Tv^\star$. **Order-theoretic fixed point:** existence follows from monotonicity via **Knaster–Tarski** (Tarski, *Pacific J. Math.* 5 (1955), 285–309) — the same "fixed point of a monotone map on a poset" family as the closure operator in this section. **Tropical linearity:** the $\max$ and $+$ are the operations of the **tropical semiring** $`(\mathbb{R}\cup\{-\infty\},\max,+)`$; over it, dynamic-programming recursions read as matrix–vector products. (Standard/folklore; no single canonical source cited.) **Two-sided:** the order view explains convergence *structurally* (no metric), tropical algebra explains why DP feels linear; but rates and stochastic-approximation guarantees still come from contraction/metric machinery. Use both, for different questions.
> └────────────────────────────────────────────────────────────────────

> **Overhead check.** Lowest overhead, highest payoff: adjunction $\to$ closure $\to$ fixed point genuinely *explains* weak duality (free), strong duality (a fixed-point condition), the gap, and integrality gaps together.

> **Exercise 5.1 (complementary).** Prove $`f^{**}\le f`$ from the definition of $`f^*`$ (weak duality, no convexity), then $`f=f^{**}\iff f`$ closed convex. You will have shown "weak always, strong iff fixed point" concretely.

---

## 6. Where the overhead lives (assessment)

**Clear payoff.** Duality (§1, §5) — especially conjugation-as-Galois-connection with the gap as failure of closure, unifying weak/strong duality and integrality gaps. The ordinal/cardinal/ratio ladder, including expectation as its linear instance (§2). Epigraph and partial minimization as limits (§3, §4).

**Mostly overhead.** Single invariants like $\arg\min f=\arg\min(2f+3)$ (§2). Making $\mathbf{Opt}$ fully rigorous (§4) — though the difficulty usefully exposes that "equivalent" was underspecified. The RL/backprop info boxes, currently more explanatory than generative.

A fair summary of the debate: applied category theory is often accused of *reorganizing* known results without new theorems. Sometimes that reorganization genuinely illuminates (§5); sometimes the accusation is fair (§2's one-liners). Honest position: reach for this framework to see *why several tricks are one trick*, not to apply a single trick.

**Reading order, given your background.** Fong & Spivak (2019) Ch. 1–2 (posets → adjunctions → Galois connections) for §1–§5; then Willerton (arXiv:1501.03791) once Galois connections are comfortable; Fritz (arXiv:0903.5522) for the expectation/monad "why" in §2; the ML papers only for the learning angle.

---

## References

*Books (primary here):*
- S. Boyd, L. Vandenberghe. *Convex Optimization.* Cambridge University Press, 2004. (§§3.3, 4.1.3, 4.2.4, 4.5, Ch. 5.)
- R. T. Rockafellar. *Convex Analysis.* Princeton University Press, 1970.
- B. Fong, D. I. Spivak. *An Invitation to Applied Category Theory: Seven Sketches in Compositionality.* Cambridge University Press, 2019.
- S. Mac Lane. *Categories for the Working Mathematician.* 2nd ed., Springer, 1998.
- S. Awodey. *Category Theory.* Oxford University Press, 2010.
- J. von Neumann, O. Morgenstern. *Theory of Games and Economic Behavior.* Princeton University Press, 1944.

*Articles / preprints:*
- A. Willerton. The Legendre–Fenchel transform from a category theoretic perspective. arXiv:1501.03791, 2015. *(Venue unconfirmed.)*
- T. Fritz. Convex Spaces I: Definition and Examples. arXiv:0903.5522, 2009. (After T. Świrszcz, *Bull. Acad. Polon. Sci.*, 1974.)
- B. Fong, D. I. Spivak, R. Tuyéras. Backprop as Functor. LICS 2019. arXiv:1711.10455.
- G. S. H. Cruttwell, B. Gavranović, N. Ghani, P. Wilson, F. Zanasi. Categorical Foundations of Gradient-Based Learning. ESOP 2022, LNCS 13240, Springer. arXiv:2103.01931.
- A. Tarski. A lattice-theoretical fixpoint theorem and its applications. *Pacific Journal of Mathematics* 5 (1955), 285–309.
- B. Tomasik. Do Artificial Reinforcement-Learning Agents Matter Morally? 2014. arXiv:1410.8233.

*Honesty notes.* The Willerton venue is flagged uncertain; the Bellman-as-max-plus correspondence (§5 info box) is stated as folklore without a single attributed source. "Real payoff" / "mostly overhead" are assessments, not theorems — §6 gives both sides.
