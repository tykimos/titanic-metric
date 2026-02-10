import sys
import pandas as pd

def accuracy_score(y_true, y_pred):
    if len(y_true) != len(y_pred):
        raise ValueError("Length mismatch between ground_truth and prediction")

    correct = (y_true == y_pred).sum()
    return correct / len(y_true)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python acc.py <ground_truth.csv> <prediction.csv>")
        sys.exit(1)

    gt_path = sys.argv[1]
    pred_path = sys.argv[2]

    # CSV 로드 (첫 번째 컬럼만 사용)
    y_true = pd.read_csv(gt_path, header=None).iloc[:, 1]
    y_pred = pd.read_csv(pred_path, header=None).iloc[:, 1]

    acc = accuracy_score(y_true, y_pred)
    print(f"Accuracy: {acc:.6f}")
