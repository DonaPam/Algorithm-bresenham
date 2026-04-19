# Bresenham Line Algorithm vs scikit-image

## 📌 Overview

This project implements the **Bresenham line drawing algorithm** in Python and compares it with the equivalent function provided by the **scikit-image** library.

The goal is to:

* understand how the algorithm works
* compare its results with a library implementation
* evaluate performance differences
* visualize the generated segments

---

##  Implementations

### 1. Manual Implementation (Bresenham)

The Bresenham algorithm is implemented from scratch using integer arithmetic.
It incrementally determines which pixel should be selected to form a straight line between two points.

### 2. Library Implementation

The project uses the `line()` function from **scikit-image**, which provides an optimized version of line rasterization.

---

##  Features

* Generation of line segments between two points
* Visual comparison of both methods
* Performance benchmarking
* Graphical analysis:

  * pixel-by-pixel comparison
  * execution time curves

