class MainWindow():  
    def __init__(self, connexion, batterie, couleur, pilotage, status):
        super().__init__()
        self.connexion = connexion
        self.batterie = batterie
        self.couleur = couleur
        self.pilotage = pilotage
        self.status = status


    def start(self):
        print("Starting the main window...")
    def stop(self):        
        print("Stopping the main window...")    

    def display_info(self): 
     print(f"Connection:{self.connexion}")
     print(f"Batterie:{self.batterie}%")
     print(f"Couleur:{self.couleur}")
     print(f"Pilotage:{self.pilotage}")
     print(f"Main window status: {self.status}")

     if __name__ == "__main__": 
      main_window = MainWindow("Connected", 100,"Red", "Manual", "Idle")
      main_window.start()
      main_window.display_info()
      main_window.stop()

   