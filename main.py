import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from datetime import datetime, timedelta

# Generate synthetic weather data
def generate_synthetic_data(num_days=365):
    dates = [datetime.now() - timedelta(days=i) for i in range(num_days)]
    dates = dates[::-1] # Reverse to chronological order

    temperature = np.random.uniform(5, 30, num_days) + np.sin(np.linspace(0, 2 * np.pi, num_days)) * 10
    humidity = np.random.uniform(50, 90, num_days) - np.cos(np.linspace(0, 2 * np.pi, num_days)) * 5
    precipitation = np.random.choice([0, 0.1, 0.5, 1, 2], num_days, p=[0.6, 0.2, 0.1, 0.05, 0.05])

    data = {
        'date': dates,
        'temperature': temperature,
        'humidity': humidity,
        'precipitation': precipitation
    }
    return pd.DataFrame(data)

# Create a function to prepare the data for the model
def prepare_data(df):
    df['day_of_year'] = df['date'].apply(lambda date: date.timetuple().tm_yday)
    X = df[['day_of_year']]
    y = df[['temperature', 'humidity', 'precipitation']]
    return train_test_split(X, y, test_size=0.2, random_state=42)

# Create a function to train the model
def train_model(X_train, y_train):
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

# Create a function to evaluate the model
def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    return mse

# Create a function to predict future weather conditions
def predict_future_weather(model, num_days=7):
    today = datetime.now()
    future_dates = [today + timedelta(days=i) for i in range(1, num_days + 1)]
    future_days_of_year = [date.timetuple().tm_yday for date in future_dates]
    future_X = pd.DataFrame({'day_of_year': future_days_of_year})
    future_predictions = model.predict(future_X)

    predictions_df = pd.DataFrame(future_predictions, columns=['temperature', 'humidity', 'precipitation'])
    predictions_df['date'] = future_dates
    predictions_df = predictions_df[['date', 'temperature', 'humidity', 'precipitation']]
    return predictions_df

# Main script execution
if __name__ == '__main__':
    # 1. Generate synthetic data
    weather_data = generate_synthetic_data()

    # 2. Prepare the data
    X_train, X_test, y_train, y_test = prepare_data(weather_data)

    # 3. Train the model
    model = train_model(X_train, y_train)

    # 4. Evaluate the model
    mse = evaluate_model(model, X_test, y_test)
    print(f"Mean Squared Error: {mse}")

    # 5. Predict future weather conditions
    future_weather = predict_future_weather(model)
    print("\nFuture Weather Forecast:")
    print(future_weather)