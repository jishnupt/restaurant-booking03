from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('homepage',homepage,name='home'),
    path('customer_register',customer_register,name='customer_reg'),
    path('admin_register',admin_register,name='admin_reg'),
    path('login_page',login_page,name='login'),
    path('customer_dashbord',customer_dashbord),
    path('admin_dashbord',admin_dashbord,name='admin_dashbord'),
    path('error',error),
    path('AddRestau',AddRestau,name='addrestau'),
    path('logoutpage',logoutpage,name='logout'),
    path('view_restau/<int:rid>',view_restau,name='view_restau'),
    path('Add_menu',Add_menu,name='Add_menu'),
    path('Booking_now/<int:pid>',Booking_now,name='Booking'),
    path('all_bookings/<int:cid>',all_bookings,name='allbookings'),
    path('acceptbooking/<int:bid>',acceptbooking,name='acceptbooking'),
    path('rejectbooking/<int:bid>',rejectbooking,name='rejectbooking'),
    path('edit_restau/<int:rid>',edit_restau,name='edit_restau'),
    path('my_bookings',my_bookings,name='my_bookings')

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)