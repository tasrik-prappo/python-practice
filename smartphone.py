class Sim:
    def __init__(self, name, num):
        self.name = name
        self.num = num


class Smartphone:
    class Battery:
        def __init__(self, life):
            self.life = life

        def show_life(self):
            return self.life

    def __init__(self, model, life):
        self.model = model
        self.battery = self.Battery(life)
        self.sim = None

    def add_sim(self, sim):
        if self.sim:
            return False
        self.sim = sim
        return True

    def remove_sim(self):
        if self.sim:
            self.sim = None
            return True
        else:
            return False

    def show_info(self):
        if self.sim:
            return f"{self.model} | Battery: {self.battery.show_life()}mAh | SIM: {self.sim.name} ({self.sim.num})"
        else:
            return f"{self.model} | Battery: {self.battery.show_life()}mAh | SIM: No SIM"


def main():
    phone1 = Smartphone("Pixel 9", 5000)
    phone2 = Smartphone("Galaxy S24", 4000)
    sim = Sim("Grameenphone", "01712943361")
    print(phone1.show_info())
    if not phone1.remove_sim():
        print("Failed to remove SIM: No SIM currently in phone.")
    if phone1.add_sim(sim):
        print("SIM successfully added to Phone 1.")
    print(phone1.show_info())
    if not phone1.add_sim(sim):
        print("Failed to add SIM: Slot is already occupied.")
    if phone1.remove_sim():
        print("SIM removed from Phone 1.")
    if phone2.add_sim(sim):
        print("SIM successfully added to Phone 2.")
    print(phone1.show_info())
    print(phone2.show_info())


if __name__ == '__main__':
    main()