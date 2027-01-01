# Finding the charge threshold

[Science guide](README.md) · [Checks](../verification/README.md)

## The limiting probability

Use natural logarithms and let Φ denote the standard normal cumulative distribution function. Take n and M to infinity with ln M = o(n^(1/3)), fixed p in (0,1/2) and βΔ/ln M → a in (0,∞). Set v = p(1−p). Fix J = M for the hidden problem or J = 1 if the warm block is known. Define

> `t = √(2(βΔ + ln J)),     μ = √n (q−p)/√v.`

Whenever μ−t → x finite, the optimum in the [isolated task](shells.md) tends to Φ(x). The limits for μ−t → ±∞ are one and zero respectively. The engine’s charging probability is a work tail. It does not certify a low-entropy battery at an intermediate success probability.

## Converse by truncating the warm likelihood

Let Xⱼ count excitations in block j and write Zⱼ = (Xⱼ−np)/√(nv). Its likelihood ratio Lⱼ under Pⱼ relative to P₀ is

> `(q/p)^Xⱼ ((1−q)/(1−p))^(n−Xⱼ).`

Start at finite x. Choose h = t^(−1/2), and truncate Lⱼ to zero when Zⱼ > t−h, obtaining Tⱼ. The likelihood increases with the count. Evaluating its logarithm at the real cutoff and Taylor expanding about p bounds it on the retained range by

> `μ(t−h) − μ²/2 + O(t³/√n)`  
> `≤ (t−h)²/2 + o(1).`

Indeed the constant term about count np is −nD(p‖q), and the slope in Z is √(nv) times the difference of log odds. Both expansions are uniform for μ = O(t), since p is fixed. The remainder vanishes by the growth assumption.

Use a uniform prior on the J possible blocks. Under P₀ the Tⱼ are independent with means at most one and second moments at most exp((t−h)²/2 + o(1)). For their average T, Cauchy–Schwarz and the cold capacity bound give

> `(E₀ fT)² ≤ exp(−βΔ) [1 + exp((t−h)²/2 + o(1))/J] → 0.`

The removed mass contributes at most Pⱼ(Zⱼ > t−h), which tends to Φ(x) by the binomial central limit theorem since q → p. The minimum cannot exceed this average. For μ−t → −∞ the same bound on T holds, and bounded variance makes the removed mass vanish.

## A permutation attaining the limit

In each total-energy shell attempt to charge every string with max Zⱼ ≥ t+h over the J candidate locations. Use this rule if all selected strings fit. Otherwise charge none in that shell. For deterministic implementation the test is simply a specification of a permutation on the input basis. It needs no measured location. The ceiling on the output dimension is the only capacity used.

Under any Pⱼ with μ = t + O(1), the total count K lies within √N ln M of Np with probability tending to one. Its mean displacement is O(√n t), and its variance is at most N/4. On these shells put u = K/N. The fraction of slots available for charging is

> `D(K−Δ)/D(K) = product over i = 0,…,Δ−1 of (K−i)/(N−K+i+1)`  
> `            = exp(−βΔ + o(1)).`

The error in the log is O(Δ ln M/√N + Δ²/N). Under the uniform law on a shell, any candidate block count is hypergeometric with success fraction u. Its exponential moment is at most that of a binomial with n draws and parameter u. Indeed the normalized elementary symmetric mean of the N factors 1 or exp(s) is at most their arithmetic mean raised to n by Maclaurin’s inequality. Chernoff optimization gives the bound exp(−nD(y‖u)) for exceeding proportion y > u.

At y = p + (t+h)√(v/n) one has nD(y‖u) = (t+h)²/2 + o(1). The cubic term is O(t³/√n) and the displacement of the shell contributes O(t ln M/√M + (ln M)²/M). By a union bound the selected fraction is at most

> `J exp(−(t+h)²/2 + o(1)) = exp(−βΔ − th − h²/2 + o(1)).`

Thus all selected strings fit for large n on every typical shell. The warm block alone crosses the test with probability tending to Φ(x), proving attainment.

For μ−t → +∞ one must allow more strongly shifted shells. Use the same construction but test each count relative to u = K/N, at threshold nu + (t+h)√(nu(1−u)). Uniformly with high probability u lies within (q−p)/M + ln M/√N of p. Consequently Δ times this displacement tends to zero for bounded q, so the rank estimate still holds. The Chernoff expansion now uses u directly, uniformly away from zero and one. The expected surplus Xⱼ−K/M is n(q−p)(1−1/M), with variance O(n). In units √(nv), the threshold is t+h+o(1), while μ(1−1/M)−t tends to infinity, proving the upper limit.

## Energetic meaning

At a fixed interior success probability, nD(q‖p) = μ²/2 + o(1) in the crossover. Its leading threshold is βΔ + ln J with an O(√ln M) window. The term ln M is the thermodynamic cost of hiding the warm location in this growing family. The conclusion concerns existence under arbitrary energy-conserving unitaries. Complexity of implementing the permutations and repeated battery reuse are separate costs.
