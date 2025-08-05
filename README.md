# 28424: Improved Streaming Algorithm for Fair k-Center Clustering

  ## Settings

  - Python version: 3.8

  ## Data sets

  - wholesale (example)
  - student 
  - bank
  - sushiA
  - CreditCard
  - Adult
  - CelebA
  - SimuA
  - SimuB

### Running
   ```bash
   python3 run_experiments.py
   ```

> **Note:**


```
// Example showing the settings of the 
int[] k_vary = {10}; //number of clusters
double[] c = {0.1}; //constraint ratios
double[] c1 = {0.0}; //repetition ratios
```

  #### output
  -  Measure the cost and runtime of the fair $k$-center clustering.
