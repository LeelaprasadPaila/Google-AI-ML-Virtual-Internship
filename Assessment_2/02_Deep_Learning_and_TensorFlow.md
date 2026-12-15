# 02 — Deep Learning & TensorFlow

Covers **Question 9** from Assessment 2.

---

## Q9. How TensorFlow Facilitates Neural Network Creation & Training

> **How does TensorFlow facilitate the creation and training of neural networks?**

TensorFlow (developed by Google Brain) provides an end-to-end ecosystem for building, training, and deploying neural networks through:

1. **Computational Graphs:** Represents operations as nodes and tensors as edges in a Directed Acyclic Graph (DAG), enabling graph-level optimization and parallel execution.
2. **Automatic Differentiation:** Automatically computes gradients with respect to trainable parameters (`tf.GradientTape`), simplifying backpropagation.
3. **Eager Execution (TensorFlow 2.0+):** Evaluates operations immediately like standard Python, making prototyping and debugging intuitive.
4. **High-Level APIs (Keras):** `tf.keras` offers modular, user-friendly building blocks (Sequential, Functional, and Model Subclassing APIs) for rapid model construction.
5. **Optimizers & Loss Functions:** Built-in implementations of SGD, Adam, RMSProp, and standard/custom loss functions.
6. **Hardware Acceleration:** Seamless execution across CPUs, NVIDIA GPUs (CUDA/cuDNN), and Google TPUs.
7. **TensorBoard:** Interactive visualization suite for tracking training metrics, model graphs, and weight distributions.
8. **TensorFlow Extended (TFX):** Production pipeline tooling for data validation, model analysis, and serving.
