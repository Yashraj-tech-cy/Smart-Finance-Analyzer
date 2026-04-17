from sklearn.linear_model import LinearRegression
import numpy as np

def predict_spending(df):
    df = df[df['Amount'] < 0]  # only expenses
    df['Day'] = df['Date'].dt.day

    X = df[['Day']]
    y = df['Amount']

    model = LinearRegression()
    model.fit(X, y)

    future = np.array([[31]])
    prediction = model.predict(future)

    return prediction[0]
