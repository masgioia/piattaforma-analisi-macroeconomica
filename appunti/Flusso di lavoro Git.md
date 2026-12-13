| Fase | Locale (Codespaces) | Remoto (GitHub) |
|---|---|---|
| 1. Aggiornamento iniziale | `git switch main`<br>`git pull origin main` | Scarica le modifiche remote e aggiorna il `main` locale. |
| 2. Creazione branch | `git switch -c nome-feature` | — |
| 3. Sviluppo | Modifica dei file | — |
| 4. Preparazione commit | `git add -A` | — |
| 5. Registrazione modifiche | `git commit -m "descrizione"` | — |
| 6. Pubblicazione branch | `git push -u origin nome-feature` | Crea/aggiorna il branch remoto `nome-feature`. |
| 7. Pull Request | — | Apertura di una PR da `nome-feature` verso `main`. |
| 8. Integrazione | — | Merge della PR: le modifiche vengono integrate nel `main` remoto. |
| 9. Ritorno a main | `git switch main` | — |
| 10. Sincronizzazione finale | `git pull origin main` | Scarica le modifiche integrate e aggiorna il `main` locale. |
| 11. Pulizia facoltativa | `git branch -d nome-feature` | Il branch remoto può essere eliminato separatamente da GitHub. |

**Legenda**
- `git add` e `git commit`: operazioni esclusivamente locali.
- `git push`: trasferisce commit dal locale al remoto.
- Pull Request e Merge: operazioni effettuate su GitHub.
- `git pull`: trasferisce le modifiche dal remoto al locale (`fetch` + `merge`).

## Il parametro -u
Il parametro -u dice a Git:
«Ricorda che il branch remoto corrispondente al mio branch locale è questo».
Facciamo un esempio concreto.
Hai creato in locale il branch sviluppo-dashboard. Vuoi pubblicarlo su GitHub.
Esegui:
git push -u origin sviluppo-dashboard
Git compie due operazioni:
1. Pubblica sviluppo-dashboard su GitHub.
2. Memorizza che il branch locale sviluppo-dashboard è collegato al branch remoto origin/sviluppo-dashboard.
Perché è utile questo collegamento?
Immagina di non usare -u.
Ogni volta che vuoi pubblicare le modifiche, devi specificare:
git push origin sviluppo-dashboard
Con -u, invece, Git ha già memorizzato la destinazione. Puoi scrivere semplicemente:
git push
E per scaricare le modifiche:
git pull

## Perché origin main e origin/main rappresentano due cose diverse nella sintassi di Git.
1. origin e main separati
Nel comando:
git pull origin main


- origin identifica il repository remoto.
- main identifica il branch remoto da cui vuoi scaricare le modifiche.
Git riceve quindi due argomenti distinti: dove andare a cercare e quale branch prelevare.
2. origin/main uniti
origin/main identifica invece un remote-tracking branch, cioè il riferimento locale che rappresenta lo stato conosciuto del branch main su GitHub.

Non è il branch remoto in sé: è il riferimento che Git aggiorna quando comunica con il repository remoto.
