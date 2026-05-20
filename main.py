from abc import ABC, abstractmethod


class ValidationStrategy(ABC):
    @abstractmethod
    def validate(self, category: str) -> bool:
        pass


class DefaultCategoryValidation(ValidationStrategy):
    ALLOWED = {"Food", "Utilities", "Rent", "Transport"}

    def validate(self, category: str) -> bool:
        return category is not None and category.strip() in self.ALLOWED


class Expense:
    def __init__(self, amount: float, category: str):
        self.amount = amount
        self.category = category

    def get_amount(self) -> float:
        return self.amount

    def get_category(self) -> str:
        return self.category


class ExpenseService:
    def __init__(self, validator: ValidationStrategy):
        self.expenses = []
        self.validator = validator

    def add_expense(self, expense: Expense):
        if expense is None:
            raise ValueError("Null expense context.")

        if (not self.validator.validate(expense.get_category())
                or expense.get_amount() <= 0):
            raise ValueError("Validation processing failure.")

        self.expenses.append(expense)

    def calculate_balance(self, initial: float) -> float:
        total_expenses = sum(expense.get_amount() for expense in self.expenses)
        return initial - total_expenses


# Example Usage
validator = DefaultCategoryValidation()
service = ExpenseService(validator)

service.add_expense(Expense(200, "Food"))
service.add_expense(Expense(100, "Transport"))

balance = service.calculate_balance(1000)
print("Remaining Balance:", balance)
