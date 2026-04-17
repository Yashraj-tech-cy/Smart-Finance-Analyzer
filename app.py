from src.data_processing import load_data
from src.categorization import categorize
from src.analysis import category_spending
from src.visualization import plot_category
from src.prediction import predict_spending

df = load_data()

df['Category'] = df['Description'].apply(categorize)

print(category_spending(df))

plot_category(category_spending(df))

print("Predicted expense:", predict_spending(df))
