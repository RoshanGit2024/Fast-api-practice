from fastapi import FastAPI,HTTPException,Depends,APIRouter,Query
from database.connection import get_dbconnection
from services.blog_services import fetch_all_blogs

router = APIRouter(
    prefix='/blogs',
    tags=['Blogs']
)





@router.get('/get-all-blogs')
def get_all_blogs(conn = Depends(get_dbconnection),page:int = Query(1,ge=1),limit:int=Query(5,ge=0,le=100)):
    try:
        blogs = fetch_all_blogs(conn,page,limit)

        return {
            "message":"Success",
            "data":blogs
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
          status_code=500,
          detail="internal server error"
        )