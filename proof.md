# Biased domains in a film of finite thickness

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. Stripe selection away from balance

In a film polarized perpendicular to its faces, alternating the polarization can reduce the electrostatic field energy. Domain walls oppose that subdivision. Real films can have a net polarization, and the positive and negative domains then occupy different fractions. Is there a finite interval of fractions around one half in which parallel stripes are guaranteed to win, regardless of the ratio of wall cost to electrostatic strength?

We ask this for an idealized two-dimensional sharp-wall energy with the full interaction between the two faces. For review we give the following partial results:

- At balance, a positive superposition of the sharp comparisons in Reggiani [3] gives global stripe optimality for this film kernel.
- At every fixed composition, the optimized stripe beats every other one-dimensional arrangement. Its quadratic response to smooth displacements of the walls is strictly positive except for translation on each fixed rectangular array.
- Nonetheless at minority fraction $17/50$ a periodic array of disks has strictly lower energy than **any** parallel arrangement at an explicit wall cost. We give a tail-controlled certificate.

The central difficulty is global comparison at small nonzero bias. The absence of a negative wall mode will not suffice. The comparison is at prescribed mean, not prescribed external field.

\newpage

## 2. Model and normalization

Scale in-plane lengths by film thickness. Use a square torus $T_L=(\mathbb R/L\mathbb Z)^2$ and $u\in BV(T_L;\{-1,1\})$. The two values represent opposite polarizations of fixed magnitude, constant through the thickness, with isotropic vertical wall cost. Put
$$
 \widehat u_k=L^{-2}\int_{T_L}u(x)e^{-ik\cdot x}dx,\quad
 k\in(2\pi/L)\mathbb Z^2,\qquad m=\widehat u_0 .
$$
Consider for any $J>0$ the energy density
$$
 \mathcal E_J(u)=J L^{-2}|Du|(T_L)
                  +\sum_k F(|k|)|\widehat u_k|^2,
 \qquad F(r)=\frac{1-e^{-r}}r,\quad F(0)=1.                         \tag{1}
$$
Here $|Du|$ is Euclidean total variation, twice the interface length. Keep the zero mode. A constant has energy one.

In a homogeneous linear dielectric extending through and outside the film, the two charge sheets are proportional to $u,-u$. For $r>0$ the Green function of $-\partial_z^2+r^2$ is $e^{-r|z|}/(2r)$. Adding the self and opposite-sheet terms at separation one gives the multiplier in (1) after a choice of energy unit. For $r=0$ the uniform capacitor gives its continuous limit. There is no additional free-charge screening here. The screening parameters below are integration variables.

See [1] for the idealization of alternating $180^\circ$ ferroelectric domains and [2] for the equivalent plate stray-field calculation. We do not include closure domains, continuous variations of polarization magnitude, dielectric contrast or elastic relaxation.

\newpage

## 3. Proposed open question

For $-1<m<1$ set $f=(1+m)/2$. An alternating stripe with full period $P$ has one positive layer of width $fP$ and one negative layer of width $(1-f)P$. Its density is
$$
 \begin{aligned}
 S_J(m,P)&=\frac{4J}{P}+m^2\\
 &\quad+\frac{4P}{\pi^3}\sum_{n=1}^\infty
    \frac{\sin^2(\pi n f)}{n^3}\left(1-e^{-2\pi n/P}\right),\\
 S_J(m)&=\inf_{P>0} S_J(m,P).
 \end{aligned}                                                       \tag{2}
$$
Indeed the magnitude of each nonzero coefficient is $2|\sin(\pi n f)|/(\pi |n|)$, with both signs of frequency present. The energy agrees with [2, Eq. (1)] after dropping the applied field, doubling their dimensionless density and measuring the period in thickness units.

**Does there exist an absolute $m_*>0$ such that**
$$
          \mathcal E_J(u)\ge S_J(m)
       \quad\text{whenever } |m|\le m_*                              \tag{3}
$$
**for every $J,L>0$ and every admissible $u$ of mean $m$?** Take $m_*<1$. A positive answer must work uniformly, even when the optimal period is very small or very large compared with film thickness. A negative answer requires violations for arbitrarily small bias.

