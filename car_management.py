class Car:
    total_car = 0
    def __init__ (self , car_brand , car_model):
        self.__brand = car_brand
        self.__model = car_model
        Car.total_car+=1

    def car_details(self): # its connection - self , you must use it to acces something like below-brand and model.
        return f"{self.__brand}_{self.__model}"

    def getter(self):
        return self.__brand  + "!"
    
    def fuel_type(self):
        return "Petrol or Diesel"
    
    @staticmethod
    def car_description():
        return "This is a special Car It uses Petrol  It Can Provide You A High Mileage Also , Can Provide You Better Power Than Others. -Low Cost -Reliable -Easy To Use - Life Time Best Car."
    @property
    def model(self):
        return self.__model
    
class Battery:
    def battery_info(self,new_battery):
        self.new_battery = new_battery
        return f"Battery Statas = {self.new_battery}"

class Engine:
    def engine_info(self,new_engine):
        self.new_engine = new_engine
        return f"Engine Info = {self.new_engine}"



class ElectricCar(Car):
    def __init__( self, car_brand , car_model , car_battery_size ):
        self.battery_size = car_battery_size
        super().__init__(car_brand,car_model)

    def fuel_type(self):
        return "Electric Charge"

class ElectricCarNew(Car,Battery,Engine):
    def __init__(self,car_brand,car_model,new_battery,new_engine):
        super().__init__(car_brand,car_model)
        self.new_battery = new_battery
        self.new_engine = new_engine



# my_new_tesla = ElectricCarNew("Tesla","X","105kwh","Execellent")
# print(my_new_tesla.new_battery)
# print(my_new_tesla.battery_info("50%")) # inputed value as output!
# print(my_new_tesla.engine_info(my_new_tesla.new_engine)) #already given value as output!


# my_old_tesla = ElectricCar("Tesla","X","85kwh")
# print(my_old_tesla.model)

# safari = Car("Tata","Safari")
# print(safari.getter())
# print(Car.car_description())