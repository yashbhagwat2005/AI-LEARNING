import numpy as np
import pandas as pd

data = pd.read_csv("LAB_9/LAB_10/cities.csv")
points = data.values  

k = 3  



def assign_clusters(points, centroids):
    distances = np.linalg.norm(points[:, None, :] - centroids[None, :, :], axis=2)
    return np.argmin(distances, axis=1)



def compute_ssd(points, centroids, labels):
    ssd = 0
    for i in range(k):
        cluster_points = points[labels == i]
        if len(cluster_points) > 0:
            ssd += np.sum((cluster_points - centroids[i])**2)
    return ssd


def gradient_descent(points, centroids, labels, lr=0.01, iterations=50):
    for _ in range(iterations):
        for i in range(k):
            cluster_points = points[labels == i]
            if len(cluster_points) > 0:
                grad = 2 * (centroids[i] - np.mean(cluster_points, axis=0))
                centroids[i] -= lr * grad
    return centroids

def newton_method(points, centroids, labels, iterations=10):
    for _ in range(iterations):
        for i in range(k):
            cluster_points = points[labels == i]
            if len(cluster_points) > 0:
                mean = np.mean(cluster_points, axis=0)
                centroids[i] = mean  # Hessian inverse simplifies → direct mean
    return centroids

def run_method(method_name):
    centroids = points[np.random.choice(len(points), k, replace=False)]

    for _ in range(20):
        labels = assign_clusters(points, centroids)

        if method_name == "gd":
            centroids = gradient_descent(points, centroids, labels)
        elif method_name == "newton":
            centroids = newton_method(points, centroids, labels)

    labels = assign_clusters(points, centroids)
    ssd = compute_ssd(points, centroids, labels)

    return centroids, ssd

gd_centroids, gd_ssd = run_method("gd")
nr_centroids, nr_ssd = run_method("newton")



print("Gradient Descent Airports:")
print(gd_centroids)
print("SSD:", gd_ssd)

print("\nNewton-Raphson Airports:")
print(nr_centroids)
print("SSD:", nr_ssd)