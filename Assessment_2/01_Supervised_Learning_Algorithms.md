# 01 — Supervised Learning Algorithms

Covers **Questions 1–7** from Assessment 2.

---

## Q1. Logistic Regression & the Sigmoid Function

> **In logistic regression, what is the logistic function (sigmoid function) and how is it used to compute probabilities?**

In logistic regression, the **logistic (sigmoid) function** models the probability of a binary outcome by mapping any real-valued number $z \in (-\infty, +\infty)$ into the range $(0, 1)$:

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

where $z$ is the linear combination of input features and their corresponding weights:

$$P(Y = 1 \mid X) = \sigma(\beta_0 + \beta_1 X_1 + \beta_2 X_2 + \dots + \beta_n X_n)$$

- $P(Y = 1 \mid X)$ is the probability of the dependent variable $Y$ being $1$ given input features $X$.
- $\beta_0, \beta_1, \dots, \beta_n$ are the learned weights (with $\beta_0$ as the intercept/bias term).
- As $z \to +\infty$, $\sigma(z) \to 1$; as $z \to -\infty$, $\sigma(z) \to 0$.

Once $P(Y = 1 \mid X)$ is computed, a **decision threshold** (commonly $0.5$) is applied: if $P(Y = 1 \mid X) \ge 0.5$, the observation is classified as class `1`; otherwise, class `0`.

---

## Q2. Decision Tree Node Splitting Criteria

> **When constructing a decision tree, what criterion is commonly used to split nodes, and how is it calculated?**

Decision trees split nodes using **impurity measures**, which quantify the uncertainty or disorder of class labels within a node. The goal is to select splits that minimize child-node impurity (or maximize information gain).

### Gini Impurity

Measures how often a randomly chosen element would be incorrectly labeled if labeled randomly according to the node's class distribution:

$$\text{Gini}(t) = 1 - \sum_{i=1}^{C} p(i \mid t)^2$$

### Entropy

An information-theoretic measure of impurity for a node $t$:

$$H(t) = -\sum_{i=1}^{C} p(i \mid t) \log_2 p(i \mid t)$$

where $C$ is the number of classes and $p(i \mid t)$ is the proportion of class $i$ in node $t$. Algorithms such as **CART** evaluate candidate splits across features recursively until a stopping criterion (e.g., maximum depth or minimum samples per node) is reached.

---

## Q3. Entropy and Information Gain

> **Explain the concept of entropy and information gain in the context of decision tree construction.**

- **Entropy** $H(S)$ quantifies the disorder or randomness of class labels in dataset $S$:

$$H(S) = -\sum_{i=1}^{c} p_i \log_2(p_i)$$

- **Information Gain** $\text{IG}(S, A)$ measures the reduction in entropy achieved by splitting dataset $S$ on attribute $A$:

$$\text{IG}(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)$$

At each node, the decision tree algorithm computes the information gain for each candidate attribute and selects the attribute with the **highest information gain** to produce purer child nodes.

---

## Q4. Random Forest: Bagging & Feature Randomization

> **How does the random forest algorithm utilize bagging and feature randomization to improve classification accuracy?**

Random Forest combines **Bootstrap Aggregating (Bagging)** and **feature randomization** to build an ensemble of diverse, decorrelated decision trees:

1. **Bagging (Bootstrap Aggregating):**
   - Multiple subsets of the training data are created by random sampling **with replacement**.
   - Each subset trains an independent decision tree.
   - Predictions are aggregated via **majority voting** (classification) or **averaging** (regression), reducing variance and overfitting.

2. **Feature Randomization:**
   - At each split point, only a random subset of features (commonly $\sqrt{p}$ or $\log_2 p$ for $p$ total features) is considered.
   - This decorrelates individual trees so strong predictors do not dominate every tree.

**Key Benefits:** Reduced overfitting, improved stability against noise/outliers, and higher generalization accuracy on complex datasets.

---

## Q5. K-Nearest Neighbors (KNN) Distance Metrics

> **What distance metric is typically used in k-nearest neighbours (KNN) classification, and how does it impact the algorithm's performance?**

Common distance metrics in KNN for two points $\mathbf{p}$ and $\mathbf{q}$:

| Metric | Formula | Best Suited For |
| :--- | :--- | :--- |
| **Euclidean** | $d(\mathbf{p}, \mathbf{q}) = \sqrt{\sum_{i=1}^{n} (q_i - p_i)^2}$ | Continuous features with meaningful spatial distance |
| **Manhattan ($L_1$)** | $d(\mathbf{p}, \mathbf{q}) = \sum_{i=1}^{n} |q_i - p_i|$ | Grid-like paths, high-dimensional data, outlier robustness |
| **Minkowski** | $d(\mathbf{p}, \mathbf{q}) = \left(\sum_{i=1}^{n} |q_i - p_i|^p\right)^{1/p}$ | Generalization ($p=1 \Rightarrow$ Manhattan, $p=2 \Rightarrow$ Euclidean) |

**Performance Impact:**
- **Sensitivity to Feature Scaling:** Features with larger magnitudes dominate Euclidean distance; standardization or normalization is essential.
- **Decision Boundaries:** Different metrics yield different boundary geometries.
- **Computational Efficiency & Outliers:** Manhattan distance avoids squaring differences, making it faster in high dimensions and less sensitive to outliers than Euclidean distance.

---

## Q6. Naïve Bayes Feature Independence Assumption

> **Describe the Naïve Bayes assumption of feature independence and its implications for classification.**

Naïve Bayes assumes **conditional independence** among features given the class label $C$:

$$P(X \mid C) = \prod_{i=1}^{n} P(x_i \mid C)$$

**Implications for Classification:**
1. **Simplicity & Computational Efficiency:** Reduces the number of parameters to estimate, making training fast and less prone to overfitting in high dimensions.
2. **Low Data Requirements:** Performs well even with relatively small training sets.
3. **Interpretability:** Class-conditional probabilities directly indicate how each feature contributes to a prediction.
4. **Robustness & Limitations:** Handles irrelevant features well and excels in text classification/spam filtering, though accuracy can suffer when features are strongly correlated.

---

## Q7. Support Vector Machines (SVMs) & Kernel Functions

> **In SVMs, what is the role of the kernel function, and what are some commonly used kernel functions?**

The **kernel function** implicitly maps input data into a higher-dimensional space where a linear hyperplane can separate non-linearly separable classes, without explicitly computing the transformed coordinates (**the kernel trick**).

The SVM decision function is:

$$f(\mathbf{x}) = \text{sign}\left(\sum_{i=1}^{N} \alpha_i y_i K(\mathbf{x}_i, \mathbf{x}) + b\right)$$

**Common Kernel Functions:**
- **Linear:** $K(\mathbf{x}_i, \mathbf{x}) = \mathbf{x}_i^T \mathbf{x}$
- **Polynomial:** $K(\mathbf{x}_i, \mathbf{x}) = (\mathbf{x}_i^T \mathbf{x} + c)^d$
- **Radial Basis Function (RBF / Gaussian):** $K(\mathbf{x}_i, \mathbf{x}) = \exp\left(-\frac{\|\mathbf{x}_i - \mathbf{x}\|^2}{2\sigma^2}\right)$
- **Sigmoid:** $K(\mathbf{x}_i, \mathbf{x}) = \tanh(\alpha \, \mathbf{x}_i^T \mathbf{x} + c)$
