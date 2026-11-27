import os
import random
from colorama import init, Fore, Style

# Initialisiert Colorama für farbigen Text in der Konsole
init()

# Definiert Farben für die Spieler
GRUEN = Fore.GREEN
ROT = Fore.RED
RESET = Style.RESET_ALL

class Wuerfel:
    def __init__(self):
        # Definition der möglichen Tetraeder-Darstellungen
        self.__tetraeder00 = ["   _   ", "  / \\  ", " /   \\ ", "/*___*\\", ]
        self.__tetraeder01 = ["   _   ", "  / \\  ", " /   \\ ", "/*____\\", ]
        self.__tetraeder02 = ["   _   ", "  / \\  ", " /   \\ ", "/____*\\", ]

        self.__tetraeder10 = ["   _   ", "  /*\\  ", " /   \\ ", "/*____\\", ]
        self.__tetraeder11 = ["   _   ", "  /*\\  ", " /   \\ ", "/_____\\", ]
        self.__tetraeder12 = ["   _   ", "  /*\\  ", " /   \\ ", "/____*\\", ]

    def wuerfeln(self):
        # Würfelt 4 Tetraeder und berechnet die Gesamtzahl
        a = random.randint(0, 1)
        b = random.randint(0, 1)
        c = random.randint(0, 1)
        d = random.randint(0, 1)
        wuerfelzahl = a + b + c + d
        return wuerfelzahl, [a, b, c, d]

    def __get_random_tetraeder(self, state):
        # Gibt eine zufällige Tetraeder-Darstellung basierend auf dem Zustand zurück
        if state == 0:
            choice = random.randint(0, 2)
            if choice == 0:
                return self.__tetraeder00
            elif choice == 1:
                return self.__tetraeder01
            elif choice == 2:
                return self.__tetraeder02
        else:
            choice = random.randint(0, 2)
            if choice == 0:
                return self.__tetraeder10
            elif choice == 1:
                return self.__tetraeder11
            elif choice == 2:
                return self.__tetraeder12

    def ausgabe_wuerfeln(self, tetraeder):
        # Gibt die gewürfelten Tetraeder aus
        a, b, c, d = tetraeder

        # Erzeuge die zufälligen Tetraeder
        tetraeder_a = self.__get_random_tetraeder(a)
        tetraeder_b = self.__get_random_tetraeder(b)
        tetraeder_c = self.__get_random_tetraeder(c)
        tetraeder_d = self.__get_random_tetraeder(d)

        # Drucke die Tetraeder Zeile für Zeile nebeneinander
        for i in range(4):
            print(tetraeder_a[i] + "   " + tetraeder_b[i] + "   " + tetraeder_c[i] + "   " + tetraeder_d[i])

class Spieler:
    def __init__(self, name, farbe):
        self.__name = name
        self.__farbe = farbe
        self.__spielstand = [None] + [0] * 7
        self.__spielpfad = [7] + [None] * 14 + [0]

    @property
    def name(self):
        return self.__name

    @property
    def farbe(self):
        return self.__farbe

    @property
    def spielstand(self):
        return self.__spielstand

    @property
    def spielpfad(self):
        return self.__spielpfad

    def waehle_figur(self):
        # Ermittelt die Figuren, die sich noch im Anfangsfeld befinden
        figuren_im_anfangsfeld = [i for i in range(1, 8) if self.__spielstand[i] != 15]

        while True:
            # Spieler wählt eine Figur oder setzt aus
            figur = input(f"Welche Figur möchtest du bewegen? ({figuren_im_anfangsfeld} oder 'x' zum Aussetzen) ")
            if figur == "x":
                return figur
            try:
                figur = int(figur)
                if 1 <= figur <= 7:
                    return figur
                else:
                    print("Ungültige Figur. Bitte wähle eine Zahl zwischen 1 und 7.")
            except ValueError:
                print("Ungültige Eingabe. Bitte wähle eine Zahl zwischen 1 und 7 oder 'x' zum Aussetzen.")

    def aktualisiere_spielstand(self):
        # Aktualisiert den Spielstand und den Spielpfad des Spielers
        for i in range(1, len(self.__spielstand)):
            if self.__spielstand[i] == 0:
                self.__spielpfad[0] = self.__spielstand.count(0)
            elif self.__spielstand[i] == 15:
                self.__spielpfad[15] = self.__spielstand.count(15)
            else:
                self.__spielpfad[self.__spielstand[i]] = i  # Speichert die Figurennummer (1-basiert) an der entsprechenden Position

