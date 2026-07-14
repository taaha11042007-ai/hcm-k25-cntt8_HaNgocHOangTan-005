class Booking:
    def __ịnit__(
        self,
        id,
        customer_name,
        room_number,
        room_price,
        nights,
        service_fee,
        discount, 

        
    ):
        self.id=id
        self.customer_name=customer_name
        self.room_number=room_number
        self.room_price=room_price
        self.nights=nights
        self.service_fee=service_fee,
        self.discount=discount
        
        self.total_rent = 0
        self.rent_type=""
        
        self.caculate_total_rent()
        self.classify_rentype()
        
    def caculate_total_rent(self):
         self.total_rent =(
            self.room_price+
             self.nights +
             self.service_fee - 
             self.discount
             
         )
class Booking:
    def __ịnit__(
        self,
        id,
        customer_name,
        room_number,
        room_price,
        nights,
        service_fee,
        discount, 

        
    ):
        self.id=id
        self.customer_name=customer_name
        self.room_number=room_number
        self.room_price=room_price
        self.nights=nights
        self.service_fee=service_fee,
        self.discount=discount
        
        self.total_rent = 0
        self.rent_type=""
        
        self.caculate_total_rent()
        self.classify_rentype()
        
    def caculate_total_rent(self):
         self.total_rent =(
            self.room_price+
             self.nights +
             self.service_fee - 
             self.discount
             )
         
    def classify_rentype(self):
        if    self.total_rent < 1000000 :
             self.rent_type="Tiet kiem"
        elif 1000000<=   self.total_rent <= 3000000 :
             self.rent_type="Tieu chuan"
        if   3000000<= self.total_rent <= 1000000 :
             self.rent_type="Cao Cap"
        else:
             self.rent_type="Vip"
             
             
class BookingManager:
    def __init__(self):
        self.bookings=[]           
             
             
    def find_room(self, room_id):
        for room in self.bookings:
            if room.id == room_id:
                return room
        return None
                 
             
    def price_input(self, message):
        while True:
            try: 
                price= int(input(message))
                if price:
                    break
                print("vui long nhap dung so tien")
            except ValueError:
                print("Vui long nhap tien so")
                
    def add__room(self) :
        while True:
            room_id = input("Vui long nhap id phong").strip
            if room_id == "":
                print("id ko dc de trong vui long nhap lai")
                continue
            if self.find_room(
            room_id):
                print("Phong dang bi trung xin vui long nhap lai")
                continue
            break
         
        while True:
            customer_name = input("Vui long nhap ten khach hang") .strip()  
            if customer_name:
                break
            print("Ten khach hang khong dc de trong vui long nhap lai")
             
        while True:     
            room_input = int(input("vui long nhap so phong") )   
            if  room_input:
                break
            print("so phong khong dc rong vui long nhap lai")     
             
            if  room_input > 0:
                return room_input
            print("So phong phai lon hon 0")
            
        while True:
            nights = input("NHap vao so dem thue")
            if  nights:
                break
            print("so phong khong dc rong")
             
             
            if  nights > 0:
                return nights
            print("So dem phai lon hon 0")
             
               
        while True:
            discount = input("NHap vao so  giam gia")
            if  discount:
                break
            print("so giam gia khong dc rong")
             
             
            if  nights > 0:
                return nights
            print("So giam gia phai  lon hon 0")
             
                
        new_room = Booking(
            room_id,
            customer_name ,
             room_input,
              nights,
              discount
        )
        self.bookings.apend(new_room)
        print("da them phong thanh cong")


    def show_room(self):
        if not self.bookings:
            print("Danh sach hien tai dang rong")
            return
        print("="*105)
        print(
            f'{"Ma dat phong":<10}'
            f'{"Ho ten":<20}'
            f'{"so phong":<10}'
            f'{"gia":<10}'
            f'{"so dem thue ":<10}'
            f'{"phi phuc vu":<10}'
            f'{"giam gia":<10}'
            f'{"tong tien thue":<10}'
            f'{"Phan loai tien thue":<10}'
        )
        print("="*105)
        for room in self.bookings:
              print(
            f'{room.id:<10}'
            f'{room.customer_name:<20}'
            f'{room.room_number:<10}'
            f'{room.room_price:<10}'
            f'{room.nights=:<10}'
            f'{room.service_fee:<10}'
            f'{room.discount:<10}'
            f'{room.total_rent:<10}'
            f'{room.rent_type:<10}'
        )
        
    def delete_room(self):
        room_id =  input("Nhap id cua phong").strip()
        room = self.delete_room(room_id)
        if not  room:
            print("phong ko dc de trong")
        user_choice = input("Ban co muon xoa phong nay ko (Y/N)")
        if user_choice.lower() =="y":
            self.bookings.remove( room )
        else: 
            print("Da huy xao thanh cong")
    def  search_room(self):
        keyword = input("moi nhap id so phong can tim ").lower
        found = False
        for room   in self.bookings:
            if keyword == room.id.lower() or room .name.lower():
                self.show_room()
                found = True
                
        if not found:
            print("ko co danh sach der hien thi")
            
booking = BookingManager()
menu= print("""
===========menu============
1. Hien thi danh sach
2. them phong
3. cap nhat phong    
4. xoa phong
5 . tim kiem
6. thoat          
 """)
while True:
    print(menu)
    try:
         choice = int(input("Nhap lua chon cua ban: "))
    except ValueError:
        print("xin moi nhap dung: ")

    match choice:
        case 1:
            booking.show_room()
        case 2:
            booking.add__room
        case 4:
            booking.delete_room()
        case 5:
            booking.search_room()
        case 6:
            break