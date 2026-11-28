# 🔒 ROTACJA AWS CREDENTIALS - PILNIE!

## ⚠️ ALERT BEZPIECZEŃSTWA

Stare AWS credentials były widoczne w historii czatu i już zostały usunięte z AWS.

**Nowe credentials będą wygenerowane w kroku 4.**

## 🔐 JAK ROTOWAĆ (5 minut)

### Krok 1: Zaloguj się do AWS Console
```
https://console.aws.amazon.com
```

### Krok 2: Przejdź do IAM
```
https://console.aws.amazon.com/iam/
```

### Krok 3: Usuń stary klucz
1. Kliknij: Users (menu po lewej)
2. Kliknij: (twoja nazwa użytkownika)
3. Przejdź do: Security Credentials
4. Scroll do: Access Keys
5. Kliknij na stary klucz → Delete

### Krok 4: Stwórz nowy klucz
1. W sekcji Access Keys: "Create access key"
2. Wybierz: "Command Line Interface (CLI)"
3. Download CSV z nowymi credentials

### Krok 5: Zainstaluj nowe klucze
```bash
aws configure

# Następnie wpisz:
# AWS Access Key ID: (nowy Access Key)
# AWS Secret Access Key: (nowy Secret Key)
# Default region name: eu-north-1
# Default output format: json
```

### Krok 6: Zweryfikuj
```bash
aws sts get-caller-identity
```

## ✅ Gotowe!

Po rotacji możesz bezpiecznie używać AWS z nowego terminala.

---

**Wykonaj natychmiast! Każdy moment z widocznymi credentials to ryzyko bezpieczeństwa.**
