from time import sleep


class User:
    def __init__(self,name,phone,age,seria):
        self.name=name
        self.phone=phone
        self.age=age
        self.seria=seria
        self.is_active=True
class Car:
    def __init__(self,model,brand,year,seria):
        self.model=model
        self.brand=brand
        self.year=year
        self.seria=seria
        self.is_active=True
class Order:
    def __init__(self,user_id,car_id,date_start,date_end):
        self.user_id=user_id
        self.car_id=car_id
        self.date_start=date_start
        self.date_end=date_end
        self.is_active=True

class Park:
    def __init__(self,title):
        self.title=title
        self.users=[]
        self.cars=[]
        self.orders=[]
    def add_car(self):
        model=input("model")
        brand=input("brand")
        year=input("year")
        seria=input("seria")
        addcar=Car(model,brand,year,seria)
        self.cars.append(addcar)
    def add_user(self):
        name=input("name")
        phone=input("phone")
        age=input("age")
        seria=input("seria")
        adduser=User(name,phone,age,seria)
        self.users.append(adduser)
    def rent_car(self):
        tanlang=input("car_seria")
        my_car=None
        T=False
        for i in self.cars:
            if i.is_active==True and i.seria==tanlang:
                my_car=i
                print(f"model:{i.model} brand:{i.brand} year:{i.year} seria:{i.seria}")
                T=True
        x=False
        user_seria=None
        if T:
            user=input("name")
            for j in  self.users:
                if j.is_active==True and j.name==user:
                    user_seria=j.seria
                    j.is_active=False
                    x=True
        else:
            print("bo'sh moshina yo'q")
        if x:
            user_id =user_seria
            car_id=my_car.seria
            date_start = input("date_start")
            date_end = input("date_end")
            addorder = Order(user_id,car_id,date_start, date_end)
            my_car.is_active=False
            self.orders.is_active = True
            self.orders.append(addorder)
        else:
            print("name topilmadi")
    def view_car(self):
        count=0
        for i in self.cars:
            count+=1
            print(f"{count} model:{i.model} brand:{i.brand} year:{i.year} seria:{i.seria} active:{i.is_active}")

    def view_user(self):
        count = 0
        for i in self.users:
            count += 1
            print(f"{count} name:{i.name} phone:{i.phone} age:{i.age} seria:{i.seria} active:{i.is_active}")
    def view_order(self):
        count=0
        for i in self.orders:
            count+=1
            print(f"{count} user_id{i.user_id} car_id:{i.car_id} date_start:{i.date_start} date_end:{i.date_end}")

p=Park("milliy")
def menejerpark(park:Park):
    while True:
        kod=input("1.add_car\n 2.adduser\n 3.rent_car\n 4.view_car\n 5.view_user\n 6.view_order\n 7.break")
        if kod=="1":
            park.add_car()
        elif kod=="2":
            park.add_user()
        elif kod=="3":
            park.rent_car()
        elif kod=="4":
            park.view_car()
        elif kod=="5":
            park.view_user()
        elif kod=="6":
            park.view_order()
        else:
            break
# menejerpark(p)