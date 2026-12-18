import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from service_factory import create_service_app
app=create_service_app("cart_items","Cart Service",5004,['user_id', 'menu_item_id', 'quantity'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5004,debug=False)
