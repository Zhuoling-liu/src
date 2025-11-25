import data_pipeline as dp
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib 
def train_model(name:str,start_data:str,end_data:str):
    data = dp.download_and_process_data(name,start_data,end_data)
    feature_cols = ["return_1d", "return_5d", "return_10d", "avg_return_5d", "vol_5d"]
    X = data[feature_cols]
    y = data["target"]
    size = int(0.8 * len(data))
    train_y = y.iloc[:size]  
    train_x = X.iloc[:size]
    test_y = y.iloc[size:]
    test_x = X.iloc[size:]
    model = make_pipeline(
            StandardScaler(),
            LogisticRegression()
    )
    model.fit(train_x, train_y)
    predictions = model.predict(test_x)
    accuracy = accuracy_score(test_y, predictions)
    print(f"Model accuracy: {accuracy*100:.2f}%")
    model_path = dp.DATA_DIR / f"{name}_{start_data}_{end_data}_model.joblib"
    joblib.dump(model, model_path)
    print(f"Saved trained model to {model_path}")