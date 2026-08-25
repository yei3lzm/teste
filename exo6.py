import tkinter as tk

# Créez une fenêtre avec :
# - Un titre "Gestion des salles"
# - Un label qui affiche "Salle B-107"
# - Un label qui affiche "Capacité : 30 places"
# - Un bouton "Quitter" qui ferme la fenêtre

app = tk.Tk()
app.title("Gestions des salles")
lable_salle = tk.Label(app, text = "Salle B-107")
lable_salle.pack()
lable_capacite = tk.Label(app, text = "Capacité : 30 places")
lable_capacite.pack()
lable_quit = tk.Button(app, text = "Quitter", command=app.quit)
lable_quit.pack()
app.mainloop()