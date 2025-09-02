from abc import ABC, abstractmethod

# Interfaces should be such, that client should not implement unnecessary functions they do not need 

class DishWasher(ABC):
    @abstractmethod
    def wash_dishes(self):
        pass

class CustomerServer(ABC):
    @abstractmethod
    def serve_customers(self):
        pass

class Cook(ABC):
    @abstractmethod
    def cook_food(self):
        pass

class Waiter(CustomerServer):
    def serve_customers(self):
        print("Waiter: Serving customers")

class Dishwasher(DishWasher):
    def wash_dishes(self):
        print("Dishwasher: Washing dishes")

class Chef(Cook):
    def cook_food(self):
        print("Chef: Cooking food")

# Usage
waiter = Waiter()
waiter.serve_customers()

dishwasher = Dishwasher()
dishwasher.wash_dishes()

chef = Chef()
chef.cook_food()
