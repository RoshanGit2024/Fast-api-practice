from fastapi import APIRouter,HTTPException,Depends
from services.customer_services import fetch_all_cust
from database.connection import get_dbconnection

router = APIRouter(
    prefix="/customers",
    tags=["customers"]
)


@router.get('/get/{cust_uuid}')
def fetch_customers(cust_uuid:str,conn = Depends(get_dbconnection)):
    try:
        customer = fetch_all_cust(cust_uuid,conn)
        if not customer:
            return HTTPException(status_code=404,detail="customer not found")
        return {
          "message":"success",
          "result":customer
          }
    except HTTPException:
        raise

    except Exception as e:
        print(f"Something went wrong {e}")

        raise HTTPException(
            status_code=500,
            detail="Internal server"
        )