# Combined AES S-Box / Inverse S-Box (`aes-sbox-sel`) Boolean Circuits: 4D Pareto Frontier (`AD=5`, `GD=19`, `148g`, and `181g @ A40/AD6/GD23`)

22 exhaustively verified (`512/512` inputs), zero-`NOT`, zero-dead-gate straight-line Boolean circuits strictly over `{AND, XOR, XNOR}` implementing the **FIPS 197 combined AES S-box / Inverse S-box** (`aes-sbox-sel`: 9 inputs `c, x0..x7` → 8 outputs `y0..y7`, MSB-first, outputting `S(x)` when `c=0` and `S^{-1}(x)` when `c=1`).

Every circuit in this release is strictly non-dominated by the entire **NIST Circuit Complexity Project** `usnistgov/Circuits/data/slp/aes/aes-sbox-sel/` benchmark table (updated November 7, 2026; 9 circuits), strictly improving the 4D `(AND, AND-depth, Total Gates, Gate Depth)` Pareto frontier across every headline axis:

- **Strict 4D Dominance at `A=40, AD=6, GD=23`:** **`181` gates** vs. NIST's `184` gates (`-3` gates at identical `A=40, AD=6, GD=23`), plus **`163` gates** (`-21` gates vs. `184g`) at `A=40, AD=6, GD=33`.
- **First Explicit `AD=5` Combined AES S-Box / InvSbox Tier (`A=43`):** NIST's `aes-sbox-sel/` table stops at `AD=6`; this release provides **`AD=5`** circuits from **`187` gates** (`GD=38`) down to **`GD=20`** (`292` gates) and **`GD=21`** (`250` gates).
- **New Minimum Gate Count (`148` Gates):** **`148` gates** at both `A=41, AD=6` (`GD=28`, `-3` gates vs. NIST's `151` gates) and `A=40, AD=9` (`GD=38`, `-5` gates vs. NIST's `A=40` `153` gates).
- **New Minimum Gate Count & Depth at `A=36`:** **`170` gates** (`AD=7`, `-17` gates vs. NIST's `187` gates), **`180` gates** at `A=36, AD=6` (`-7` gates vs. `187g`), and **`GD=21..24`** at `A=36, AD=6` (`-2` to `-5` GD vs. NIST's `GD=26` floor at `A=36`).
- **New Minimum Gate Depth (`GD=19`):** **`209` gates** at `A=56, AD=6, GD=19` (`-1` GD below NIST's global `GD=20` floor).

## Complete Verified Pareto Table (`041`, All `0` NOT / `0` Dead Gates)

| Circuit File | #AND (A) | AD | #Gates (G) | GD | #XOR | #XNOR | Comparison vs. NIST Nov-2026 `aes-sbox-sel/` |
|---|---:|---:|---:|---:|---:|---:|---|
| `aes_sbox_sel_a36_ad6_g180_gd33.slp` | **36** | **6** | **180** | **33** | 115 | 29 | A36 AD6 min-gate (-7g vs NIST A36 187g) |
| `aes_sbox_sel_a36_ad6_g206_gd24.slp` | **36** | **6** | **206** | **24** | 139 | 31 | A36 AD6 low-GD (24 vs NIST 26) |
| `aes_sbox_sel_a36_ad6_g211_gd23.slp` | **36** | **6** | **211** | **23** | 144 | 31 | A36 AD6 low-GD (23 vs NIST 26) |
| `aes_sbox_sel_a36_ad6_g220_gd22.slp` | **36** | **6** | **220** | **22** | 153 | 31 | A36 AD6 low-GD (22 vs NIST 26) |
| `aes_sbox_sel_a36_ad6_g274_gd21.slp` | **36** | **6** | **274** | **21** | 208 | 30 | A36 AD6 min-GD (21 vs NIST 26) |
| `aes_sbox_sel_a36_ad7_g170_gd40.slp` | **36** | **7** | **170** | **40** | 105 | 29 | A36 AD7 min-gate (-17g vs NIST A36 187g) |
| `aes_sbox_sel_a40_ad6_g163_gd33.slp` | **40** | **6** | **163** | **33** | 115 | 8 | A40 AD6 min-gate (-21g vs NIST 184g) |
| `aes_sbox_sel_a40_ad6_g167_gd27.slp` | **40** | **6** | **167** | **27** | 120 | 7 | A40 AD6 balanced (-17g vs NIST 184g) |
| `aes_sbox_sel_a40_ad6_g174_gd24.slp` | **40** | **6** | **174** | **24** | 126 | 8 | A40 AD6 balanced (-10g vs NIST 184g) |
| `aes_sbox_sel_a40_ad6_g181_gd23.slp` | **40** | **6** | **181** | **23** | 133 | 8 | A40 AD6 strict dominance vs NIST 184g@GD23 (-3g at same GD) |
| `aes_sbox_sel_a40_ad7_g152_gd42.slp` | **40** | **7** | **152** | **42** | 108 | 4 | A40 AD7 min-gate (-1g vs NIST A40/AD7 153g) |
| `aes_sbox_sel_a40_ad9_g148_gd38.slp` | **40** | **9** | **148** | **38** | 99 | 9 | A40 AD9 min-gate at 40A (-5g vs NIST A40 153g) |
| `aes_sbox_sel_a41_ad6_g148_gd28.slp` | **41** | **6** | **148** | **28** | 101 | 6 | A41 AD6 global min-gate (-3g vs NIST 151g) |
| `aes_sbox_sel_a41_ad6_g149_gd27.slp` | **41** | **6** | **149** | **27** | 102 | 6 | A41 AD6 low-gate (-2g vs NIST 151g) |
| `aes_sbox_sel_a43_ad5_g187_gd38.slp` | **43** | **5** | **187** | **38** | 117 | 27 | AD=5 min-gate (187g, first explicit AD=5) |
| `aes_sbox_sel_a43_ad5_g193_gd32.slp` | **43** | **5** | **193** | **32** | 124 | 26 | AD=5 low-gate (32 GD) |
| `aes_sbox_sel_a43_ad5_g200_gd29.slp` | **43** | **5** | **200** | **29** | 129 | 28 | AD=5 balanced (29 GD) |
| `aes_sbox_sel_a43_ad5_g215_gd24.slp` | **43** | **5** | **215** | **24** | 141 | 31 | AD=5 balanced (24 GD) |
| `aes_sbox_sel_a43_ad5_g236_gd22.slp` | **43** | **5** | **236** | **22** | 160 | 33 | AD=5 low-GD (22 GD) |
| `aes_sbox_sel_a43_ad5_g250_gd21.slp` | **43** | **5** | **250** | **21** | 170 | 37 | AD=5 low-GD (21 GD) |
| `aes_sbox_sel_a43_ad5_g292_gd20.slp` | **43** | **5** | **292** | **20** | 212 | 37 | AD=5 min-GD (20, matches NIST global min-GD at AD=5) |
| `aes_sbox_sel_a56_ad6_g209_gd19.slp` | **56** | **6** | **209** | **19** | 143 | 10 | Global min-GD (19 vs NIST 20) |

## Reference Baseline: NIST `usnistgov/Circuits` `aes-sbox-sel/` (Nov 7, 2026 — All 9 Circuits)

| NIST Circuit File | #AND (A) | AD | #Gates (G) | GD | #XOR | #XNOR |
|---|---:|---:|---:|---:|---:|---:|
| `aes-sbox-sel-a36-ad6-g187-gd27-xx151-42` | 36 | 6 | 187 | 27 | 109 | 42 |
| `aes-sbox-sel-a36-ad6-g191-gd26-xx155-31` | 36 | 6 | 191 | 26 | 124 | 31 |
| `aes-sbox-sel-a40-ad6-g184-gd23-xx144-10` | 40 | 6 | 184 | 23 | 134 | 10 |
| `aes-sbox-sel-a40-ad6-g191-gd20-xx151-11` | 40 | 6 | 191 | 20 | 140 | 11 |
| `aes-sbox-sel-a40-ad7-g153-gd28-xx113-6` | 40 | 7 | 153 | 28 | 107 | 6 |
| `aes-sbox-sel-a40-ad7-g166-gd25-xx126-23` | 40 | 7 | 166 | 25 | 103 | 23 |
| `aes-sbox-sel-a41-ad6-g151-gd24-xx110-10` | 41 | 6 | 151 | 24 | 100 | 10 |
| `aes-sbox-sel-a41-ad6-g165-gd21-xx124-10` | 41 | 6 | 165 | 21 | 114 | 10 |
| `aes-sbox-sel-a41-ad6-g173-gd20-xx132-10` | 41 | 6 | 173 | 20 | 122 | 10 |

## Algebraic Construction & Attribution

1. **Rank-4 $\mathbb{F}_{2^8}$ Affine Involutions (`+8` ANDs Total):** Because $\mathrm{inv}(\alpha u) = \alpha^{-1} \mathrm{inv}(u)$ in $\mathbb{F}_{2^8} = \mathbb{F}_2[x]/(x^8+x^4+x^3+x+1)$, the affine map $P_\alpha(x) = \alpha^{-1} A^{-1}(x \oplus \text{0x63})$ satisfies $S^{-1}(x) = P_\alpha(S(P_\alpha(x)))$ for every $\alpha \in \mathbb{F}_{2^8}^\times$. Exhaustive enumeration over all $255 \times 8 = 2,040$ scalar/Frobenius symmetries confirms that exactly three multipliers $\alpha^{-1} \in \{\text{0xae}, \text{0x5f}, \text{0x1f}\}$, yield the minimum difference rank $\operatorname{rank}(P_\alpha \oplus I) = 4$, enabling any AES S-box circuit $S$ with $A_S$ ANDs and AND-depth $AD_S$ to be promoted to `aes-sbox-sel` with `A = A_S + 8` (`4` input ANDs + `4` output ANDs) and `AD = AD_S + 2`. For $\alpha^{-1} = \text{0xae}$, the constant offset is single-bit (`0x20`) and the 4-row factor $F(x)$ has minimal row weights `(1, 2, 2, 3)`.
2. **Slack-Aware Linear Boundary Fusion:** Wrapping public Oct-2026 NIST `aes-sbox` nonlinear cores (`a28`, `a32`, `a33`, `a35-ad3`, `a48-gd11` from `usnistgov/Circuits/data/slp/aes/aes-sbox/`) and Boyar–Peralta composite-field tower cores (Boyar & Peralta, SEA 2010 / SEC 2012; Canright, CHES 2005), we jointly synthesize the fused input linear map over `[x0..x7, c, a0..a3]` under exact core-slack depth bounds and jointly synthesize `[y'_0..y'_7, g_0..g_3]` directly from the nonlinear core exit wires `Z` so `b_k = c & g_k` executes in parallel with the output linear tail.
3. **Conservative Scope:** No claim of proven global circuit-complexity lower-bound optimality is made; all improvements are stated against the published NIST Nov-7-2026 `aes-sbox-sel/` benchmark table (`usnistgov/Circuits`).

## References

- **NIST Circuit Complexity Project**, `usnistgov/Circuits` (`data/slp/aes/aes-sbox-sel/` updated Nov 7, 2026; `data/slp/aes/aes-sbox/` updated Oct 2026), https://github.com/usnistgov/Circuits.
- **NIST FIPS 197** (2001 / updated 2023), *Advanced Encryption Standard (AES)*.
- **J. Boyar & R. Peralta** (2010, SEA; 2012, SEC), *A new combinational logic minimization technique with applications to cryptology* / *A small depth-16 circuit for the AES S-box*.
- **D. Canright** (2005, CHES), *A Very Compact S-Box for AES*.

## Independent Verification

```bash
sha256sum -c SHA256SUMS
python3 verify_aes_sbox_sel.py
```

## License

MIT License (see `LICENSE`).
