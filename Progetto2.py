import numpy as np

# PARTE 1 – Variabili e Tipi di Dati

nome1 = "Mario"
cognome1 = "Rossi"
codice_fiscale1 = "RSSMRA80A01H501A"
eta1 = 45
peso1 = 78.5
analisi1 = ["emocromo", "glicemia", "colesterolo"]

nome2 = "Lucia"
cognome2 = "Bianchi"
codice_fiscale2 = "BNCLCU90B41H501B"
eta2 = 34
peso2 = 62.3
analisi2 = ["glicemia", "colesterolo", "trigliceridi"]

nome3 = "Andrea"
cognome3 = "Verdi"
codice_fiscale3 = "VRDNDR75C01H501C"
eta3 = 52
peso3 = 90.1
analisi3 = ["emocromo", "trigliceridi", "urea"]

print("=" * 50)
print("PARTE 1 – Variabili")
print("=" * 50)
print("Paziente 1:", nome1, cognome1, "- Eta:", eta1, "- Peso:", peso1)
print("Paziente 2:", nome2, cognome2, "- Eta:", eta2, "- Peso:", peso2)
print("Paziente 3:", nome3, cognome3, "- Eta:", eta3, "- Peso:", peso3)


# PARTE 2 – Classi e OOP

class Paziente:
    def __init__(self, nome, cognome, codice_fiscale, eta, peso, analisi_effettuate, risultati_analisi):
        self.nome = nome
        self.cognome = cognome
        self.codice_fiscale = codice_fiscale
        self.eta = eta
        self.peso = peso
        self.analisi_effettuate = analisi_effettuate
        self.risultati_analisi = np.array(risultati_analisi)

    def scheda_personale(self):
        return (
            "Nome: " + self.nome + " " + self.cognome +
            " | CF: " + self.codice_fiscale +
            " | Eta: " + str(self.eta) +
            " | Peso: " + str(self.peso) + " kg" +
            " | Analisi: " + str(self.analisi_effettuate)
        )

    def statistiche_analisi(self):
        print("  Media:             ", round(np.mean(self.risultati_analisi), 2))
        print("  Minimo:            ", np.min(self.risultati_analisi))
        print("  Massimo:           ", np.max(self.risultati_analisi))
        print("  Deviazione std:    ", round(np.std(self.risultati_analisi), 2))


class Medico:
    def __init__(self, nome, cognome, specializzazione):
        self.nome = nome
        self.cognome = cognome
        self.specializzazione = specializzazione

    def visita_paziente(self, paziente):
        print(
            "Dr. " + self.nome + " " + self.cognome +
            " (" + self.specializzazione + ")" +
            " sta visitando " + paziente.nome + " " + paziente.cognome
        )


class Analisi:
    def __init__(self, tipo, risultato):
        self.tipo = tipo
        self.risultato = risultato

    def valuta(self):
        soglie = {
            "glicemia":    (70, 100),
            "colesterolo": (0,  200),
            "trigliceridi":(0,  150),
            "emocromo":    (4,  10),
            "urea":        (10, 50),
        }
        if self.tipo in soglie:
            minimo, massimo = soglie[self.tipo]
            if minimo <= self.risultato <= massimo:
                print(self.tipo + ": " + str(self.risultato) + " -> NELLA NORMA")
            else:
                print(self.tipo + ": " + str(self.risultato) + " -> FUORI NORMA")
        else:
            print(self.tipo + ": " + str(self.risultato) + " -> soglia non definita")


# PARTE 3 – NumPy

valori_glicemia = np.array([88, 102, 75, 95, 110, 83, 91, 78, 120, 99])

print("\n" + "=" * 50)
print("PARTE 3 – NumPy su 10 pazienti")
print("=" * 50)
print("Valori glicemia:  ", valori_glicemia)
print("Media:            ", round(np.mean(valori_glicemia), 2))
print("Massimo:          ", np.max(valori_glicemia))
print("Minimo:           ", np.min(valori_glicemia))
print("Deviazione std:   ", round(np.std(valori_glicemia), 2))


# PARTE 5 – Main

print("\n" + "=" * 50)
print("PARTE 5 – Programma principale")
print("=" * 50)

# 3 medici
medico1 = Medico("Carlo", "Ferri", "Cardiologia")
medico2 = Medico("Anna", "Greco", "Endocrinologia")
medico3 = Medico("Luca", "Marino", "Medicina Generale")

# 5 pazienti
paziente1 = Paziente("Mario",   "Rossi",    "RSSMRA80A01", 45, 78.5, ["emocromo", "glicemia", "colesterolo"],   [88, 195, 6])
paziente2 = Paziente("Lucia",   "Bianchi",  "BNCLCU90B41", 34, 62.3, ["glicemia", "colesterolo", "trigliceridi"], [102, 210, 140])
paziente3 = Paziente("Andrea",  "Verdi",    "VRDNDR75C01", 52, 90.1, ["emocromo", "trigliceridi", "urea"],      [5, 180, 45])
paziente4 = Paziente("Sofia",   "Neri",     "NRIASF85D41", 38, 55.0, ["glicemia", "urea", "colesterolo"],       [75, 30, 175])
paziente5 = Paziente("Giorgio", "Conti",    "CNTGRG70E01", 60, 85.2, ["emocromo", "glicemia", "trigliceridi"], [3, 130, 200])

pazienti = [paziente1, paziente2, paziente3, paziente4, paziente5]
medici    = [medico1, medico2, medico3, medico1, medico2]

# Schede pazienti
print("\n--- Schede Pazienti ---")
for p in pazienti:
    print(p.scheda_personale())

# Visite
print("\n--- Visite ---")
for i in range(len(pazienti)):
    medici[i].visita_paziente(pazienti[i])

# Statistiche analisi
print("\n--- Statistiche Analisi ---")
for p in pazienti:
    print("\nPaziente: " + p.nome + " " + p.cognome)
    p.statistiche_analisi()

# Valutazione singole analisi
print("\n--- Valutazione Analisi ---")
analisi1 = Analisi("glicemia",    102)
analisi2 = Analisi("colesterolo", 210)
analisi3 = Analisi("trigliceridi", 130)
analisi1.valuta()
analisi2.valuta()
analisi3.valuta()