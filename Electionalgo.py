class Pro:
    def __init__(self, id):
        self.id = id
        self.act = True


class GFG:
    def __init__(self):
        self.TotalProcess = 0
        self.process = []

    def initialiseGFG(self):
        print("No of processes 5")
        self.TotalProcess = 5
        self.process = [Pro(i) for i in range(self.TotalProcess)]

    def Election(self):
        # Fail the highest process
        max_index = self.FetchMaximum()
        print(f"Process no {self.process[max_index].id} fails")
        self.process[max_index].act = False

        print("Election Initiated by 2")
        initializedProcess = 2
        old = initializedProcess
        newer = (old + 1) % self.TotalProcess

        # Election message passing
        while True:
            if self.process[newer].act:
                print(f"Process {self.process[old].id} pass Election({self.process[old].id}) to {self.process[newer].id}")
                old = newer

            newer = (newer + 1) % self.TotalProcess

            if newer == initializedProcess:
                break

        # New coordinator
        max_index = self.FetchMaximum()
        print(f"Process {self.process[max_index].id} becomes coordinator")

        coord = self.process[max_index].id
        old = coord
        newer = (old + 1) % self.TotalProcess

        # Coordinator message passing
        while True:
            if self.process[newer].act:
                print(f"Process {self.process[old].id} pass Coordinator({coord}) message to process {self.process[newer].id}")
                old = newer

            newer = (newer + 1) % self.TotalProcess

            if newer == coord:
                print("End Of Election")
                break

    def FetchMaximum(self):
        maxId = -9999
        ind = 0

        for i in range(self.TotalProcess):
            if self.process[i].act and self.process[i].id > maxId:
                maxId = self.process[i].id
                ind = i

        return ind


def main():
    obj = GFG()
    obj.initialiseGFG()
    obj.Election()


if __name__ == "__main__":
    main()