# AI-Powered NSE Financial Analysis Platform

## Project Overview

This project demonstrates a production-style AI-powered platform for analyzing National Stock Exchange (NSE) financial data. It focuses on clean architecture principles, integrating MLOps and DevOps practices to create a robust, scalable, and maintainable machine learning pipeline. The platform is designed to predict stock price movements, showcasing a practical application of AI in finance.

## Key Features

*   **Clean Architecture**: Modular design separating concerns for data ingestion, feature engineering, model training, and inference.
*   **MLOps Focus**: Automated data pipelines, model training, and deployment workflows.
*   **DevOps Integration**: Containerization with Docker, orchestration with Kubernetes, and continuous integration/continuous deployment (CI/CD) using GitHub Actions.
*   **Simple but Realistic ML Pipeline**: Utilizes historical NSE stock data to train a classification model for predicting next-day price movements.
*   **Scalable Inference API**: A Flask-based API for real-time predictions, exposed via a Kubernetes service.
*   **Monitoring**: Basic Prometheus metrics integration for the inference API.

## Architecture Diagram

(An architecture diagram would typically be embedded here, illustrating the flow from data sources to the deployed model and monitoring. For this README, a textual description will suffice.)

**High-Level Architecture:**

1.  **Data Ingestion**: Historical NSE stock data is fetched from Yahoo Finance.
2.  **Feature Engineering**: Raw data is transformed into features, including technical indicators like SMA and RSI.
3.  **Model Training**: A Random Forest Classifier is trained on the engineered features to predict stock price direction.
4.  **Model Inference**: A Flask API serves predictions, exposing a `/predict` endpoint and `/metrics` for monitoring.
5.  **Containerization**: The entire application is containerized using Docker.
6.  **Orchestration**: Kubernetes is used for deploying, scaling, and managing the containerized application.
7.  **CI/CD**: GitHub Actions automate testing, building Docker images, and potentially deploying to Kubernetes (in a full production setup).

## Project Structure

```
nse-financial-analysis/
├── .github/
│   └── workflows/
│       └── main.yml           # GitHub Actions CI/CD workflow
├── config/                    # Configuration files (e.g., environment variables)
├── data/                      # Raw and processed data
├── docs/                      # Project documentation
├── infrastructure/
│   ├── kubernetes/            # Kubernetes deployment manifests
│   │   └── deployment.yaml
│   └── ci-cd/                 # CI/CD related scripts/configs
├── models/                    # Trained machine learning models
├── notebooks/                 # Jupyter notebooks for experimentation and analysis
├── src/
│   ├── data_ingestion/        # Scripts for data collection
│   │   └── ingest.py
│   ├── feature_engineering/   # Scripts for feature creation
│   │   └── features.py
│   ├── model_inference/       # Flask API for model serving
│   │   └── app.py
│   ├── model_training/        # Scripts for model training
│   │   └── train.py
│   └── utils/                 # Utility functions and tests
│       └── test_pipeline.py
├── Dockerfile                 # Dockerfile for containerizing the application
├── requirements.txt           # Python dependencies
└── README.md                  # Project README (this file)
```

## Technologies Used

*   **Python**: Core programming language.
*   **Pandas, NumPy, Scikit-learn**: Data manipulation and machine learning.
*   **yfinance**: For fetching historical stock data.
*   **Flask, Gunicorn**: For building and serving the prediction API.
*   **Docker**: Containerization.
*   **Kubernetes**: Container orchestration.
*   **GitHub Actions**: CI/CD pipeline.
*   **Prometheus**: Monitoring (basic integration).

## Setup and Local Development

### Prerequisites

*   Docker
*   Kubernetes (Minikube or Docker Desktop Kubernetes for local testing)
*   Python 3.8+
*   pip

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/nse-financial-analysis.git
    cd nse-financial-analysis
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

### Running the ML Pipeline Locally

1.  **Ingest Data:**
    ```bash
    python src/data_ingestion/ingest.py
    ```

2.  **Engineer Features:**
    ```bash
    python src/feature_engineering/features.py
    ```

3.  **Train Model:**
    ```bash
    python src/model_training/train.py
    ```

### Running the Inference API Locally

1.  Ensure the model `models/stock_model.pkl` exists (by running the training pipeline above).
2.  Start the Flask application:
    ```bash
    python src/model_inference/app.py
    ```
    The API will be available at `http://127.0.0.1:5000`.

### Testing the API

You can send a POST request to the `/predict` endpoint with sample data. Example using `curl`:

```bash
curl -X POST -H "Content-Type: application/json" -d @sample_data.json http://127.0.0.1:5000/predict
```

(You would create a `sample_data.json` file with appropriate stock data for prediction.)

## Docker and Kubernetes Deployment

### Building the Docker Image

```bash
docker build -t nse-analysis-platform:latest .
```

### Deploying to Kubernetes (Local Minikube Example)

1.  **Start Minikube:**
    ```bash
    minikube start
    ```

2.  **Load Docker image into Minikube's Docker daemon:**
    ```bash
    eval $(minikube docker-env)
    docker build -t nse-analysis-platform:latest .
    ```

3.  **Apply Kubernetes manifests:**
    ```bash
    kubectl apply -f infrastructure/kubernetes/deployment.yaml
    ```

4.  **Check deployment status:**
    ```bash
    kubectl get pods
    kubectl get services
    ```

5.  **Access the service:**
    ```bash
    minikube service nse-analysis-service
    ```
    This will open the service in your browser.

## CI/CD with GitHub Actions

The `.github/workflows/main.yml` file defines the CI/CD pipeline:

*   **`test` job**: Runs `pytest` to ensure code quality and functionality on every push and pull request to `main`.
*   **`build-and-push` job**: Builds the Docker image. In a production setup, this job would also push the image to a container registry (e.g., Docker Hub, Google Container Registry, AWS ECR) and trigger a Kubernetes deployment.

## Future Enhancements

*   **Advanced ML Models**: Explore LSTM, Transformers, or other deep learning models for time series prediction.
*   **Real-time Data Streaming**: Integrate with Kafka or other streaming platforms for real-time data ingestion.
*   **Model Registry**: Implement MLflow or similar for model versioning and management.
*   **Advanced Monitoring**: Integrate with Grafana for comprehensive dashboards and alerts.
*   **Automated Retraining**: Set up scheduled retraining jobs for models.
*   **Hyperparameter Tuning**: Implement automated hyperparameter optimization.
*   **Scalable Data Storage**: Use a data lake (e.g., S3) or a time-series database.
*   **API Gateway**: Implement an API Gateway for robust API management and security.
*   **Authentication/Authorization**: Secure the prediction API.

## Contributing

Contributions are welcome! Please fork the repository and submit pull requests.

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.

## Contact

For any questions or feedback, please open an issue in this repository.

---

**Author**: Manus AI
