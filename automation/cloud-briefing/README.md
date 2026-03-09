# Cloud Denni Briefing (GitHub Actions)

Tento balicek posila kazdy den rano e-mail s briefingem bez zapnuteho PC.

## Co to dela
- GitHub Actions spusti skript 1x denne
- Skript vygeneruje briefing pres OpenAI + web search
- Briefing se odesle na e-mail pres Gmail SMTP
- Kopie briefing.md se ulozi jako artifact behu

## Rychly setup (krok za krokem)
1. Nahraj tento repozitar na GitHub (private).
2. V GitHub repu otevri Settings -> Secrets and variables -> Actions.
3. Pridej tyto `Repository secrets`:
   - `OPENAI_API_KEY`
   - `SMTP_USER` = jakubmach.1986@gmail.com
   - `SMTP_TO` = jakubmach.1986@gmail.com
   - `SMTP_APP_PASSWORD` = Gmail app password
4. Otevri tab Actions a povol workflows (pokud se pta).
5. Spust jednou rucne workflow `Daily Geopolitical Briefing` pres `Run workflow`.
6. Zkontroluj doruceni e-mailu.

## Planovac
- Cron je nastaveny na `06:05 UTC` (ranni cas pro Europe/Budapest).
- Pokud chces jiny cas, uprav `.github/workflows/daily-geopolitical-briefing.yml`.

## Poznamka k bezpecnosti
- Nikdy neukladej hesla do souboru v repu.
- Vse jde jen do GitHub Secrets.
