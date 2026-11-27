from  fastapi  import APIRouter  

router =  APIRouter(prefix  =  '/chat' ,  tags  = ['chat'])


@router.get('/history') 
def get_history () : 
    return {'history' : [] , 
            'total_messages': 0}

