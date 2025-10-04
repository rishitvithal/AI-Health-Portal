from typing import List, Dict

def weighted_f1(y_true: List[str], y_pred: List[str], f1_weights: Dict[str, float]) -> Dict:
    classes = list(f1_weights.keys())
    precision_dict = {}
    recall_dict = {}
    f1_dict = {}
    
    for cls in classes:
        true_positives = sum(1 for t, p in zip(y_true, y_pred) if t == cls and p == cls)
        predicted_as_cls = sum(1 for p in y_pred if p == cls)
        actual_cls = sum(1 for t in y_true if t == cls)
        
        if predicted_as_cls == 0:
            precision = 0.0
        else:
            precision = true_positives / predicted_as_cls
        precision_dict[cls] = round(precision, 3)
        
        if actual_cls == 0:
            recall = 0.0
        else:
            recall = true_positives / actual_cls
        recall_dict[cls] = round(recall, 3)
        
        if precision + recall == 0:
            f1 = 0.0
        else:
            f1 = 2 * precision * recall / (precision + recall)
        f1_dict[cls] = round(f1, 3)
    
    weighted_f1_score = sum(f1_dict[cls] * f1_weights[cls] for cls in classes)
    weighted_f1_score = round(weighted_f1_score, 3)
    
    return {
        'precision': precision_dict,
        'recall': recall_dict,
        'F1': f1_dict,
        'weighted_F1': weighted_f1_score
    }