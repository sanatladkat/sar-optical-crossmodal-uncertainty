import numpy as np

def calculate_entropy(probabilities):
    """Calculates Shannon entropy for a binary classification to measure model confusion."""
    # Add epsilon to prevent log(0) errors
    eps = 1e-15
    p = np.clip(probabilities, eps, 1 - eps)
    return - (p * np.log2(p) + (1 - p) * np.log2(1 - p))

def calculate_crossmodal_disagreement(p_sar, p_opt, lambda_weight=0.5):
    """
    Calculates U_disagreement: The core metric proving monsoon optical occlusion.
    Equation: U = |P_SAR - P_OPT| + λ * |H_SAR - H_OPT|
    """
    # 1. Predictive Divergence (Are the sensors guessing different things?)
    divergence = np.abs(p_sar - p_opt)
    
    # 2. Entropy Difference (Is one sensor confident while the other is guessing?)
    h_sar = calculate_entropy(p_sar)
    h_opt = calculate_entropy(p_opt)
    entropy_diff = np.abs(h_sar - h_opt)
    
    # 3. Combined Uncertainty Metric
    u_disagreement = divergence + (lambda_weight * entropy_diff)
    
    return u_disagreement, divergence, entropy_diff