No compatibility condition is imposed on the test square. The right side optimizes over periods on the infinite plane. Equality is attainable for a stripe on a compatible square; in particular one can choose $L=P$. By color reversal all statements are symmetric in $m$.

\newpage

## 4. Positive resolvent decomposition

Let $R_\lambda=(-\Delta+\lambda^2)^{-1}$ on the torus and $N_\lambda(u)$ be the spatial average of $u R_\lambda u$. Then
$$
 F(r)=\int_0^\infty\frac{d\mu(\lambda)}{r^2+\lambda^2},
 \qquad d\mu(\lambda)=\frac2\pi(1-\cos\lambda)\,d\lambda .           \tag{4}
$$
For $r>0$ this follows by taking the one-dimensional Fourier transform of the exponentially decaying Green function in §2, or by cosine inversion at zero and one. At zero use monotone convergence. In particular $\int\lambda^{-2}\,d\mu=1$.

The nonlocal term in (1) is therefore $\int N_\lambda(u)d\mu$ by Parseval and Tonelli. We need a different portion of the wall cost at each $\lambda$ so that the preferred period is **the same throughout the integral**. A mixture of comparisons at unrelated periods would not be sharp.

For the two widths $a=fP,\ b=(1-f)P$ define
$$
  T_\lambda(P)=\frac{A B}{A+B},\quad
  A=\tanh(\lambda a/2),\quad B=\tanh(\lambda b/2).
$$
Equivalently with $z=\lambda P/2$,
$$
          T_\lambda(P)=\frac{\cosh z-\cosh(mz)}{2\sinh z}.
$$
We will show that the stripe has
$$
        N_\lambda=\lambda^{-2}-\frac{8 T_\lambda(P)}{\lambda^3 P}.   \tag{5}
$$
All derivatives in $P$ hold the fraction fixed. Arguments below for a rectangular array use the evident rectangular generalization of the Fourier convention, normalized by its area.

\newpage

## 5. All parallel arrangements at fixed mean

Take any one-dimensional periodic binary profile, with repeat length $R$ and $n$ intervals of each sign. Finite variation gives finitely many jumps. A nonconstant parallel profile on the square torus has such a period: projections of the two period vectors on the normal must generate a discrete group, since otherwise translation continuity forces a constant. The density and the resolvent reduce to the corresponding one-dimensional averages, as is also seen from the Fourier support.

