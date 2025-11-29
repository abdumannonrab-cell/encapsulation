from ssl import get_server_certificate


class  Student:
    def __init__(self,name, phone,seria_id,group_id):
        self.name=name
        self.phone=phone
        self.__seria_id=seria_id
        self.group_id=group_id

    def get_seria(self):
        return self.__seria_id

    def get_1(self,new_phone):
        if type(new_phone)==int:
            self.phone=new_phone
        else:
            print("butun son kiriting")

    def get_2(self,new_name):
        if type(new_name)==str:
            self.name=new_name
        else:
            print("ism kiriting")

    @property
    def get_seria2(self):
        return self.__seria_id

    @get_seria2.setter
    def set_seria(self,new_seria):
        pass







#
# class P(Student):
#     pass
#
# p1=P("name",245,245,52)
s1=Student("ali","235",356,563)
# print(s1.get_seria())


