class Company:
    class Employee:
        def __init__(self, employee_name: str, role: str) -> None:
            self.employee_name: str = employee_name
            self.role: str = role

        def show_info(self) -> str:
            return f"{self.employee_name} {self.role}"

    def __init__(self, company_name: str) -> None:
        self.company_name: str = company_name
        self.employees: list[Company.Employee] = []

    def add_employee(self, name: str, role: str) -> None:
        new_employee: Company.Employee = self.Employee(name, role)
        self.employees.append(new_employee)

    def list_employee(self) -> list[str]:
        return [employee.show_info() for employee in self.employees]


def main() -> None:
    company1: Company = Company("Krusty Krab")

    company1.add_employee("Eugene", "Manager")
    company1.add_employee("Spongebob", "Cook")
    company1.add_employee("Squidward", "Cashier")

    for employee in company1.list_employee():
        print(employee)


if __name__ == "__main__":
    main()