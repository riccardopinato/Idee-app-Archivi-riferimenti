# Downloads-Butler — capability e priorita

Fonte canonica: `../REGISTRO_CAPABILITY.json`. Stati di audit, non certificazioni.

**Viste operative per questa app:** [Da valutare](Downloads-Butler/DA_VALUTARE.md) · [Già integrati](Downloads-Butler/GIA_INTEGRATI.md) · [Da verificare](Downloads-Butler/DA_VERIFICARE.md) · [Tabella CSV](Downloads-Butler/TABELLA.csv). Lo storico seguente conserva tutte le associazioni ma non è la coda di nuove implementazioni.

| ID | Capability | Priorita | Score | Facilita integrazione (%) | Descrizione breve | Kit tecnico | Stato nell'app | Prossimo gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [CAP-0083](../REGISTRO_CAPABILITY/CAP-0083.md) | Treemap interattiva dello spazio e selezione sicura | P2 | 87 | 76% | Usare visualizzazione a rettangoli proporzionali per mostrare cosa occupa lo storage senza cancellazioni implicite. | [Apri](../../13-KIT-INTEGRAZIONE/CAP-0083/README.md) | PROPOSTA | Omni #106: treemap read-only già integrata; solo delta residuo, non duplicarla. Scansione progressiva read-only, treemap per dimensione, selezione esplicita, conferma eliminazione o esportazione e rollback ove disponibile. Non replicare accesso MFT/NTFS nel sandbox Android. |

**Totale associazioni:** 1. Non modificare automaticamente la roadmap del prodotto.
