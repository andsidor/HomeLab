# 🛠️ Email Alerts Setup - AWS Cost Monitoring

Dwa sposoby na ustawienie alertów o kosztach AWS:

---

## Opcja 1: AWS Budget Alert (REKOMENDOWANY - 3 minuty)

Najprostszy sposób - bez kodowania.

### Krok 1: Otwórz AWS Billing Console
```
https://console.aws.amazon.com/billing/home#/budgets
```

### Krok 2: Stwórz nowy Budget
1. Kliknij: "Create budget"
2. Wybierz: "Customized budgets"
3. Budgeted amount: `$10`
4. Period: "Monthly"
5. Click: "Next"

### Krok 3: Ustaw Alert
1. Alert threshold: "80% of budgeted amount" → $8
2. Email recipients: (twój email)
3. Click: "Create budget"

### Krok 4: Potwierdzenie
- AWS pošle ci email - kliknij link potwierdzenia
- Od teraz będziesz dostawać alerty gdy koszty > $8

**Efekt:** Email gdy koszty > $8/miesiąc ✅

---

## Opcja 2: Python Email Alert Script

Bardziej zaawansowany - codzienne raporty.

### Krok 1: Ustaw Gmail App Password

1. Otwórz: https://myaccount.google.com/apppasswords
2. Wybierz: "Mail" i "Windows Computer"
3. Google da ci 16-znakowe hasło - skopiuj je

### Krok 2: Konfiguracja zmiennych
```bash
# Stwórz plik: ~/.aws/email_config.env
export EMAIL_RECIPIENTS="twój-email@example.com"
export GMAIL_APP_PASSWORD="xxxx xxxx xxxx xxxx"
export COST_THRESHOLD="5"  # Alert jeśli koszt > $5/dzień
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
export SENDER_EMAIL="twój-email@gmail.com"
```

### Krok 3: Uruchom script
```bash
# Test (wysyła jeden email)
python3 scripts/cost_email_alert.py

# Zainstaluj w crontab (codziennie o 8 rano)
(crontab -l 2>/dev/null; echo "0 8 * * * source ~/.aws/email_config.env && python3 /path/to/scripts/cost_email_alert.py") | crontab -
```

### Krok 4: Potwierdzenie
- Sprawdź mailbox - powinna być wiadomość z raportem kosztów

**Efekt:** Codziennie o 8 rano raport kosztów + alert jeśli > $5 ✅

---

## Kubernetes CronJob Setup

Jeśli chcesz automated alerts w Kubernetesie:

### Krok 1: Stwórz Secret
```bash
kubectl create secret generic aws-email-config \
  --from-literal=email-recipients="twój-email@example.com" \
  --from-literal=gmail-app-password="xxxx xxxx xxxx xxxx" \
  --from-literal=sender-email="twój-email@gmail.com" \
  -n kube-system
```

### Krok 2: Deploy CronJob
```bash
kubectl apply -f k8s/backups/email-alert-cronjob.yaml
```

### Krok 3: Weryfikacja
```bash
# Sprawdzenie statusu
kubectl get cronjob -n kube-system

# Log ostatniego runu
kubectl logs -n kube-system -l cronjob=cost-email-alert --tail=20
```

---

## Troubleshooting

### Nie dostaję emaila
1. Sprawdź czy email jest potwierdzony w AWS Billing Alerts
2. Sprawdź Spam folder
3. Zweryfikuj Gmail App Password (`gmail_app_password` w env)
4. Sprawdź AWS IAM permissions: `ce:GetCostAndUsage`

### Script nie znajduje boto3
```bash
pip3 install boto3
```

### SMTP Connection Error
```bash
# Zweryfikuj Gmail App Password
# Upewnij się że 2FA jest włączony na Gmail
```

### Kubernetes CronJob nie uruchamia się
```bash
# Sprawdzenie zdarzeń
kubectl describe cronjob cost-email-alert -n kube-system

# Log pod'a
kubectl logs -n kube-system -l cronjob=cost-email-alert
```

---

## 📊 Rekomendacje

1. **Opcja 1 (AWS Budget):** ✅ ZACZNIJ TUTAJ
   - Szybkie, proste, darmowe
   - Nie wymaga konfiguracji

2. **Opcja 2 (Python Script):** 
   - Bardziej szczegółowe raporty
   - Wymaga konfiguracji Gmail
   - Idealnie dla automatyzacji

3. **Opcja 3 (Kubernetes CronJob):**
   - Dla tych co mają RKE2 cluster
   - Zintegrowani z infrastrukturą
   - Wymaga Secret w Kubernetesie

---

**Zaczynaj od Opcji 1 - to zajmie Ci 3 minuty! 🚀**
