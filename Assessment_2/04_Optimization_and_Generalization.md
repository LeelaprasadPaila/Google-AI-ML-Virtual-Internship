# 04 — Optimization & Generalization

Covers **Questions 8, 11, 12, and 13** from Assessment 2.

---

## Q8. Bias-Variance Trade-off

> **Discuss the bias-variance trade-off in the context of model complexity and overfitting.**

- **Bias:** Error from overly simplistic model assumptions; high bias causes **underfitting** (poor performance on both training and test sets).
- **Variance:** Sensitivity to small fluctuations/noise in the training data; high variance causes **overfitting** (low training error, high test error).
- **Trade-off:** Increasing model complexity (more features, higher-degree polynomials, deeper networks) reduces bias but increases variance. The goal is to find the complexity sweet spot that minimizes total generalization error on unseen data.

---

## Q11. Techniques to Handle Overfitting

> **What techniques can be employed to handle overfitting in machine learning models?**

1. **Cross-Validation:** Detect overfitting across multiple validation folds.
2. **Regularization (L1 / L2):** Penalize large weights in the loss function.
3. **Reduce Model Complexity:** Fewer parameters, simpler architectures, or feature selection.
4. **Early Stopping:** Halt training when validation loss begins to degrade.
5. **Data Augmentation:** Apply label-preserving transformations (e.g., rotation, scaling, flipping).
6. **Dropout:** Randomly zero out a fraction of neural network units during training to prevent co-adaptation.
7. **Ensemble Methods:** Combine diverse models via bagging (Random Forest) or boosting.
8. **Decision Tree Pruning:** Remove branches with minimal information gain.
9. **Feature Engineering & Noise Reduction:** Clean outliers and craft informative features.
10. **Larger Training Datasets:** Expose the model to more diverse examples.

---

## Q12. Regularization (L1, L2, and Elastic Net)

> **What is the purpose of regularization in machine learning, and how does it work?**

Regularization adds a penalty term to the objective function to constrain parameter magnitudes, discouraging the model from fitting noise:

- **L1 Regularization (Lasso):** Adds $\lambda \sum_{i=1}^{n} |w_i|$ to the loss. Promotes **sparsity**, driving some weights to exact zero and performing implicit feature selection.
- **L2 Regularization (Ridge):** Adds $\lambda \sum_{i=1}^{n} w_i^2$ to the loss. Shrinks weights smoothly toward zero without forcing exact sparsity.
- **Elastic Net:** Combines both penalties: $\lambda_1 \sum_{i=1}^{n} |w_i| + \lambda_2 \sum_{i=1}^{n} w_i^2$.

---

## Q13. Hyperparameters & Tuning Strategies

> **Describe the role of hyper-parameters in machine learning models and how they are tuned for optimal performance.**

**Hyperparameters** are external configuration settings specified *before* training begins (e.g., learning rate, tree `max_depth`, regularization strength $\lambda$, SVM kernel choice, hidden layer sizes), unlike model parameters (weights) learned during training.

### Common Tuning Methods
- **Grid Search (`GridSearchCV`):** Exhaustively evaluates every combination in a predefined parameter grid.
- **Random Search (`RandomizedSearchCV`):** Samples parameter combinations randomly from distributions; often more efficient than grid search in high-dimensional spaces.
- **Bayesian Optimization (e.g., Optuna, Hyperopt):** Builds a probabilistic surrogate model to sequentially select promising configurations based on past evaluations.
- **Cross-Validation Integration:** Evaluates each configuration across folds to ensure the chosen hyperparameters generalize well.
