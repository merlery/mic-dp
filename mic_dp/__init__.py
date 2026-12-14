"""mic_dp: correlation-guided differential privacy (MIC-DP)."""

from .core import (
    feature_selection,
    calculate_sensitivity,
    calculate_mic_with_target,
    calculate_pearson_corr,
    compute_mahalanobis_distances,
    normalize,
    noise_scaling_MIC,
    noise_scaling_pearson,
    noise_scaling_mahalanobis_distances,
    correlated_dp_gaussian,
    correlated_dp_laplace,
    mean_absolute_error,
    cluster_and_evaluate,
    calculate_ari,
    calculate_v_measure,
)

__version__ = "0.3.3"

__all__ = [
    "feature_selection",
    "calculate_sensitivity",
    "calculate_mic_with_target",
    "calculate_pearson_corr",
    "compute_mahalanobis_distances",
    "normalize",
    "noise_scaling_MIC",
    "noise_scaling_pearson",
    "noise_scaling_mahalanobis_distances",
    "correlated_dp_gaussian",
    "correlated_dp_laplace",
    "mean_absolute_error",
    "cluster_and_evaluate",
    "calculate_ari",
    "calculate_v_measure",
]
