# Autoclicker Veloce

Un semplice autoclicker scritto in Python che esegue click sinistri automatici e continui. Puoi avviare e interrompere i click con un tasto e chiudere il programma con un altro.

## Funzionalità

- **Avvio e pausa:** premi `F8` per attivare o disattivare i click.
- **Uscita rapida:** premi `F9` per terminare il programma.
- **Click sinistro continuo:** il programma utilizza il pulsante sinistro del mouse.
- **Thread separato:** i click vengono gestiti in un thread dedicato, mentre il programma resta in ascolto della tastiera.
- **Pausa tra i click configurabile:** l'intervallo è impostato a `0.005` secondi.

## Requisiti

- Python 3
- La libreria [`pynput`](https://pypi.org/project/pynput/)
- Un ambiente desktop in cui `pynput` possa rilevare tastiera e mouse. Potrebbero essere necessarie autorizzazioni specifiche in base al sistema operativo e alla configurazione grafica.

## Installazione

Clona il repository:

```bash
git clone https://github.com/USERNAME/NOME-REPOSITORY.git
cd NOME-REPOSITORY
```

Installa la dipendenza:

```bash
python3 -m pip install pynput
```

## Avvio

Esegui lo script:

```bash
python3 autoclicker.py
```

In alternativa, lo script include una direttiva `nix-shell`: con Nix installato e configurato puoi renderlo eseguibile e avviarlo direttamente:

```bash
chmod +x autoclicker.py
./autoclicker.py
```

> Se il file nel repository mantiene un nome diverso, sostituisci `autoclicker.py` nei comandi con il nome effettivo.

## Comandi

| Tasto | Azione |
|---|---|
| `F8` | Attiva o interrompe l'autoclicker |
| `F9` | Chiude il programma |

Quando avvii lo script, il terminale mostra le istruzioni. Lo stato dei click viene inoltre segnalato con un messaggio `ATTIVO` o `INATTIVO`.

## Configurazione

Puoi modificare l'intervallo tra i click cambiando la variabile `DELAY` all'inizio del file:

```python
DELAY = 0.005
```

Il valore è espresso in secondi. Un intervallo più basso richiede click più frequenti, ma la velocità effettiva dipende anche dal sistema operativo, dall'ambiente grafico e dall'applicazione in uso.

## Note

- I click vengono inviati nella posizione corrente del puntatore.
- L'autoclicker simula input del mouse e della tastiera: usalo soltanto in applicazioni e contesti in cui questo tipo di automazione è consentito.
- La compatibilità e le autorizzazioni necessarie possono variare tra Linux, macOS e Windows. La direttiva `nix-shell` presente nello script è pensata per ambienti che dispongono di Nix.

## Licenza

Aggiungi qui la licenza che intendi applicare al progetto (ad esempio MIT), dopo aver inserito nel repository il relativo file `LICENSE`.
