# Python HTTP Adapter Service

A Flask-based web service deployed on SAP BTP (Business Technology Platform) that provides both REST API endpoints and a web dashboard interface.

## 🚀 Features

- **REST API endpoints** for JSON responses
- **Web dashboard** with interactive UI
- **Health monitoring** endpoint
- **Performance testing** with big JSON payload
- **Smart content negotiation** (HTML/JSON based on client)

## 🌐 Live Deployment

- **Dashboard**: https://my-python-service-kind-bongo-gn.cfapps.eu10.hana.ondemand.com/
- **API**: https://my-python-service-kind-bongo-gn.cfapps.eu10.hana.ondemand.com/api
- **Health**: https://my-python-service-kind-bongo-gn.cfapps.eu10.hana.ondemand.com/health

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Smart endpoint (HTML for browsers, JSON for API clients) |
| `/api` | GET | Always returns JSON response |
| `/health` | GET | Service health check |
| `/bigjson` | GET | Performance test with large JSON payload |
| `/submit-form` | POST | Submit name/date form and make OAuth 2.0 OData API call |
| `/config` | GET | Show configuration status (OAuth/OData setup) |

## 🛠️ Local Development

### Prerequisites
- Python 3.11+
- Flask 2.3.3

### Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd http-adapter-test

# Install dependencies
pip install -r requirements.txt

# Run locally
python app.py
```

Visit http://localhost:8080 to access the dashboard.

## 🚀 SAP BTP Deployment

### Prerequisites
- Cloud Foundry CLI installed
- SAP BTP account with appropriate permissions

### Deploy
```bash
# Login to SAP BTP
cf login -a <your-api-endpoint>

# Target your space
cf target -o <your-org> -s <your-space>

# Deploy the application
cf push
```

## 📁 Project Structure

```
├── app.py              # Main Flask application
├── manifest.yml        # Cloud Foundry deployment config
├── requirements.txt    # Python dependencies
├── runtime.txt        # Python version specification
├── templates/         # HTML templates
│   └── index.html     # Web dashboard
└── static/           # Static files (CSS, JS, images)
```

## ⚙️ Configuration

The application uses environment variables for configuration:

- `PORT`: Server port (automatically set by Cloud Foundry)
- `PYTHONUNBUFFERED`: Enable real-time logging

## 🏥 Health Monitoring

The `/health` endpoint provides service status information and is configured for Cloud Foundry health checks in `manifest.yml`.

## 📊 Performance Testing

The `/bigjson` endpoint generates a large JSON payload (10,000 records) for testing:
- Memory usage
- Response times  
- Network throughput

## 🔧 Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: Bootstrap 5 + jQuery
- **Deployment**: SAP BTP Cloud Foundry
- **Monitoring**: Built-in health checks

## 📝 License

This project is for demonstration purposes.