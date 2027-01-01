# What an isolated engine can do

[Science guide](README.md) · [Next](crossover.md)

## Operational task

There are M blocks of n distinguishable qubits, N = Mn, each of gap one. A cold spin is diagonal with excitation probability p = 1/(1+exp β), where β > 0. All spins are independent. One block j has excitation probability q with p < q < 1/2. Write Pⱼ for the corresponding classical input law and P₀ for the all-cold law. The battery is a two-level system of positive integer gap Δ, starting in the lower level.

Apply one unitary commuting with total energy. No auxiliary system, measurement record, second bath or reset is available. The isolated unitary can depend on n, M, p, q and Δ. In the hidden problem it must work for every j. Maximize the minimum probability of finding the battery excited, counting all attempts. The known-location benchmark can tailor its unitary to j. No condition is imposed on the discarded spin state.

## A capacity constraint

For each string z with K excitations, write f(z) for its conditional probability of charging. Let D(K) = binomial(N,K), zero outside the allowed range. On the input subspace of energy K an excited battery leaves space for only D(K−Δ) orthogonal spin strings. Taking the trace of the pulled-back success projection gives

> `0 ≤ f(z) ≤ 1,     Σ over |z|=K of f(z) ≤ D(K−Δ).`

Conversely choose any set of at most D(K−Δ) strings from each shell. Pair them injectively to distinct battery-excited outputs and swap those basis vectors. Keep every other basis vector fixed. This permutation charges on exactly the chosen strings and preserves total energy. In particular, a symmetric set gives the same success probability at every hidden location.

Fractional allocation on a tie is also possible without a coin. Put a discrete Fourier unitary within the tied input subspace before swapping a chosen number of its labels. Every tied input then sees the same fraction. Thus the exact finite hidden optimum follows by sorting each shell by the uniform mixture likelihood and handling the last tie this way. This maximizes the average by the capacity constraint. Since the likelihood is invariant under block permutations, the resulting charge probabilities are identical for all j. The [asymptotic construction](crossover.md) avoids fractional ties entirely.

Under P₀ every string in a shell has probability p^K (1−p)^(N−K). Multiply the capacity bound by this weight and sum. Shifting K by Δ proves

> `E₀ f ≤ (p/(1−p))^Δ = exp(−βΔ).`

This bound holds even for coherent unitaries. It alone is generally weaker than the shell constraints. Achievability will enforce the latter.

## Four spins

With two blocks of two, p = 1/4 and q = 1/2, a unit battery gap allows one string at weight one and four at weight two. In the second shell, prefer the two strings concentrated in one block, then take half of the four split configurations. At weights three and four every string fits. The success probability is 31/64. This finite illustration allows q = 1/2 by continuity. The large-system theorem uses strictly positive temperatures.
