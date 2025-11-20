import sqlite3
import os
import smtplib
from email.mime.text import MIMEText

# Variáveis de ambiente para email
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

# Criar banco SQLite temporário
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE controle (id INTEGER PRIMARY KEY AUTOINCREMENT, valor TEXT)")
cur.execute("INSERT INTO controle (valor) VALUES ('Teste1')")
cur.execute("INSERT INTO controle (valor) VALUES ('Teste2')")
conn.commit()

# Obter último ID (simulando a sequência Oracle)
cur.execute("SELECT MAX(id) FROM controle")
ultimo_id = cur.fetchone()[0]

print(f"Último ID obtido: {ultimo_id}")

# Enviar e-mail (se variáveis configuradas)
if EMAIL_USER and EMAIL_PASS:
    msg = MIMEText(f"Último ID obtido: {ultimo_id}")
    msg["Subject"] = "Relatório de sequência simulada"
    msg["From"] = EMAIL_USER
    msg["To"] = "franciscofabion@gmail.com"

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(EMAIL_USER, EMAIL_PASS)
        smtp.send_message(msg)
        print("E-mail enviado com sucesso")
else:
    print("Email não enviado. Configure EMAIL_USER e EMAIL_PASS como variáveis de ambiente.")