The one-dimensional variational principle is
$$
 N_\lambda(u)=\sup_v R^{-1}\int_0^R
             (2uv-|v'|^2-\lambda^2 v^2)\,dx
$$
over periodic $H^1$ functions, by completion of the square. Require for a lower bound that the trial function take the same value $c$ at all walls. On an interval of width $w$ and sign $\sigma$, centered at zero, the maximizing piece is
$$
        v(x)=\frac{\sigma}{\lambda^2}
              +\left(c-\frac{\sigma}{\lambda^2}\right)
                  \frac{\cosh(\lambda x)}{\cosh(\lambda w/2)} .
$$
Its unnormalized contribution is
$$
        \frac{w}{\lambda^2}
           -\frac{2}{\lambda^3}(\sigma-\lambda^2 c)^2
                                      \tanh(\lambda w/2),
$$
by integrating the equation for $v-\sigma/\lambda^2$.

With $P=R/n$, concavity of tanh bounds the sums of positive and negative interval factors from above by $nA,nB$. Take $\lambda^2 c=(A-B)/(A+B)$, strictly between $-1$ and one. This maximizes the resulting lower bound and yields the right side of (5). Equality forces all widths of each sign equal by strict concavity. In that case the two adjacent derivatives match since $(1-\lambda^2 c)A=(1+\lambda^2 c)B$; hence the trial function is the true resolvent. This proves (5).

\newpage

## 6. Matching the period

The wall term for the profile in §5 is $4J/P$. Integrating the interval bound proves
$$
             \mathcal E_J(u)\ge S_J(m,P)\ge S_J(m)
$$
for all parallel arrangements. This is in line with the one-dimensional periodicity results of Giuliani, Lebowitz and Lieb [5]. We used a direct periodic argument for the specific kernel.

To optimize the period define the allocation
$$
      J_\lambda(P)=\frac{2}{\lambda^3}
                       (T_\lambda(P)-P T_\lambda'(P)).
$$
Equation (5) gives $\partial_P N_\lambda=4J_\lambda(P)/P^2$. The function $T_\lambda$ is strictly concave in $P$: each argument $A,B$ is increasing and strictly concave, and $(A,B)\mapsto AB/(A+B)$ is increasing and concave on the positive quadrant (its second differential is $-2(B\,dA-A\,dB)^2/(A+B)^3$). Thus $J_\lambda$ increases strictly from zero to $\lambda^{-3}$.

On compact positive $P$ ranges, $J_\lambda$ is bounded near $\lambda=0$ by Taylor expansion: $T_\lambda=\lambda P f(1-f)/2+O((\lambda P)^3)$ with the corresponding differentiated expansion. At infinity $0<J_\lambda\le\lambda^{-3}$. Hence
$$
 \partial_P S_J(m,P)=\frac4{P^2}
        \left[\int J_\lambda(P)d\mu(\lambda)-J\right].
$$
The integral is continuous and strictly increasing from zero to infinity. At the lower limit use domination by the allocation at any fixed larger period. At the upper limit use monotone convergence and $\int\lambda^{-3}d\mu=\infty$ at zero. Thus there is a unique optimal period $P=P_J(m)$ determined by
$$
                     J=\int J_\lambda(P)d\mu(\lambda).              \tag{6}
$$
In particular equality among parallel profiles requires that very period, up to repetitions.

\newpage

## 7. Exact comparison at balance

Here we use a recent result as an input, not as a new claim. By Reggiani [3, Eqs. (3.3)–(3.8), Theorem 3.1], for any $\lambda,h>0$ and any binary BV function on a square torus, **without prescribing the mean**,
$$
   j_\lambda(h)\frac{|Du|}{L^2}+N_\lambda(u)
                    \ge\frac{\tanh^2(\lambda h/2)}{\lambda^2},
 \qquad
 j_\lambda(h)=\frac{\sinh(\lambda h)-\lambda h}
                         {\lambda^3(1+\cosh(\lambda h))}.
$$
Equality holds precisely for compatible balanced stripes of width $h$. See also the calibration in [4, Theorem A and §4]. The width here is for one phase, half the full period.

Take $P=P_J(0)$ and $h=P/2$. Then $T_\lambda=\tfrac12\tanh(\lambda h/2)$, and direct differentiation gives $J_\lambda(P)=j_\lambda(h)$. Integrating the input inequality and using (4) and (6),
$$
              \mathcal E_J(u)\ge
       \int_0^\infty \lambda^{-2}\tanh^2(\lambda P/4)\,d\mu
                         =S_J(0) .                                \tag{7}
$$
The last equality follows by evaluating the energy on a compatible stripe. The inequality holds on **every** square, including incommensurate ones. Equality implies equality for almost every resolvent and hence, already from one such resolvent, a balanced stripe of the indicated width.

For a prescribed nonzero mean, (7) does not in general reach the higher benchmark $S_J(m)$. The small-bias result in [4, Theorem B] concerns the inverse Laplacian, not the family of positive screening parameters needed in (4).

\newpage

## 8. A uniform approximate bound at small bias

There is some uniform control even when $J$ is very large. Put $P=P_J(0)$, $z=\lambda P/2$ as before. By (5) the increase of the stripe resolvent energy at this **fixed period** from mean zero to $m$ is
$$
       \Delta_\lambda=\frac{2(\cosh(mz)-1)}
                                 {\lambda^2 z\sinh z}.
$$
For $|m|\le1/2$, Taylor's formula gives
$$
   0\le\Delta_\lambda
       \le\frac{m^2}{\lambda^2}\frac{z}{2\sinh(z/2)}
       \le\frac{m^2}{\lambda^2}.
$$
Since $d\mu/d\lambda\le\lambda^2/\pi$, integration gives
$$
 0\le S_J(m)-S_J(0)\le m^2\min(1,\pi/P).
$$
Indeed $\int_0^\infty z/(2\sinh(z/2))\,dz=\sum_{n=0}^\infty(n+1/2)^{-2}=\pi^2/2$. The lower bound follows either from (7) or from pointwise ordering of the stripe energies.

Moreover (7) expresses $1-S_J(0)$ as the integral of $\lambda^{-2}\operatorname{sech}^2(\lambda P/4)$ against $\mu$. Restricting to $0<\lambda<\min(1,1/P)$ gives a lower bound $\min(1,1/P)/(4\pi)$ by $1-\cos\lambda\ge\lambda^2/4$ and $\operatorname{sech}^2(1/4)>1/2$. For every competitor in this bias range we therefore have
$$
   S_J(m)-\mathcal E_J(u)
        \le 4\pi^2 m^2\big(1-S_J(0)\big).                         \tag{8}
$$
This controls any possible improvement relative to the energy saved by pattern formation at balance. The question asks for an exact sign.

\newpage

## 9. Wall-displacement test

Fix any $|m|<1$, $P=P_J(m)$ and a rectangle of normal length $R=nP$ for some integer $n\ge1$ and arbitrary transverse length $Y$, both periodic. The $2n$ straight walls have abscissae $x_j$, alternating gaps $a,b$, and jumps $2\sigma_j$ with $\sigma_j=\pm1$ alternating. Displace them to
$$
               x=x_j+\epsilon f_j(y)
$$
for smooth real periodic $f_j$, with $\sum_j\sigma_j\int f_j=0$. This preserves the mean exactly while the graphs remain disjoint. We claim strictly positive second variation for every nontrivial such perturbation except common constant translation. The claim is directional, for a fixed box and perturbation.

Use $s=\lambda^2$ and let $G_s$ be the one-dimensional periodic Green kernel of $-\partial_x^2+s$ on the length $R$ circle. For a transverse angular frequency $r\in(2\pi/Y)\mathbb Z$, write $v=v(r)$ for the vector of Fourier coefficients of the $f_j$ using normalized averages. Set
$$
   M_s=\big(\sigma_i\sigma_j G_s(x_i-x_j)\big)_{i,j},
             \qquad g(s)=T_{\sqrt s}(P)/\sqrt s.
$$
For each $\lambda>0$, consider the allocated energy, with nonlocal term $N_\lambda$ and wall coefficient $J_\lambda(P)$. Its linear variation vanishes and its coefficient of $\epsilon^2$ is
$$
 \frac1R\sum_r
  \left[J_\lambda(P) r^2\|v\|^2+
            4 v^*\big(M_{s+r^2}-g(s)I\big)v\right].               \tag{9}
$$
We prove the formula, its positivity and that it is legitimate to integrate it for (1). Computing the separate self-interaction terms in (1) directly at the walls could encounter divergent terms.

\newpage

## 10. Trace energy on the array

Remove the signs from $M_s$ to obtain the Green matrix $G$. This conjugation is unitary. The matrix is positive definite: its quadratic form is the squared dual norm of a linear combination of evaluations at distinct points for the Hilbert norm induced by $\int (|v'|^2+s|v|^2)$. Prescribing trace values $z_j$ at the walls, the least bulk energy with these values is $z^*G^{-1}z$. Indeed the combination of Green functions with coefficients $G^{-1}z$ has those traces and is orthogonal to all zero-trace variations.

On a gap of length $w$ the minimizing interpolation solves $-v''+sv=0$. Integration by parts using its two endpoint values $z_j,z_{j+1}$ gives the contribution
$$
  \sqrt s\left[(|z_j|^2+|z_{j+1}|^2)\coth(\sqrt s\,w)
       -2\Re(\bar z_j z_{j+1})\operatorname{csch}(\sqrt s\,w)\right].
$$
It is bounded by $\sqrt s\,\coth(\sqrt s\,w/2)(|z_j|^2+|z_{j+1}|^2)$, with equality precisely when $z_{j+1}=-z_j$. Each wall abuts one gap of each width. Hence
$$
  G^{-1}\le\sqrt s\,[\coth(\sqrt s\,a/2)+\coth(\sqrt s\,b/2)] I
             =g(s)^{-1} I.
$$
Equality is attained precisely on the alternating line, also when the array has just two walls with two complementary gaps. Restoring signs gives
$$
          M_s\ge g(s) I,\qquad
    \ker(M_s-g(s)I)=\operatorname{span}\{(1,\ldots,1)\}.            \tag{10}
$$
This avoids any choice of phase convention for collective modes of the two-wall unit cell.

\newpage

## 11. Deriving the quadratic form

Write $U$ for the straight stripe, $u_\epsilon$ for the displaced one and $V=R_\lambda U$. At every wall $V$ has the common value of §5. Since
$$
     V'(x)=2\sum_j \sigma_j G_s(x-x_j),
$$
(10) gives $\sigma_j V'(x_j)=2g(s)$. The derivative is continuous by the scalar equation. Use the exact quadratic expansion in $\delta u=u_\epsilon-U$:
$$
   N_\lambda(u_\epsilon)-N_\lambda(U)
          =2\langle V,\delta u\rangle+N_\lambda(\delta u)
$$
with normalized inner product. The first term integrates $-4\sigma_j V$ from $x_j$ to $x_j+\epsilon f_j$ at each wall. The linear terms cancel by the mean constraint. The quadratic contribution is
$$
        -\frac{4g(s)}{RY}\sum_j\int_0^Y f_j(y)^2\,dy .
$$
For the other term, $\delta u/\epsilon$ tends strongly in $H^{-1}$ for this fixed rectangle to
$$
                  -2\sum_j \sigma_j f_j(y)\delta_{x_j}.
$$
Indeed when pairing with a smooth test function, replacing its wall value by its value a distance at most $C|\epsilon|$ away costs at most $C|\epsilon|^{1/2}$ times the $L^2$ norm of its normal derivative after averaging the short intervals and integrating over $y$, by Cauchy–Schwarz. The trace is bounded on $H^1$. The resolvent quadratic form is continuous in this dual norm for fixed $s>0$. Transverse Fourier expansion therefore gives the term $4R^{-1}\sum_r v^* M_{s+r^2}v$.

Finally the wall length term contributes $J_\lambda(P)R^{-1}\sum_r r^2\|v\|^2$ since total variation counts twice the length. This gives (9).

\newpage

## 12. The role of optimizing the period

Since the extremal mode of (10) is constant in the signed convention, $g(s)$ can be computed already in one period. There it is the difference of the periodic Green function at zero and at $a=fP$. Thus
$$
      g(s)=\frac2P\sum_{k=1}^\infty
         \frac{1-\cos(2\pi k f)}{s+(2\pi k/P)^2}.                  \tag{11}
$$
It is strictly convex in $s$ by termwise differentiation; $0<f<1$ ensures a nonzero numerator. Also
$$
                 -4g'(s)=J_{\sqrt s}(P).
$$
To see the latter, differentiate $T_\lambda(P)/\lambda$ with respect to $\lambda^2$, using $\lambda\partial_\lambda T_\lambda=P\partial_P T_\lambda$.

By (10), each summand in (9) before division by $R$ is at least
$$
       4\big[g(s+r^2)-g(s)-r^2 g'(s)\big]\|v\|^2.
$$
This is strictly positive for $r\ne0$ and $v\ne0$. For $r=0$ the only zero eigenvector direction is the common translation by (10). For a long-wave common displacement the quadratic coefficient starts at order $r^4$ as $r\to0$, not order $r^2$: the wall stiffness cancels the tangent to the resolvent contribution. This is why second variation on each fixed box should not be confused with a size-independent spectral gap.

The argument has used the **allocated** coefficient, determined by optimizing the period at the specified bias. It does not imply that an arbitrary stripe of period chosen in advance has the same sign for a given material cost.

\newpage

## 13. Passing the variation through the mixture

Fix the graphs and rectangle. Use a smooth periodic map
$$
        \Psi_\epsilon(x,y)=(x+\epsilon b(x,y),y)
$$
with $b=f_j(y)$ in disjoint neighborhoods of the walls, constructed with smooth cutoffs in $x$. For small $|\epsilon|$ this is a diffeomorphism sending the straight partition to the displaced one. Pull the resolvent variational problem back to the fixed rectangle.

Use the norm $\|v\|_\lambda^2=\langle|\nabla v|^2+\lambda^2|v|^2\rangle$ with brackets denoting spatial average. In this norm the transformed bilinear form is uniformly bounded and coercive, and has bounded first two derivatives in $\epsilon$, independently of $\lambda>0$. Indeed its two coefficient matrices or scalars are
$$
      D\Psi_\epsilon^{-1}(D\Psi_\epsilon^{-1})^T
           \det D\Psi_\epsilon,\qquad \det D\Psi_\epsilon
$$
for the gradient and mass terms, with inverses here denoting matrix inverses of the Jacobian at the reference point. The source and its first two derivatives are bounded in dual norm by $C/\lambda$, since they pair $v$ with $U$ times the Jacobian determinant or its derivatives.

Writing the optimized nonlocal value as $\ell_\epsilon A_\epsilon^{-1}\ell_\epsilon$ in duality, the inverse and its first two derivatives are bounded as operators from the dual space to the form space by the inverse differentiation rule. The nonlocal value and its derivatives are therefore $O(\lambda^{-2})$. This is integrable against $\mu$. The wall derivatives are bounded by a constant times $J_\lambda(P)$, also integrable.

Thus differentiating under (4) with allocation (6) is justified. The second variation of the film energy has the strict sign of §12 for every indicated direction except translation. This does not require assigning separate finite film self-energies to individual displaced line sources.

\newpage

## 14. A competing pattern at 34 percent

For a global check take
$$
              f=17/50,\quad m=-8/25,\quad J=1/17200 .
$$
Throughout §§14–16 subtract the common zero-mode energy $m^2$. We first bound **all** parallel patterns from below. By §6 it suffices to consider the period $P$ in (2). For integer $n_0>0$, put
$$
    C=(1-e^{-4\pi})\frac4{\pi^3}
                   \sum_{n=1}^{n_0}\frac{\sin^2(\pi n f)}{n^3}.
$$
For $P\le1/2$ the excess over the zero mode is at least $4J/P+CP\ge4\sqrt{JC}$. For $P\ge1/2$ the nonlocal excess by itself is at least $C/2$, since $P(1-e^{-b/P})$ increases for $b>0$ by $e^x>1+x$ for $x>0$. Therefore
$$
         S_J(m)-m^2\ge\min(4\sqrt{JC},C/2).                         \tag{12}
$$
With $n_0=900$ the right side exceeds $0.01028855$.

Now repeat a rectangle of sides $h=1/20$ and $\beta h$ with $\beta=7/4$. It tiles the square of side $7h$. Put positive disks of radius $Rh$ on a negative background at the lattice corners and rectangle centers, with
$$
                     R=\sqrt{f\beta/(2\pi)} .
$$
There are two disks per rectangle. They do not overlap since $2R<1$ and $4R<\sqrt{1+\beta^2}$. Their area fraction is $f$. The Euclidean wall length per area is $4\pi R/(\beta h)$ and the wall energy density is twice this times $J$.

\newpage

## 15. Disk Fourier bound with a rigorous tail

Index the rectangular reciprocal lattice by $(i,j)\in\mathbb Z^2$ and set $\rho=\sqrt{i^2+(j/\beta)^2}$. The wave number is $2\pi\rho/h$. The two centers give opposite phase for $i+j$ odd, hence those modes vanish. For even sum and $\rho>0$ the coefficient is
$$
         c_{i,j}=\frac{4R}{\beta\rho}\,J_1(2\pi R\rho).
$$
Here $J_1$ denotes the Bessel function. This follows by integrating the exponential on a disk: the azimuthal integral gives $2\pi J_0$, followed by integration of $r J_0$ in radius. The factors include the jump two, the two disks and division by rectangle area. No other modes appear on the tiling square.

Sum over both frequency signs up to $\rho\le K$ excluding zero, and put
$$
        M_K=\sum |c_{i,j}|^2,\qquad B_K=\sum |c_{i,j}|^2/\rho .
$$
Since $u^2=1$ the remaining squared mass is exactly $4f(1-f)-M_K$. Using $F(r)\le1/r$ gives
$$
 \mathcal E_J(u_{\rm disks})-m^2\le
   \frac{8\pi R J}{\beta h}
   +\frac{h}{2\pi}\left(B_K+\frac{4f(1-f)-M_K}{K}\right).           \tag{13}
$$
At $K=135$ the right side is below $0.010284613$. Compared using the full enclosures in §16 the margin is greater than $3.94\times10^{-6}$.

Thus (3) fails at $|m|=8/25$. This does not establish a disk ground state. It proves that no interval of guaranteed stripe optimality can include that bias. The witness persists for a neighborhood by continuity of the finite bounds.

\newpage

## 16. Reproducing the separation

The program **disks.py** uses Arb ball arithmetic. It includes all integers satisfying $49i^2+16j^2\le49K^2$, $i+j$ even, excluding $(0,0)$. It groups by squared radius with sign multiplicities. The table reports two calculations of the right sides of (12) and (13) with coarse outward rounding. The final column is a lower bound from the unrounded balls.

$$
\begin{array}{rrr|rrr}
 \text{bits}&K&n_0&\text{stripe lower}&\text{disk upper}&
                         10^6\,\text{gap}\\ \hline
 128&80&300&0.010288538&0.010284793&3.745\\
 192&135&900&0.010288552&0.010284613&3.940
\end{array}
$$

The second calculation counts 50,102 nonzero reciprocal vectors and bounds the omitted mass near $0.003311813$. Two negative controls change the multiplicities or the wall cost; the excess Fourier mass or failed comparison must be detected.

An independent check uses one disk per **oblique** primitive cell with generators $(h,0)$ and $(h/2,\beta h/2)$. The reciprocal vectors in units $2\pi/h$ are $(k,(2l-k)/\beta)$. The numerical computation includes the actual exponential factor. At $|k|,|l|\le450$ it gives a partial excess energy about $0.010284508$. Four additional direct integrals of the disk chord lengths check the Bessel normalization. These floating-point controls are not used as tail bounds.

The strict comparison does not depend on fitting a period to the box: the stripe lower bound minimized over arbitrary periods. Changing the sign of every dipole gives an identical example at the opposite bias.

\newpage

## 17. Other checks and limits of the result

The program **spectra.py** also builds $M_s$ by summing periodic Green images in closed form, using the kernel at distance $0\le x\le R$
$$
       \frac{e^{-\sqrt s x}+e^{-\sqrt s(R-x)}}
                              {2\sqrt s(1-e^{-\sqrt s R})}.
$$
It diagonalizes the resulting matrices without the trace-energy argument. Checks include one and several periods, both majority labels, zero and nonzero transverse frequencies, and weak and strong screening. In 256 cases the lowest eigenvalue agreed with $g$ to within $4\times10^{-15}$ in our run. The program also compares the allocated tension with the differentiated Fourier series (11). The checks are finite; the strict inequalities for arbitrary wall displacements use §§9–13.

The distinction between local and global tests is essential. At the explicit bias in §14, an optimized wall array on a compatible rectangle still passes the smooth displacement test. The disk array need not be connected to the stripe by a small graph displacement. In fact, to witness failure of (3) in a square it suffices to beat the unrestricted stripe **density**, as in §15.

A proof of (3) near balance must control general finite-perimeter sets including junctions, curved walls and multiple length scales. Neither a fixed-cell stability estimate nor the $O(m^2)$ error in (8) gives that sign. Conversely, finding a lower-energy configuration at one nonzero bias can only restrict the possible interval; it cannot rule out every smaller interval.

\newpage

## 17a. Can large patches of different stripes do better?

In fact $S_J(m)$ is **strictly convex** in the prescribed mean. Extend it to the pure phases by $S_J(\pm1)=1$; continuity there follows by squeezing between $m^2$ and one (send $P$ to infinity in (2) using Parseval and dominated convergence in the Fourier form).

Write $q=1/P$. Regard $T_\lambda$ in §4 as a function of two independent widths. It is strictly concave in the positive quadrant by the argument of §6. Thus
$$
             qT_\lambda(f/q,(1-f)/q)
$$
is strictly concave jointly in $(f,q)$ for $0<f<1$, $q>0$. Indeed the mixed widths for two pairs with weights $\theta_i$ are the convex combination of their widths with weights $\theta_i q_i/\sum_j\theta_j q_j$. Distinct pairs have distinct width vectors. By (5) this makes the stripe energy strictly convex in $(f,q)$: the wall density is linear in $q$ and each integrated resolvent term is strictly convex. Mix the two **optimal** frequencies to test the intermediate composition. This proves strict convexity of the minimum, which extends to the endpoints by continuity and absence of any affine subinterval.

For a concrete consequence, divide the unit square into finitely many fixed rectangles and dilate by $L\to\infty$. Fill each with a fixed infinite stripe pattern of arbitrary orientation, period and composition, or with a pure phase, and extend the square periodically. Its energy tends to the area-weighted mean of the individual densities. Indeed the interface cost at the seams is $O(1/L)$ per area, and averages within each rectangle converge by periodicity. For the field term use the planar kernel
$$
           K(x)=\frac1{2\pi}\left(\frac1{|x|}
                     -\frac1{\sqrt{1+|x|^2}}\right).
$$
It integrates to one and has multiplier $F$: it is the integral of the planar Poisson kernels $t/(2\pi(|x|^2+t^2)^{3/2})$ from $t=0$ to one, with multipliers $e^{-t|k|}$. Convolve on the periodic extension. At distance greater than $D$ from the seams, replacing that extension by the local infinite pattern costs at most $2\int_{|x|>D} K(x)\,dx$. The boundary strips have relative area $O(D/L)$. Send $L$ and then $D$ to infinity. Strict convexity now rules out any gain in this limit; mixing distinct means even gives a strict loss. This argument does not control finite patches at the stripe scale.

\newpage

## 18. References and distinction from existing results

**[1]** D. Bennett, M. Muñoz Basagoiti and E. Artacho, [*Electrostatics and domains in ferroelectric superlattices*](https://doi.org/10.1098/rsos.201270), [preprint](https://arxiv.org/abs/1912.13115v1), §§I–II and Appendix A, especially Eq. (20) for unequal widths. Our kernel assumes a single homogeneous background dielectric.

**[2]** T. H. Johansen, A. V. Pan and Y. M. Galperin, [*Exact asymptotic behavior of magnetic stripe domain arrays*](https://doi.org/10.1103/PhysRevB.87.060402), [preprint](https://arxiv.org/abs/1211.1366v1), Eq. (1). This is the magnetic plate analogue. An energy calculation for a periodic array does not rule out non-parallel competitors.

**[3]** D. Reggiani, [*Global minimality of lamellae for isotropic Ohta–Kawasaki and Yukawa energies*](https://arxiv.org/abs/2610.08485v2), §3, in particular Theorem 3.1. We use its scalar screened comparison with the total variation normalization as stated in that version.

**[4]** D. Reggiani, [*A calibration approach to lamellar minimizers of the Ohta–Kawasaki and Yukawa energies*](https://arxiv.org/abs/2612.39434v1), Theorems A and B and §§4–5. The positive-bias interval for the unscreened Ohta–Kawasaki model is a motivation. Neither the inverse Laplacian nor any one screened comparison has the multiplier (1).

**[5]** A. Giuliani, J. L. Lebowitz and E. H. Lieb, [*Modulated phases of a 1D sharp interface model in a magnetic field*](https://arxiv.org/abs/0905.3758v1), Theorem 1. They treat reflection-positive interactions at fixed magnetization with reflected boundary extension. Section 5 above gives the elementary fixed-period comparison used here.
