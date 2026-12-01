class Sim:
    def __init__(self,name: str, num: str):
        self.name: str = name
        self.num: str = num


class Smartphone:
    class Battery:
        def check_battery(self,life: int)-> int:
            if life <= 0:
                raise ValueError("Battery life cannot be zero or negative")
            return life

        def __init__(self,life: int):
            self.life: int = self.check_battery(life)

        def show_life(self)-> int:
            return self.life

    def __init__(self,model: str, life: int):
        self.model:str = model
        self.battery = self.Battery(life)
        self.sim: list[Sim] = []

    def add_sim(self, sim: Sim) -> None:
        if self.sim:
            raise ValueError("The existing SIM must be removed first")
        self.sim.append(sim)

    def remove_sim(self) -> None:
        if self.sim:
            self.sim.clear()
        else:
            print("There is no SIM")

    def show_info(self) -> list[str]:
        if self.sim:
            return [f"{self.model} | Battery: {self.battery.show_life()} | SIM: {sim.name} ({sim.num})" for sim in self.sim]
        else:
            return [f"{self.model} | Battery: {self.battery.show_life()} | SIM: No SIM"]
            


def main():
    smartphone: Smartphone = Smartphone("Pixel 9", 5000)
    print(smartphone.show_info())
    sim: Sim = Sim("Grameenphone","01712943361")
    smartphone.add_sim(sim)
    print(smartphone.show_info())
    smartphone.add_sim(sim)
    smartphone.remove_sim()
    smartphone.add_sim(sim)
    print(smartphone.show_info())
    

if __name__ == '__main__':
    main()
