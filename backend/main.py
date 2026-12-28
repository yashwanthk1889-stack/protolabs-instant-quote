
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pricing import calculate_price


app = FastAPI(
    title="Protolabs Instant Quote API",
    description="API for calculating CNC machining prices",
    version="1.0.0"
)


# Enable CORS for Angular frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Available materials
MATERIALS = {
    "aluminium-6061": {
        "name": "Aluminium 6061",
        "cost_per_cm3": 0.12
    },
    "stainless-304": {
        "name": "Stainless Steel 304",
        "cost_per_cm3": 0.30
    },
    "brass-c360": {
        "name": "Brass C360",
        "cost_per_cm3": 0.25
    },
    "pom": {
        "name": "POM (Delrin)",
        "cost_per_cm3": 0.06
    }
}


# Dimensions model
class Dimensions(BaseModel):
    length: float = Field(gt=0)
    width: float = Field(gt=0)
    height: float = Field(gt=0)


# Quote request model
class QuoteRequest(BaseModel):
    material: str
    quantity: int = Field(gt=0)
    dimensionsMm: Dimensions


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to Protolabs Instant Quote API"
    }


# Get available materials
@app.get("/materials")
def get_materials():
    return MATERIALS


# Generate quotation
@app.post("/quote")
def create_quote(request: QuoteRequest):

    # Validate material
    if request.material not in MATERIALS:
        raise HTTPException(
            status_code=400,
            detail="Unknown material selected"
        )

    dimensions = request.dimensionsMm

    # Validate dimensions
    if (
        dimensions.length > 400
        or dimensions.width > 400
        or dimensions.height > 150
    ):
        raise HTTPException(
            status_code=400,
            detail="Part dimensions exceed maximum allowed size"
        )

    # Calculate pricing
    prices = calculate_price(
        material=request.material,
        length=dimensions.length,
        width=dimensions.width,
        height=dimensions.height,
        quantity=request.quantity
    )

    return {
        "material": request.material,
        "quantity": request.quantity,
        "prices": prices
    }
