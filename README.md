
# Protolabs Instant Quote Application

## Project Overview

A web-based instant quotation application for CNC machining. Users can select a material, enter part dimensions and order quantity, and receive estimated manufacturing prices for three delivery options.

This is an illustrative assignment application and is not an official Protolabs service.

## Features

- Material selection:
  - Aluminium 6061
  - Stainless Steel 304
  - Brass C360
  - POM (Delrin)
- Part dimension inputs in millimetres.
- Order quantity selection.
- Instant quotation calculation.
- Three delivery options:
  - Economy
  - Standard
  - Expedited
- Detailed cost breakdown.
- Input validation and error handling.
- Responsive Angular user interface.

## Technology Stack

### Backend
- Python
- FastAPI
- Pydantic
- Uvicorn

### Frontend
- Angular
- TypeScript
- HTML
- CSS
- HttpClient

## Project Structure

```text
protolabs-instant-quote/
│
├── backend/
│   ├── main.py
│   ├── pricing.py
│   └── requirements.txt
│
├── frontend/
│   └── protolabs-ui/
│       ├── src/
│       │   └── app/
│       │       ├── app.ts
│       │       ├── app.html
│       │       ├── app.css
│       │       └── app.config.ts
│       ├── package.json
│       └── angular.json
│
├── .gitignore
└── README.md
```

## Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Frontend Setup

Open another terminal and navigate to:

```bash
cd frontend/protolabs-ui
```

Install dependencies:

```bash
npm install
```

Start Angular:

```bash
ng serve
```

Frontend URL:

```text
http://localhost:4200
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /materials | Retrieve available materials |
| POST | /quote | Calculate manufacturing quotation |

## Sample API Request

```json
{
  "material": "aluminium-6061",
  "quantity": 25,
  "dimensionsMm": {
    "length": 50,
    "width": 40,
    "height": 20
  }
}
```

## Pricing Logic

The application calculates the quotation using:

- Part volume based on length × width × height.
- Material cost based on volume and material rate.
- Machining cost per part.
- Quantity-based discounts.
- Setup fee.
- Delivery speed multiplier.

### Delivery Options

| Delivery option | Estimated delivery |
|---|---:|
| Economy | 10 days |
| Standard | 5 days |
| Expedited | 2 days |

## Sample Quotation

For Aluminium 6061, dimensions 50 × 40 × 20 mm and quantity 25:

| Delivery option | Total price |
|---|---:|
| Economy | $304.20 |
| Standard | $338.00 |
| Expedited | $507.00 |

## Validation

- Material must be supported.
- Dimensions must be greater than zero.
- Length and width must not exceed 400 mm.
- Height must not exceed 150 mm.
- Quantity must be greater than zero.

## Future Improvements

- Database integration.
- User authentication.
- Quote history.
- Downloadable PDF quotations.
- Automated unit and integration tests.

## Disclaimer

This project was developed for demonstration and assignment purposes. It is not an official Protolabs quotation system.
