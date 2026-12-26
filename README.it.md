# Skin per Nikon D7500

[English](README.md) | **Italiano**

Una skin scura e minimale per i menu e la schermata di scatto della Nikon D7500. Stesse funzioni e stessi limiti Nikon, aspetto diverso.

**[Prova i menu nel browser](https://tzsquared.github.io/nikon-d7500-skin/)** (in inglese)

![Menu foto, schermata di scatto e impostazioni con la skin](images/it/hero.png)

> [!WARNING]
> **Non è mai stata provata su una fotocamera vera.** Tutte le immagini sono render al computer, non foto. Un firmware modificato può bloccare la macchina per sempre, e non si conosce un modo per recuperare una D7500 che non si accende più. Non provarla su una macchina che ti serve.

## Cerco qualcuno con una D7500 di scorta

La mia D7500 mi serve, quindi non posso provarla per primo. Se ne hai una che non usi più, e accetti che possa non riaccendersi, [compila la richiesta di prova](../../issues/new?template=test-request.yml) (in inglese) **prima** di installare qualsiasi cosa.

L'ordine conta:

1. **Prova di un colore.** Cambia un solo byte di dati: i nomi nei menu passano da bianco a giallo. Serve solo a sapere se la macchina lo accetta e si accende.
2. **Ritorno all'originale.** Controllare che la 1.12 ufficiale si possa reinstallare.
3. **La skin**, solo se i primi due passi sono riusciti.

![Prova di un colore: originale a sinistra, modificato a destra](images/it/one-colour.png)

## Come appare

![Prima e dopo](images/it/before-after.png)

![I sei menu principali](images/it/menus.png)

I render sono disegnati dai dati del firmware modificato (posizioni, colori, immagini, testi). La forma delle lettere viene da un carattere del Mac, quindi sulla macchina sarà diversa.

## Creare il file

Questo repo **non contiene il firmware Nikon**. Contiene solo le differenze, che funzionano soltanto insieme alla tua copia del file ufficiale.

1. Scarica il firmware C 1.12 dal [sito Nikon](https://downloadcenter.nikonimglib.com/) ed estrai `D7500_0112.bin`.
2. Lancia uno di questi comandi (Python 3, niente da installare):

```sh
python3 apply.py D7500_0112.bin one-colour un-colore.bin
python3 apply.py D7500_0112.bin skin-it skin.bin
```

Per la versione inglese usa `skin-en` al posto di `skin-it`. Lo script controlla sia il file di partenza sia il risultato, e non sovrascrive mai un file.

## Cosa si sa e cosa no

| | Stato |
| --- | --- |
| Ricostruire il file originale | Identico byte per byte, con tutti i codici di controllo noti ricalcolati da zero |
| File modificati | Due programmi indipendenti danno lo stesso file; i codici di controllo noti sono corretti |
| 12 byte dell'intestazione (0x14–0x1f) | Significato sconosciuto, ricopiati dall'originale |
| Una D7500 accetta un firmware modificato? | [Un proprietario riferisce di sì](https://github.com/Hiburger/d7500-fw-research), con modifiche diverse |
| Ritorno all'originale | Nessuno che io sappia l'ha provato |
| Questa skin su una macchina | **Mai provata** |

Limiti noti:

- **Italiano o inglese, uno per file.** Imposta la macchina sulla stessa lingua. Nelle altre lingue restano i nomi originali dei menu, che nei riquadri piccoli possono non starci, mentre i nomi dei modi e le etichette della schermata di scatto restano nella lingua del file, perché sono immagini.
- Il selettore su/giù scorre i riquadri in ordine di lettura.
- La schermata info dei filmati usa le stesse posizioni di quella foto e non è stata rifinita.
- Sottomenu, "Mio menu" e riproduzione mantengono la disposizione Nikon, con alcuni colori e icone nuovi.

Per modificare la skin e per i crediti vedi il [README in inglese](README.md#change-the-skin). La mappa degli indirizzi è in [docs/FIRMWARE-MAP.md](docs/FIRMWARE-MAP.md).

Codice con [licenza MIT](LICENSE), senza alcuna garanzia. Progetto non affiliato a Nikon né approvato da Nikon. Firmware, nomi e icone Nikon appartengono a Nikon.
