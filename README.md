<p align="center"><img src="https://raw.githubusercontent.com/mahmud-ibrahim-tech/mahmud-ibrahim-tech/main/docs/logo.webp" alt="Mahmud Ibrahim" width="72"></p>

# Smart Traffic Light Control

**Wie lässt sich eine feste Schaltfolge mit klaren Zuständen und Übergängen modellieren?**

Eine interaktive Lernsimulation für zeitgesteuerte Ablaufsteuerung mit einem endlichen Zustandsautomaten.

[**Interaktive Demo öffnen**](https://mahmud-smart-traffic.streamlit.app/) · [Tests & GitHub Actions](https://github.com/mahmud-ibrahim-tech/smart-traffic-light-control/actions) · [Technikportfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)

## Einblick in die Live-Demo

![Screenshot der tatsächlichen Lernsimulation](docs/preview.webp)

*Aufnahme der laufenden Lernanwendung im Dezember 2026, vor Aktualisierung des Logos. Alle Werte sind simuliert.*

[![Automatisierte Tests](https://github.com/mahmud-ibrahim-tech/smart-traffic-light-control/actions/workflows/portfolio-tests.yml/badge.svg)](https://github.com/mahmud-ibrahim-tech/smart-traffic-light-control/actions/workflows/portfolio-tests.yml)

## So funktioniert das Modell

```mermaid
stateDiagram-v2
  [*] --> Rot
  Rot --> RotGelb: 10 s
  RotGelb --> Gruen: 2 s
  Gruen --> Gelb: 8 s
  Gelb --> Rot: 3 s
```

*Vereinfachtes Funktionsmodell, keine industrielle Schaltungs- oder Sicherheitsdokumentation.*

## Selbst ausprobieren

Die Anlage starten, einen vollständigen Zyklus verfolgen und die Dauer jeder Phase mit der Tabelle vergleichen. Pause und Reset testen.

**Fragen zum Weiterlernen:** Warum ist ein Zustandsautomat übersichtlicher als eine lose Folge von Zeitverzögerungen? Was fehlt für eine echte Verkehrssteuerung?

---

## Technische Dokumentation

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

## Mahmud Ibrahim — Engineering Portfolio

[Interactive Mahmud Ibrahim portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/) · [LinkedIn](https://www.linkedin.com/in/mahmud-ibrahim-tech/)

Explore all five independent learning simulations and interactive challenges in one place.

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)

## Online-Demo

[Streamlit-Anwendung öffnen](https://mahmud-smart-traffic.streamlit.app) (Kostenloser Dienst; die Anwendung kann bei Inaktivität pausieren.)


## Herkunft, Rechte und Datenschutz

[Quellen- und Rechtehinweise](SOURCE_PROVENANCE.md) · [Drittanbieter-Lizenzen](THIRD_PARTY_NOTICES.md) · [Nutzungs- und Datenschutzhinweise](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html). Lernprojekt mit KI-Unterstützung; keine industrielle Zertifizierung oder geschäftliche Zugehörigkeit.
