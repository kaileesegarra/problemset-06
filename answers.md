# CMPS 6610 Problem Set 6
## Answers

**Name:** Kailee Segarra

### 1a

Let X be the number of comparisons made by randomized Quicksort. We know that E[X] = O(n log n). For any constant k > 0, applying Markov's inequality gives:

$$P(X \geq kn^2) \leq \frac{E[X]}{kn^2} = O\left(\frac{\log n}{n}\right).$$

Therefore, the probability of quadratic work is at most O(log n / n), which approaches zero as n increases. This is an upper bound, not the exact probability.

### 1b

For the usual randomized Quicksort comparison model, E[X] = 2(n+1)H_n - 4n, where H_n is the nth harmonic number. In particular, E[X] <= 2n ln n.

Using Markov's inequality with the threshold $10^c n\ln n$ gives:

$$P(X \geq 10^c n\ln n) \leq \frac{2n\ln n}{10^c n\ln n} = \frac{2}{10^c}.$$

More generally, using only the expected asymptotic bound from lecture gives O(10^(-c)). The probability is also bounded by 1. For example, when c = 2, the upper bound is 0.02. As c increases, the bound decreases exponentially in c. This shows that work much larger than the expected work is unlikely, although Markov's inequality does not prove that the work is always close to its mean.

### 2a

Run A independently up to k times. After each run, use C to check the answer. If the answer is correct, return it immediately. If none of the k attempts succeeds, report failure.

The probability that all k attempts fail is $(1-\epsilon)^k$. Therefore, the probability of at least one success is $1-(1-\epsilon)^k$.

To guarantee a success probability of at least $\delta$, choose k so that:

$$1-(1-\epsilon)^k \geq \delta$$

$$(1-\epsilon)^k \leq 1-\delta$$

$$k = \left\lceil\frac{\ln(1-\delta)}{\ln(1-\epsilon)}\right\rceil.$$

Both logarithms are negative, so their ratio is positive. Let T_A(n) be the deterministic worst-case work of A. Since verification costs O(W(n)), the worst-case work is

$$O\left((T_A(n)+W(n))\left\lceil\frac{\ln(1-\delta)}{\ln(1-\epsilon)}\right\rceil\right).$$

If A itself has O(W(n)) work, this simplifies to O(W(n) log(1/(1-delta)) / epsilon), using -ln(1-epsilon) >= epsilon. The success probability is at least delta because k is rounded up.

### 2b

Repeatedly run A and check its output using C. Return the answer only when C verifies that it is correct. There is no fixed limit on the number of attempts.

The number of attempts N follows a geometric distribution with success probability epsilon, so:

$$E[N] = \frac{1}{\epsilon}.$$

The expected work is O((T_A(n) + W(n)) / epsilon), or O(W(n) / epsilon) if the work of A is also O(W(n)).

This is a Las Vegas algorithm: it never returns an incorrect answer, and the probability of never terminating is zero because $(1-\epsilon)^k$ approaches zero as k increases. However, it does not have a fixed worst-case bound on the number of attempts.

### 3a

Implemented in `main.py`. Quicksort partitions the input into elements less than, equal to, and greater than the selected pivot. I used a stack to process the partitions in order and avoid Python's recursion limit on sorted inputs. The two pivot functions choose the first element and a random element, respectively. The comparison function also includes selection sort and Python's `sorted`.

### 3b

I compared 10 list sizes from 50 to 1500 elements using both randomly shuffled and already sorted permutations. Each measurement is the median of five runs, in milliseconds. All methods received separate copies of the same input for each trial. I used smaller list sizes than the original template to keep the quadratic sorting experiments manageable.

Random permutations (ms)
|    n |   qsort-fixed-pivot |   qsort-random-pivot |   selection-sort |   sorted |
|------|---------------------|----------------------|------------------|----------|
|   50 |              0.0313 |               0.0349 |           0.0321 |   0.0027 |
|  100 |              0.0666 |               0.0866 |           0.1108 |   0.0057 |
|  150 |              0.0992 |               0.1803 |           0.2742 |   0.0094 |
|  200 |              0.1456 |               0.1735 |           0.4183 |   0.0128 |
|  300 |              0.2336 |               0.3150 |           1.0561 |   0.0202 |
|  400 |              0.3739 |               0.4256 |           1.8036 |   0.0295 |
|  500 |              0.5102 |               0.4993 |           2.8159 |   0.0380 |
|  750 |              0.7671 |               0.8016 |           7.2140 |   0.1169 |
| 1000 |              1.0386 |               1.2075 |          11.5467 |   0.1138 |
| 1500 |              1.5558 |               1.6879 |          26.1276 |   0.1502 |

Already sorted permutations (ms)
|    n |   qsort-fixed-pivot |   qsort-random-pivot |   selection-sort |   sorted |
|------|---------------------|----------------------|------------------|----------|
|   50 |              0.0753 |               0.0377 |           0.0260 |   0.0005 |
|  100 |              0.2541 |               0.0741 |           0.0843 |   0.0006 |
|  150 |              0.6425 |               0.1403 |           0.1782 |   0.0011 |
|  200 |              0.9968 |               0.1606 |           0.2979 |   0.0011 |
|  300 |              2.3245 |               0.2953 |           0.8548 |   0.0020 |
|  400 |              4.1667 |               0.3907 |           1.4196 |   0.0031 |
|  500 |              6.7550 |               0.6524 |           2.4770 |   0.0048 |
|  750 |             17.4959 |               0.9040 |           6.1431 |   0.0062 |
| 1000 |             27.4896 |               1.0813 |          11.2747 |   0.0081 |
| 1500 |             63.0166 |               1.6253 |          20.6519 |   0.0101 |

On random inputs, both Quicksort variants were much faster than selection sort as the list size increased. At n = 1500, the fixed-pivot and random-pivot versions took about 1.56 ms and 1.69 ms, compared with 26.13 ms for selection sort. This agrees with the expected O(n log n) work of Quicksort on random permutations and the O(n^2) work of selection sort.

On sorted inputs, choosing the first element creates highly unbalanced partitions, since every pivot is the smallest element. The fixed-pivot version therefore takes O(n^2) work. At n = 1500, it took about 63.02 ms, compared with 1.63 ms for random-pivot Quicksort and 20.65 ms for selection sort. Random pivot selection maintains expected O(n log n) work regardless of the original ordering. Selection sort remains quadratic for either input type. The exact timings vary, but the overall trends agree with the theoretical bounds.

### 3c

The `sorted` column in both tables above contains the results for Python's built-in sorting function (Timsort), using the same input sizes and timing method. On random inputs, the fixed-pivot Quicksort was generally the fastest of the custom methods at larger sizes. At n = 1500, it took about 1.56 ms, while `sorted` took only 0.15 ms. On sorted inputs, random-pivot Quicksort was the fastest custom method at larger sizes, taking 1.63 ms compared with about 0.01 ms for `sorted`.

Timsort has O(n log n) worst-case work and can take O(n) work on already sorted inputs because it detects existing sorted runs. Python's built-in implementation also benefits from being implemented in optimized native code rather than Python loops and list comprehensions. This explains why `sorted` was faster than both Quicksort implementations for these experiments and why it was particularly fast on sorted lists.

The timings in the tables are from an actual run in the execution environment and may vary on another machine.
