from django.urls import path
from . import views

urlpatterns = [
    path('place/<int:item_id>/', views.place_order, name='place_order'),
    path('history/', views.order_history, name='order_history'),
    path('pay/<int:order_id>/', views.mock_pay_order, name='pay_order'),
    path('assign/<int:order_id>/', views.assign_delivery, name='assign_delivery'),
    path('deliver/<int:order_id>/', views.mark_delivered, name='mark_delivered'),
    path('delivered/', views.delivered_orders, name='delivered_orders'),

    

]

