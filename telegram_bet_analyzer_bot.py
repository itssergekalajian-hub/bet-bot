[System.IO.File]::WriteAllText("C:\Users\PC\Desktop\bet-bot\telegram_bet_analyzer_bot.py", (Get-Clipboard -Raw), [System.Text.UTF8Encoding]::new($false))
cd C:\Users\PC\Desktop\bet-bot
git add telegram_bet_analyzer_bot.py
git commit -m "v48.2: fix PENDING publish loop"
git pull --rebase --autostash origin main
git push origin main