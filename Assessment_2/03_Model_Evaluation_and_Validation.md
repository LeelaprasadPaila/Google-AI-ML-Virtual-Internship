# 03 — Model Evaluation & Validation

Covers **Questions 10, 14, and 15** from Assessment 2.

---

## Q10. Cross-Validation & Model Evaluation

> **Explain the concept of cross-validation and its importance in evaluating model performance.**

**Cross-validation** partitions a dataset into multiple subsets to train and validate a model across different splits, yielding a more reliable estimate of generalization performance than a single train-test split.

### Common Variants
- **K-Fold Cross-Validation:** Splits data into $k$ equal-sized folds; trains on $k-1$ folds and validates on the remaining fold across $k$ iterations, averaging the metrics.
- **Leave-One-Out Cross-Validation (LOOCV):** Special case where $k = N$ (one sample per validation fold); thorough but computationally expensive on large datasets.
- **Stratified Cross-Validation:** Preserves the original class distribution in every fold, which is critical for imbalanced datasets.

### Why It Matters
- Reduces bias from a single lucky/unlucky data split.
- Assesses model stability across data subsets.
- Guides **hyperparameter tuning** and **model selection**.
- Maximizes utility of limited datasets by using every sample for both training and validation.

---

## Q14. Precision, Recall, Accuracy & F1 Score

> **What are precision and recall, and how do they differ from accuracy in classification evaluation?**

| Metric | Formula | When to Prioritize |
| :--- | :--- | :--- |
| **Accuracy** | $\frac{TP + TN}{TP + TN + FP + FN}$ | Balanced classes where overall correctness matters |
| **Precision** | $\frac{TP}{TP + FP}$ | High cost of **False Positives** (e.g., spam filtering, medical over-treatment) |
| **Recall (TPR)** | $\frac{TP}{TP + FN}$ | High cost of **False Negatives** (e.g., fraud detection, disease screening) |
| **F1 Score** | $\frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ | Imbalanced datasets requiring a balance between precision and recall |

*Note:* Accuracy can be misleading on imbalanced datasets (e.g., predicting the majority class 99% of the time yields 99% accuracy while missing all minority-class instances).

---

## Q15. ROC Curve & AUC-ROC

> **Explain the ROC curve and how it is used to visualize the performance of binary classifiers.**

The **Receiver Operating Characteristic (ROC)** curve plots the **True Positive Rate (TPR)** against the **False Positive Rate (FPR)** across all classification thresholds:

$$\text{TPR} = \frac{TP}{TP + FN}, \qquad \text{FPR} = \frac{FP}{TN + FP}$$

- **Diagonal Line ($\text{TPR} = \text{FPR}$):** Represents a random classifier ($\text{AUC} = 0.5$).
- **Upper-Left Corner:** Indicates ideal performance (high TPR, low FPR).
- **AUC-ROC:** Scalar summary between $0.5$ (random) and $1.0$ (perfect discrimination across thresholds).
- **Limitation:** For severely imbalanced datasets, **Precision-Recall curves (AUC-PR)** often provide a more informative evaluation than ROC-AUC.
