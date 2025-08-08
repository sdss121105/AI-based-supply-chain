from fastapi import APIRouter
from app.schemas import SalesData, InventoryData
from app.database import sales_collection, inventory_collection

router = APIRouter()

@router.post("/sales/")
def add_sales(data: SalesData):
    sales_collection.insert_one(data.model_dump())
    return {"msg":"sales data inserted"}

@router.post("/inventory/")
def add_inventory(data: InventoryData):
    inventory_collection.insert_one(data.model_dump())
    return {"msg":"Inventory data inserted"}