# Week 4 – Deep Learning Fundamentals (Part 1)

## What This Week Was About

This week I moved from classical ML into deep learning and got introduced to neural networks — how they're structured and how they actually learn from data.

## Resources I Used

- [But what is a Neural Network?](https://youtu.be/aircAruvnKk?si=CUWvRIIX1UmxiOrJ) – 3Blue1Brown
- [How Neural Networks Learn](https://youtu.be/IHZwWFHWa-w?si=d_0iF-ATUrSaatog)

## What I Worked On

- Drew a simple neural network diagram (input layer → hidden layer → output layer) and labeled the neurons, weights, and biases.
- Broke down the **forward pass** in plain English — how an input travels through the network to become a prediction.
- Broke down the **backward pass** in plain English — how the network looks at its mistake and adjusts itself.
- Compared **ReLU, Sigmoid, and Softmax** and noted when each one is actually used.

## What I Learned

- A neural network is just layers of neurons connected by weights, with a bias added at each neuron.
- **Forward pass:** inputs get multiplied by weights, summed up, a bias is added, and the result is passed through an activation function — this repeats layer by layer until you get an output.
- **Backward pass:** once the network makes a prediction, the error (difference from the correct answer) is calculated, and the network works backward to adjust its weights and biases so the next prediction is a little better.
- This forward → compare → backward → adjust cycle repeats thousands of times, which is basically how a network "learns."
- Activation functions matter a lot:
  - **ReLU** — go-to choice for hidden layers, fast and works well with deep networks.
  - **Sigmoid** — useful for simple yes/no type outputs (values between 0 and 1).
  - **Softmax** — used when the output has to pick one class out of many, since it turns results into probabilities that add up to 1.

## Deliverables

- `Week4_Deep_Learning_Fundamentals.docx` – written task submission with the diagram, forward/backward pass explanation, and activation function comparison.
- `Week4_Deep_Learning_Fundamentals.pptx` – 8-slide visual walkthrough of the same concepts.

## Next Up

Planning to go deeper into backpropagation with the actual math, and start implementing a basic neural network from scratch.
