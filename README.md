# Smart Traffic Light Control

Eine interaktive Simulation einer automatisierten
Ampelsteuerung mit Python und Streamlit.

## Projektziel

Simulation einer zeitgesteuerten Ampelanlage
mithilfe eines endlichen Zustandsautomaten (FSM).

## Funktionen

- Automatische Ampelsteuerung
- Echtzeit-Countdown
- Start-, Pause- und Reset-Funktion
- Visualisierung der Ampelsignale
- Schaltprotokoll mit Zeitstempeln
- Sechs automatisierte Unit-Tests

## Schaltzeiten

| Signal | Dauer |
|---|---:|
| Rot | 10 Sekunden |
| Rot-Gelb | 2 Sekunden |
| Grün | 8 Sekunden |
| Gelb | 3 Sekunden |

## Technologien

- Python
- Streamlit
- Finite State Machine (FSM)
- Unit Testing
- Git und GitHub

## Installation

```bash
pip install -r requirements.txt
```

## Anwendung starten

```bash
streamlit run app.py
```

## Tests ausführen

```bash
python -m unittest -v
```

## Hinweis

Dieses Projekt dient dem selbstständigen Lernen
im Bereich Mechatronik und Automatisierung.

Es handelt sich um eine Simulation und nicht
um eine reale Verkehrssteuerung.

## Autor

Mahmud Ibrahim

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)

## Online-Demo

[Streamlit-Anwendung öffnen](https://mahmud-smart-traffic.streamlit.app) (Kostenloser Dienst; die Anwendung kann bei Inaktivität pausieren.)
