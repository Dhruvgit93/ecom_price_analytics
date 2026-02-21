# E-Commerce Price Analytics

A comprehensive price monitoring and analytics platform for e-commerce products. This application scrapes product prices from multiple marketplaces (Amazon, Meesho) and provides analytics, trends, and pricing insights through a web-based dashboard.

## Features

- **Multi-Platform Scraping**: Scrape product prices from Amazon and Meesho
- **Proxy Management**: Built-in proxy rotation to avoid IP blocks
- **Database Integration**: Store and retrieve product data and price history
- **Background Jobs**: Asynchronous task processing with worker system
- **REST API**: RESTful APIs for accessing price data and analytics
- **Web Dashboard**: Interactive dashboard for viewing pricing trends and insights
- **Job Management**: Track and manage scraping jobs

## Project Structure

```
ecom_price_analytics/
├── app/                          # Main application package
│   ├── __init__.py
│   ├── database.py              # Database connection setup
│   ├── main.py                  # Application entry point
│   ├── models.py                # Pydantic models
│   ├── schema.py                # Database schemas
│   ├── api/
│   │   └── routes.py            # API endpoints
│   ├── core/
│   │   ├── config.py            # Configuration settings
│   │   └── proxy_manager.py     # Proxy rotation logic
│   ├── db/
│   │   ├── database.py          # Database ORM setup
│   │   └── models.py            # SQLAlchemy models
│   ├── scraper/
│   │   ├── base.py              # Base scraper class
│   │   ├── amazon.py            # Amazon scraper
│   │   └── meesho.py            # Meesho scraper
│   ├── services/
│   │   └── job_service.py       # Job management service
│   ├── workers/
│   │   ├── worker.py            # Worker implementation
│   │   └── task_consumer.py     # Task consumer
│   ├── static/
│   │   └── css/
│   │       └── style.css        # Dashboard styling
│   └── templates/
│       └── dashboard.html       # Web dashboard
├── run.py                        # Application runner
├── debug_meesho.py              # Debug script for Meesho
├── requirements.txt             # Python dependencies
└── README.md                     # This file
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ecom_price_analyics
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Update configuration in `app/core/config.py`:
- Database connection string
- Proxy settings
- Scraper parameters
- API settings

## Running the Application

Start the application:
```bash
python run.py
```

The application will start a web server and make the dashboard available at `http://localhost:8000`

## API Endpoints

Available endpoints are defined in `app/api/routes.py`. Common endpoints include:
- `GET /api/products` - List all products
- `POST /api/products` - Create new product monitoring
- `GET /api/prices` - Get price history
- `POST /api/jobs/scrape` - Start a scraping job
- `GET /api/jobs` - Get job status

## Running Background Workers

Start the task consumer for background job processing:
```bash
python -m app.workers.task_consumer
```

## Scraping

### Amazon Scraper
- Located in `app/scraper/amazon.py`
- Handles Amazon product price extraction

### Meesho Scraper
- Located in `app/scraper/meesho.py`
- Handles Meesho product price extraction

Debug specific scraper using:
```bash
python debug_meesho.py
```

## Database

The application uses SQLAlchemy ORM. Database models are defined in `app/db/models.py`. Initialize the database by running:
```bash
python -c "from app.db.database import Base; Base.metadata.create_all()"
```

## Proxy Management

Proxy rotation is handled by `app/core/proxy_manager.py` to prevent IP blocking during scraping operations.

## Development

For development and debugging:
- Check logs in the dashboard
- Use `debug_meesho.py` for testing Meesho scraper
- Adjust log levels in configuration

## License

[Your License Here]

## Contributing

[Contributing Guidelines]