class Spielfeld:
    def __init__(self):
        # Definition des Spielfelds mit den Spielregeln und dem aktuellen Spielstand
        self.__spielfeld_regeln = [
            [" ", "+", "-", "-", "-", "+", "-", "-", "-", "+", " ", " ", " ", " ", " ", " ", " ", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
            ["3", "|", " ", " ", " ", "|", " ", "*", " ", "|", f"{GRUEN}Z{RESET}", f"{GRUEN}:{RESET}", f"{GRUEN}0{RESET}", " ", f"{GRUEN}A{RESET}", f"{GRUEN}:{RESET}", f"{GRUEN}7{RESET}", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", "*", " ", "|"],
            [" ", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
            ["2", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", "*", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|"],
            [" ", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
            ["1", "|", " ", " ", " ", "|", " ", "*", " ", "|", f"{ROT}Z{RESET}", f"{ROT}:{RESET}", f"{ROT}0{RESET}", " ", f"{ROT}A{RESET}", f"{ROT}:{RESET}", f"{ROT}7{RESET}", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", "*", " ", "|"],
            [" ", "+", "-", "-", "-", "+", "-", "-", "-", "+", " ", " ", " ", " ", " ", " ", " ", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
            [" ", " ", " ", "a", " ", " ", " ", "b", " ", " ", " ", "c", " ", " ", " ", "d", " ", " ", " ", "e", " ", " ", " ", "f", " ", " ", " ", "g", " ", " ", " ", "h", " "]
        ]

        self.__spielfeld_spiel = [
            ["+", "-", "-", "-", "+", "-", "-", "-", "+", " ", " ", " ", " ", " ", " ", " ", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
            ["|", " ", " ", " ", "|", " ", "*", " ", "|", f"{GRUEN}Z", f":{RESET}", " ", " ", f"{GRUEN}A", f":{RESET}", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", "*", " ", "|"],
            ["+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
            ["|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", "*", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|"],
            ["+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
            ["|", " ", " ", " ", "|", " ", "*", " ", "|", f"{ROT}Z", f":{RESET}", " ", " ", f"{ROT}A", f":{RESET}", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", " ", " ", "|", " ", "*", " ", "|"],
            ["+", "-", "-", "-", "+", "-", "-", "-", "+", " ", " ", " ", " ", " ", " ", " ", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+", "-", "-", "-", "+"],
        ]

    def aktualisiere_spielfeld(self, spielpfad_s1, spielpfad_s2, spieler_dran):
        # Aktualisiert das Spielfeld basierend auf den Spielpfaden der Spieler
        spielfeld_kopie = [row.copy() for row in self.__spielfeld_spiel]

        koordinaten_s1 = [
            (1, 15), (1, 18), (1, 22), (1, 26), (1, 30), (3, 30), (3, 26), (3, 22),
            (3, 18), (3, 14), (3, 10), (3, 6), (3, 2), (1, 2), (1, 6), (1, 11)
        ]
        koordinaten_s2 = [
            (5, 15), (5, 18), (5, 22), (5, 26), (5, 30), (3, 30), (3, 26), (3, 22),
            (3, 18), (3, 14), (3, 10), (3, 6), (3, 2), (5, 2), (5, 6), (5, 11)
        ]

        for i in range(16):
            if spielpfad_s1[i] is not None and spielpfad_s1[i] != "*":
                x, y = koordinaten_s1[i]
                spielfeld_kopie[x][y] = GRUEN + str(spielpfad_s1[i]) + RESET
            if spielpfad_s2[i] is not None and spielpfad_s2[i] != "*":
                x, y = koordinaten_s2[i]
                spielfeld_kopie[x][y] = ROT + str(spielpfad_s2[i]) + RESET
            if spielpfad_s1[8] in [1,2,3,4,5,6,7] or spielpfad_s2[8] in [1,2,3,4,5,6,7]:
                if spielpfad_s1[8] in [1,2,3,4,5,6,7]:
                    spielfeld_kopie[3][18] = GRUEN + str(spielpfad_s1[8]) + RESET
                elif spielpfad_s2[8] in [1,2,3,4,5,6,7]:
                    spielfeld_kopie[3][18]=ROT + str(spielpfad_s2[8]) + RESET

        return spielfeld_kopie

    def spielfeld_ausgeben_spielregeln(self):
        # Gibt das Spielfeld mit den Spielregeln aus
        for row in self.__spielfeld_regeln:
            print("".join(row))

    def spielfeld_ausgeben(self, spielpfad_s1, spielpfad_s2, spieler_dran):
        # Gibt das aktualisierte Spielfeld aus
        spielfeld_aktualisiert = self.aktualisiere_spielfeld(spielpfad_s1, spielpfad_s2, spieler_dran)
        for row in spielfeld_aktualisiert:
            print("".join(row))

class Spiel:
    def __init__(self):
        # Initialisiert das Spielfeld, den Würfel und die Spieler
        self.__spielfeld = Spielfeld()
        self.__wuerfel = Wuerfel()
        self.__spieler1 = None
        self.__spieler2 = None

    @property
    def spielfeld(self):
        return self.__spielfeld

    @property
    def wuerfel(self):
        return self.__wuerfel

    @property
    def spieler1(self):
        return self.__spieler1

    @property
    def spieler2(self):
        return self.__spieler2

    def clear_screen(self):
        # Löscht den Bildschirm
        os.system('cls' if os.name == 'nt' else 'clear')

    def begruessung_und_namenseingabe(self):
        # Begrüßt die Spieler und fragt nach den Namen der Spieler
        print(
            "\nHerzlich willkommen beim Königlichen Spiel von Ur! Das königliche Spiel von Ur ist ein uuuuuraltes Brettspiel, \n"
            "welches vor mindestens 4000 Jahren im Nahen Osten von den Sumerern in der Stadt Ur \ngespielt wurde. Die Legende sagt, dass bei diesem Spiel nicht nur Würfel, \n"
            "sondern auch Köpfe gerollt sind. Doch bevor Ihr euch aufs Schlachtfeld \n"
            "begebt, möchte ich euch zunächst die Spielregeln erläutern und erfahren \n"
            "wie viele mutige Kämpfer an dieser Schlacht beteiligt sind und wie die Helden heißen, \n"
            "damit wir sie später in Liedern besingen können.")
        self.clear_screen()
        while True:
            try:
                anzahl_spieler = int(input("Wie viele mutige Helden wagen denn heute den Kampf? "))
                if anzahl_spieler in [1, 2]:
                    break
                else:
                    print("Es können höchstens 2 mutige Helden in den Kampf ziehen!")
            except ValueError:
                print("Ungültige Eingabe. Bitte gib eine Zahl ein!")

        if anzahl_spieler == 1:
            sumerische_namen = ["Enki", "Inanna", "Utu", "Ninhursag", "Nanna", "Anu", "Enlil", "Dumuzi", "Geshtinanna",
                                "Nisaba"]
            spieler1_name = input("Und wie lautet des Helden Namen? ")
            spieler2_name = random.choice(sumerische_namen)
            input(
                f"Fein, fein {GRUEN}{spieler1_name}{RESET}, dein virtueller Gegner soll heut den wunderschönen sumerischen Namen {ROT}{spieler2_name}{RESET} tragen!")
            self.clear_screen()
            self.__spieler1 = Spieler(spieler1_name, GRUEN)
            self.__spieler2 = Spieler(spieler2_name, ROT)

        if anzahl_spieler == 2:
            spieler1_name = input("Und wie lautet des ersten Helden Namen? ")
            spieler2_name = input("Und wie lautet des zweiten Helden Namen? ")
            self.clear_screen()
            self.__spieler1 = Spieler(spieler1_name, GRUEN)
            self.__spieler2 = Spieler(spieler2_name, ROT)

        return anzahl_spieler

    def spielregeln(self):
        # Erläutert die Spielregeln
        def abfrage_bestaetigung(meldung):
            eingabe = input(meldung).lower()
            if eingabe == 'x':
                return False
            return True

        if not abfrage_bestaetigung("Drücke die ENTER-Taste, um die Spielregeln zu lesen, oder 'x' um zu überspringen.\n"):
            self.clear_screen()
            return

        self.__spielfeld.spielfeld_ausgeben_spielregeln()
        if not abfrage_bestaetigung(
                f"\nKommen wir also zu den Spielregeln.\nOben seht ihr ein Spielfeld mit 20 Spielfeldern. Jeder Spieler bekommt 7 Spielsteine, die im Anfangsfeld platziert werden.\n"
                f"Wieviele Spielfiguren ihr noch im Anfangsfeld habt, sieht {GRUEN}{self.__spieler1.name}{RESET} an Stelle 3d des Spielfelds und {ROT}{self.__spieler2.name}{RESET} an Stelle 1d des Spielfelds.\nDrücke ENTER um fortzufahren oder 'x' um zu überspringen.\n"):
            return
        self.clear_screen()

        self.__spielfeld.spielfeld_ausgeben_spielregeln()
        if not abfrage_bestaetigung(
                "\nZiel des Spiels ist es, als erster alle Spielfiguren zum Zielfeld zu bringen.\nWie viele Figuren ihr schon ins Zielfeld gebracht habt, erkennt ihr jeweils an den Stellen c3 und c1 des Spielfelds.\nDrücke ENTER um fortzufahren oder 'x' um zu überspringen.\n"):
            return
        self.clear_screen()

        if not abfrage_bestaetigung(
                "Das Spiel beginnt damit, dass ihr darum würfelt, wer anfangen darf.\nDabei würfelt ihr mit 4 sogenannten Tetraedern, das sind vierseitige Pyramiden.\n"
                "Diese Tetraeder haben an manchen ihrer Spitzen Markierungen.\nLandet euer Tetraeder so, dass eine Markierung oben liegt, zählt der Tetraeder eine eins.\n"
                "Wenn also 3 Tetraeder markierte Spitzen haben, dürft ihr 3 Felder gehen.\nProbieren wir es einfach mal aus.\nDrücke ENTER um fortzufahren oder 'x' um zu überspringen.\n"):
            return
        self.clear_screen()

        input(f"{GRUEN}{self.__spieler1.name}{RESET} drücke bitte einmal die ENTER Taste, um zu würfeln.\n")
        wuerfelzahl, tetraeder = self.__wuerfel.wuerfeln()
        self.__wuerfel.ausgabe_wuerfeln(tetraeder)
        if wuerfelzahl == 1:
            input(
                f"\nEs hat ein Tetraeder eine Markierung oben, du hast also eine 1 gewürfelt.\nIch denke das Prinzip ist klar. Drücke ENTER um fortzufahren.\n")
            self.clear_screen()
        else:
            input(
                f"\nEs haben {wuerfelzahl} Tetraeder eine Markierung oben, du hast also eine {wuerfelzahl} gewürfelt.\nIch denke das Prinzip ist klar. Drücke ENTER, um fortzufahren.\n")
            self.clear_screen()

        self.__spielfeld.spielfeld_ausgeben_spielregeln()
        if not abfrage_bestaetigung(
                f"\nUm von Anfangsfeld bis zum Ziel zu gelangen müsst ihr euch über das Spielfeld bewegen.\n"
                f"{GRUEN}{self.__spieler1.name}s{RESET} Pfad geht dabei von d3->h3->h2->a2->a3->c3.\n"
                f"{ROT}{self.__spieler2.name}s{RESET} Pfad geht von e1->h1->h2->a2->a1->c1.\n"
                "Einen Teil der Strecke (h2->a2) teilt ihr euch.\n"
                "Auf diesen Feldern könnt ihr die Steine eures Gegners schlagen - mit Ausnahme des Sternfelds e2!\n"
                "Zudem dürfen Spieler, die auf Sternfeldern landen, nochmal würfeln.\n"
                "Es besteht Zugzwang!\n"
                "Um eine Spielfigur ins Ziel zu bringen, muss genau die passende Punktzahl geworfen werden.\n"
                "Wer nicht mehr kann, drückt die X-Taste, um auszusetzen.\nDrücke ENTER, um fortzufahren oder 'x' um zu überspringen.\n"):
            return
        input(f"\nSoweit alles klar? Dann kann es ja losgehen!")
        self.clear_screen()

    def wuerfeln_wer_anfaengt(self, anzahl_spieler):
        # Ermittelt, welcher Spieler anfängt, indem beide Spieler würfeln
        spieler1_wuerfelzahl, spieler1_tetraeder = self.__wuerfel.wuerfeln()
        self.__wuerfel.ausgabe_wuerfeln(spieler1_tetraeder)
        input(f"{GRUEN}{self.__spieler1.name}{RESET} hat eine {spieler1_wuerfelzahl} gewürfelt.\n")

        if anzahl_spieler == 1:
            print(f"{ROT}{self.__spieler2.name}{RESET}  würfelt...")
            spieler2_wuerfelzahl, spieler2_tetraeder = self.__wuerfel.wuerfeln()
        else:
            input(f"{ROT}{self.__spieler2.name}{RESET}, drücke bitte einmal die ENTER Taste, um zu würfeln.\n")
            spieler2_wuerfelzahl, spieler2_tetraeder = self.__wuerfel.wuerfeln()

        self.__wuerfel.ausgabe_wuerfeln(spieler2_tetraeder)
        print(f"{ROT}{self.__spieler2.name}{RESET} hat eine {spieler2_wuerfelzahl} gewürfelt.\n")

        if spieler1_wuerfelzahl > spieler2_wuerfelzahl:
            input(f"{GRUEN}{self.__spieler1.name}{RESET} beginnt das Spiel!\n")
            return 1
        elif spieler1_wuerfelzahl < spieler2_wuerfelzahl:
            input(f"{ROT}{self.__spieler2.name}{RESET} beginnt das Spiel!\n")
            return 2
        else:
            input("Unentschieden! Es wird erneut gewürfelt.\n")
            return self.wuerfeln_wer_anfaengt(anzahl_spieler)

    def zug_moeglich_spieler(self, spielpfad, moegliches_feld, gegnerischer_spielpfad):
        # Überprüft, ob ein Zug möglich ist
        if moegliches_feld > 15:
            return False

        if moegliches_feld < 15 and spielpfad[moegliches_feld] in [1, 2, 3, 4, 5, 6, 7]:
            return False

        if moegliches_feld == 8 and gegnerischer_spielpfad[moegliches_feld] in [1, 2, 3, 4, 5, 6, 7]:
            return False

        return True

    def zug_ausfuehren(self, moegliches_feld, figur, spieler_dran):
        # Führt den Zug eines Spielers aus
        spieler = self.__spieler1 if spieler_dran == 1 else self.__spieler2
        gegner = self.__spieler2 if spieler_dran == 1 else self.__spieler1

        vorheriges_feld = spieler.spielstand[figur]

        if moegliches_feld == 15:
            spieler.spielpfad[15] += 1
            spieler.spielstand[figur] = 15
            spieler.spielpfad[vorheriges_feld] = None
        else:
            if moegliches_feld in [5, 6, 7, 9, 10, 11, 12] and gegner.spielpfad[moegliches_feld] is not None:
                gegnerische_figur = gegner.spielpfad[moegliches_feld]
                gegner.spielpfad[moegliches_feld] = None
                gegner.spielstand[gegnerische_figur] = 0

            spieler.spielpfad[moegliches_feld] = figur
            spieler.spielstand[figur] = moegliches_feld

            if vorheriges_feld in [4, 8, 14]:
                spieler.spielpfad[vorheriges_feld] = "*"
            else:
                spieler.spielpfad[vorheriges_feld] = None

        self.__spieler1.aktualisiere_spielstand()
        self.__spieler2.aktualisiere_spielstand()

        if moegliches_feld in [4, 8, 14]:
            return True
        return False

    def computer_waehlt_figur(self, spielpfad, spielstand, gegnerischer_spielpfad, wuerfelzahl):
        # Wählt eine Figur für den Computergegner basierend auf möglichen Zügen
        moegliche_zuege = []
        for i in range(1, 8):
            if spielstand[i] == 0:
                moegliches_feld = wuerfelzahl
            else:
                moegliches_feld = spielstand[i] + wuerfelzahl

            if self.zug_moeglich_spieler(spielpfad, moegliches_feld, gegnerischer_spielpfad):
                moegliche_zuege.append(i)

        if moegliche_zuege:
            return random.choice(moegliche_zuege)
        return "x"

    def spiel_schleife(self, anzahl_spieler):
        # Hauptspielschleife
        spieler_dran = self.wuerfeln_wer_anfaengt(anzahl_spieler)
        wuerfelzahl, tetraeder = self.__wuerfel.wuerfeln()

        while self.__spieler1.spielstand.count(15) < 7 and self.__spieler2.spielstand.count(15) < 7:
            self.clear_screen()
            self.__wuerfel.ausgabe_wuerfeln(tetraeder)
            print("\n")
            self.__spielfeld.spielfeld_ausgeben(self.__spieler1.spielpfad, self.__spieler2.spielpfad, spieler_dran)

            if spieler_dran == 1:
                print(f"\n{GRUEN}{self.__spieler1.name}{RESET} ist dran.")
            else:
                print(f"\n{ROT}{self.__spieler2.name}{RESET} ist dran.")

            if wuerfelzahl == 0:
                input("Gewürfelte Zahl ist 0, der Spieler setzt aus.")
                spieler_dran = (spieler_dran + 1) % 2
                wuerfelzahl, tetraeder = self.__wuerfel.wuerfeln()
                continue

            if spieler_dran == 1:
                figur = self.__spieler1.waehle_figur()
            else:
                if anzahl_spieler == 1:
                    figur = self.computer_waehlt_figur(self.__spieler2.spielpfad, self.__spieler2.spielstand,
                                                       self.__spieler1.spielpfad, wuerfelzahl)
                    input(f"{ROT}{self.__spieler2.name}{RESET} wählt Figur {figur}.")
                else:
                    figur = self.__spieler2.waehle_figur()

            if figur == "x":
                if not any(self.zug_moeglich_spieler(
                        self.__spieler2.spielpfad if spieler_dran == 2 else self.__spieler1.spielpfad,
                        self.__spieler2.spielstand[figur] + wuerfelzahl if spieler_dran == 2 else
                        self.__spieler1.spielstand[figur] + wuerfelzahl,
                        self.__spieler1.spielpfad if spieler_dran == 2 else self.__spieler2.spielpfad)
                           for figur in range(1, 8)):
                    input("Kein gültiger Zug möglich. Der nächste Spieler ist dran.")
                    spieler_dran = (spieler_dran + 1) % 2
                    wuerfelzahl, tetraeder = self.__wuerfel.wuerfeln()
                    continue

            if figur != "x":
                figur = int(figur)  # Sicherstellen, dass `figur` ein Integer ist
                vorheriges_feld = self.__spieler1.spielstand[figur] if spieler_dran == 1 else self.__spieler2.spielstand[
                    figur]
                if vorheriges_feld == 0:  # Die Figur ist im Anfangsfeld
                    moegliches_feld = wuerfelzahl
                else:
                    moegliches_feld = vorheriges_feld + wuerfelzahl

                if moegliches_feld == 15 or self.zug_moeglich_spieler(self.__spieler1.spielpfad if spieler_dran == 1 else self.__spieler2.spielpfad, moegliches_feld, self.__spieler2.spielpfad if spieler_dran == 1 else self.__spieler1.spielpfad):
                    zug_erfolgreich = self.zug_ausfuehren(moegliches_feld, figur, spieler_dran)
                    if zug_erfolgreich:
                        self.clear_screen()

                        self.__wuerfel.ausgabe_wuerfeln(tetraeder)
                        print("\n")
                        self.__spielfeld.spielfeld_ausgeben(self.__spieler1.spielpfad, self.__spieler2.spielpfad,
                                                          spieler_dran)
                        if spieler_dran==1:
                            input(f"\n{GRUEN}{self.__spieler1.name}{RESET}, du bist auf einem Sternenfeld gelandet und darfst nochmal.\n")
                        elif spieler_dran==2:
                            input(f"\n{ROT}{self.__spieler2.name}{RESET}, du bist auf einem Sternenfeld gelandet und darfst nochmal.\n")
                        continue
                    else:
                        spieler_dran = (spieler_dran + 1) % 2
                    wuerfelzahl, tetraeder = self.__wuerfel.wuerfeln()
                else:
                    input("Ungültiger Zug. Versuche es erneut.")

            # Überprüfen, ob einer der Spieler gewonnen hat
            if self.__spieler1.spielstand.count(15) == 7 or self.__spieler2.spielstand.count(15) == 7:
                break

        if self.__spieler1.spielstand.count(15) == 7:
            self.clear_screen()
            self.__wuerfel.ausgabe_wuerfeln(tetraeder)
            print("\n")
            self.__spielfeld.spielfeld_ausgeben(self.__spieler1.spielpfad, self.__spieler2.spielpfad, spieler_dran)

            print(f"\n{GRUEN}{self.__spieler1.name}{RESET} hat gewonnen! Herzlichen Glückwunsch!")
        else:
            self.clear_screen()
            self.__wuerfel.ausgabe_wuerfeln(tetraeder)
            print("\n")
            self.__spielfeld.spielfeld_ausgeben(self.__spieler1.spielpfad, self.__spieler2.spielpfad, spieler_dran)
            print(f"\n{ROT}{self.__spieler2.name}{RESET} hat gewonnen! Herzlichen Glückwunsch!")
        input("Drücke ENTER, um das Spiel zu beenden...")

    def main(self):
        # Hauptprogrammablauf
        anzahl_spieler = self.begruessung_und_namenseingabe()
        self.spielregeln()
        self.clear_screen()
        input(
            f"Gut, dann wollen wir mal schauen wer anfängt.\n{GRUEN}{self.__spieler1.name}{RESET}, drücke bitte einmal die ENTER Taste, um zu würfeln.\n")

        self.spiel_schleife(anzahl_spieler)

if __name__ == "__main__":
    # Startet das Spiel, wenn das Skript direkt ausgeführt wird
    spiel = Spiel()
    spiel.main()
