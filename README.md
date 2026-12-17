# Zari Trends — Sales & Inventory Analytics

A collection of Python analytics scripts designed to model daily sales volatility, optimize warehouse inventory levels, and analyze marketing channel performance for **Zari Trends**.

## Project Overview

This repository contains two standalone scripts built with **NumPy**, **pandas**, and **Matplotlib**:

| Script | Description |
| :--- | :--- |
| **`zari_sales.py`** | Simulates 30 days of daily sales data with demand spikes (Days 15–17), computes safety stock and reorder points, checks warehouse stock alerts, and plots a 30-day sales spike chart. |
| **`zari_final.py`** | Integrates inventory optimization metrics with order-level channel analytics (`Instagram`, `TikTok`, `Website`), identifies the most popular payment method, and renders a two-panel visual dashboard. |

## Key Features

* **Inventory Optimization (NumPy):** Calculates average daily sales, sales volatility, **Safety Stock**, and **Reorder Point** thresholds based on supplier lead time.
* **Reorder Alerting:** Compares current warehouse stock against the reorder point and triggers a low-stock warning when replenishment is needed.
* **Channel & Payment Analytics (pandas):** Aggregates order revenue by marketing channel and detects the most frequently used payment method.
* **Visual Dashboards (Matplotlib):** Generates line charts highlighting demand spikes alongside bar charts comparing channel revenue.

## Prerequisites

* Python 3.8+
* Required libraries: `numpy`, `pandas`, `matplotlib`

Install dependencies using:

```bash
pip install numpy pandas matplotlib
