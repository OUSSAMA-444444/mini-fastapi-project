from  fastapi  import APIRouter   ,  HTTPException ,  status , Query  ,  Path ,  Body  
from app.api.schemas  import  ChatRequest
available_messages = [1, 2, 3]

router =  APIRouter(prefix  =  '/chat' ,  tags  = ['chat'])


@router.get('/history') 
def get_history () : 
    return {'history' : [] , 
            'total_messages': 0}


@router.post('/message') 
def send_message(request: ChatRequest): 
    return  {
    "status": "success",
    "received_message": request.message
}

@router.get('/search') 
def  search_messages(keyword:str = Query(min_length=1 ,  max_length= 100 )) :  
    return  {
    "status": "success",
    "keyword":  keyword  
}


@router.get('/history/{message_id}')
def get_message(message_id:int =  Path(gt=0)) :  
    if message_id  not in  available_messages  :  
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND, 
            detail=  "Message not found"
        )
    return{
        "status": "success",
        "message_id": message_id
    }


@router.post('/preview') 
def  preview_message(message:str =  Body(min_length= 1  ,  max_length= 500  , embed=True  )):  
    return  {
    "status": "success",
    "preview": message 
}