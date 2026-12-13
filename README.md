# Automated-Data-Quality-Assessment-Framework
# Automated Data Quality Assessment Framework

## Project Overview

A Python-based framework for automated data quality assessment and preprocessing in machine learning pipelines.

The project demonstrates how data quality issues can be identified, measured and addressed before model training.

## Features

- Missing value detection
- Missing value percentage calculation
- Median-based data imputation
- Duplicate detection and removal
- IQR-based outlier detection
- Business rule validation
- Automated data quality reporting
- CSV report generation

## Technologies

- Python
- Pandas
- NumPy

## Project Structure

- `dataQuality.py` — Main execution pipeline
- `dataQualityFramework.py` — Reusable data quality functions
- `original_quality_report.csv` — Initial data quality assessment
- `cleaned_quality_report.csv` — Post-processing assessment
- `cleaned_dataset.csv` — Processed dataset

## Experimental Results

Using a synthetic software testing dataset:

| Metric | Before | After |
|---|---:|---:|
| Total records | 6 | 5 |
| Missing values | 2 | 0 |
| Duplicate records | 1 | 0 |
| Overall completeness | 91.67% | 100% |

## Installation and Execution

Install the required dependencies:

`pip install pandas numpy`

Run the framework:

`python dataQuality.py`

## Research Relevance

This project provides a foundation for investigating automated data quality assessment, DataOps practices and machine learning reliability.

## Limitations

The current implementation uses a small synthetic dataset. Improved completeness does not necessarily guarantee improved data accuracy or machine learning performance.

## Future Research Directions

- Evaluation using real-world datasets
- Comparison of imputation techniques
- Machine learning performance evaluation
- Integration with automated DataOps pipelines
- Advanced anomaly detection

## Author

Iqra Parveen

Research interests: Software Engineering, DataOps, MLOps and Reliable AI Systems.
