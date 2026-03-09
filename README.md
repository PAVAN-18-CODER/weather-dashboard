# weather-dashboard

A Flask web application with REST API endpoints.

## Description

weather-dashboard is a web application built with Flask that provides a simple REST API with health checks and data echo functionality.

## Features

- Home endpoint with welcome message
- Health check endpoint for monitoring
- Echo endpoint for testing POST requests
- Error handling for 404 and 500 errors
- JSON response format

## Technologies

- Python 3.12
- Flask 3.0+
- pytest for testing

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Pavan Kumar/weather-dashboard.git
cd weather-dashboard
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python src/weather-dashboard/main.py
```

The server will start on `http://localhost:5000`

### API Endpoints

- `GET /` - Home endpoint
- `GET /api/health` - Health check
- `POST /api/echo` - Echo posted JSON data

### Example Request

```bash
curl -X POST http://localhost:5000/api/echo \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, World!"}'
```

## Testing

Run tests with pytest:
```bash
pytest tests/
```

## License

MIT

## Author

Pavan Kumar (pavankumarsompeta4@gmail.com)