from abc import ABC, abstractmethod

class RestaurantEmployee(ABC):
    @abstractmethod
    def wash_dishes(self):
        pass

    @abstractmethod
    def serve_customers(self):
        pass

    @abstractmethod
    def cook_food(self):
        pass

class Waiter(RestaurantEmployee):
    def wash_dishes(self):
        # Not the waiter’s responsibility
        raise NotImplementedError("Waiter does not wash dishes")

    def serve_customers(self):
        print("Serving customers")

    def cook_food(self):
        # Not the waiter’s responsibility
        raise NotImplementedError("Waiter does not cook food")

class Chef(RestaurantEmployee):
    def wash_dishes(self):
        # Not the chef’s responsibility
        raise NotImplementedError("Chef does not wash dishes")

    def serve_customers(self):
        # Not the chef’s responsibility
        raise NotImplementedError("Chef does not serve customers")

    def cook_food(self):
        print("Cooking food")

# Usage
waiter = Waiter()
waiter.serve_customers()
# waiter.cook_food()  # Raises NotImplementedError


# Waiter and Chef must implement (or stub out) methods they don’t need.

# Violates ISP: classes depend on methods they do not use.