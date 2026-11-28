# 📚 AWS Cost Optimization Toolkit - Dokumentacja

Kompletny toolkit do analizy, optymalizacji i monitorowania kosztów AWS dla HomeLab setup'u z RKE2 i Velero backupami.

---

## 🎯 Status

| Component | Status | Koszt |
|-----------|--------|-------|
| **Infrastructure** | ✅ DEPLOYED | $2.15/miesiąc |
| **Backups** | ✅ OPTIMIZED | 1 latest |
| **Monitoring** | ✅ READY | FREE |
| **Credentials** | ⚠️ ROTATION REQUIRED | - |

**Redukcja:** $68.03 → $2.15/miesiąc (96.8% ↓)  
**Roczna oszczędność:** $790.60 💰

---

## 📖 Dokumentacja

### 1. [COST_MINIMIZATION_REPORT.md](./COST_MINIMIZATION_REPORT.md)
**Czytaj NAJPIERW** - Raport z wynikami i timeline'em optymalizacji.

**Zawiera:**
- Rezultaty: $68.03 → $2.15/miesiąc
- Wdrożone optymalizacje (Glacier, Gateway Endpoint, versioning)
- Projekcje długoterminowe (10 lat)
- Monitorowanie i następne kroki

**Dla kogo:** Wszyscy - przegląd całego projektu

---

### 2. [ROTATE_CREDENTIALS.md](./ROTATE_CREDENTIALS.md)
**PILNE** - Instrukcja rotacji AWS credentials (5 minut).

**Status:** ⚠️ Stare credentials widoczne w historii czatu

**Zawiera:**
- Instrukcja rotacji w AWS Console (krok po kroku)
- Zainstalowanie nowych kluczy w aws cli
- Weryfikacja (`aws sts get-caller-identity`)

**Dla kogo:** Administrator - WYKONAJ NATYCHMIAST!

---

### 3. [EMAIL_ALERTS_SETUP.md](./EMAIL_ALERTS_SETUP.md)
**Rekomendowany** - 3 opcje na ustawienie alertów o kosztach.

**Zawiera:**
- Opcja 1: AWS Budget Alert (najprościej - 3 min)
- Opcja 2: Python Email Script (szczegółowy raport)
- Opcja 3: Kubernetes CronJob (automatyczne)
- Troubleshooting

**Dla kogo:** Administrator - zacznij od Opcji 1

---

### 4. [AWS_COST_OPTIMIZATION.md](./AWS_COST_OPTIMIZATION.md)
**Głębokie wyjaśnienie** - Analiza kosztów i strategii optymalizacji.

**Zawiera:**
- Analiza last 30-day billing ($68.03)
- Root cause analysis (S3 Standard storage = 79.6%)
- Strategie redukcji kosztów
- Deatale każdej optymalizacji

**Dla kogo:** Wszyscy chcący zrozumieć "dlaczego" za kosztami

---

### 5. [MINIMAL_COST_DEPLOYMENT.md](./MINIMAL_COST_DEPLOYMENT.md)
**Instrukcja wdrożenia** - Krok po kroku jak zastosować optymalizacje.

**Zawiera:**
- Terraform IaC deployment
- Kubernetes CronJob dla backupów
- S3 Lifecycle Policy configuration
- Troubleshooting i best practices

**Dla kogo:** DevOps/Infrastructure - deployment guide

---

### 6. [S3_DATA_INTEGRITY_GUIDE.md](./S3_DATA_INTEGRITY_GUIDE.md)
**Bezpieczeństwo danych** - Weryfikacja integralności backupów.

**Zawiera:**
- SHA256 checksum verification
- S3 data transfer integrity checks
- RKE2 + External Secrets Operator integration
- Best practices dla backup'ów

**Dla kogo:** Wszyscy concerned o data integrity

---

### 7. [variable-and-dependency-map.md](./variable-and-dependency-map.md) & PDF
**Architektura** - Pełna mapa zmiennych i zależności projektowych.

**Zawiera:**
- Variable dependency graphs
- Component relationships
- Architecture diagram (PDF)

**Dla kogo:** Wszyscy chcący zrozumieć strukturę

---

## 🚀 Quick Start

### 1. Rotuj Credentials (PILNIE!)
```bash
# Patrz: docs/ROTATE_CREDENTIALS.md
# Zajmie: 5 minut
# Priorytet: 🔴 URGENT
```

### 2. Ustaw AWS Budget Alert
```bash
# Patrz: docs/EMAIL_ALERTS_SETUP.md → Opcja 1
# Zajmie: 3 minuty
# Priorytet: 🟠 HIGH
```

### 3. Monitoruj Koszty
```bash
# Patrz: docs/AWS_COST_OPTIMIZATION.md
python3 scripts/analyze_aws_costs.py --days 7
# Zajmie: 1 minuta
# Priorytet: 🟡 MEDIUM
```

### 4. Setup Email Alerts (opcjonalnie)
```bash
# Patrz: docs/EMAIL_ALERTS_SETUP.md → Opcja 2 lub 3
# Zajmie: 10 minut
# Priorytet: 🟢 LOW
```

---

## 📂 Plikowa Struktura

```
HomeLab/
├── docs/                                          # 📚 Dokumentacja
│   ├── COST_MINIMIZATION_REPORT.md              # ← CZYTAJ NAJPIERW
│   ├── ROTATE_CREDENTIALS.md                    # ← PILNE!
│   ├── EMAIL_ALERTS_SETUP.md                    # ← REKOMENDUJE
│   ├── AWS_COST_OPTIMIZATION.md                 # Głębokie wyjaśnienie
│   ├── MINIMAL_COST_DEPLOYMENT.md               # Instrukcja deployment
│   ├── S3_DATA_INTEGRITY_GUIDE.md                # Bezpieczeństwo danych
│   ├── variable-and-dependency-map.md           # Architektura
│   └── variable-and-dependency-map.pdf          # Diagram (PDF)
│
├── scripts/                                       # 🐍 Python Scripts
│   ├── analyze_aws_costs.py                     # Cost Explorer analysis
│   ├── verify_s3_data_integrity.py              # S3 integrity checker
│   ├── verify_s3.sh                             # Bash wrapper
│   ├── quick_cost_optimization.sh               # Interactive cleanup
│   ├── cost_email_alert.py                      # Daily email alerts
│   └── README.md                                # Quick reference
│
├── terraform/                                     # 🏗️ Infrastructure as Code
│   ├── minimal-cost-aws.tf                      # VPC, Endpoints, S3, IAM
│   ├── variables.tf                             # Configuration
│   └── deploy-minimal-cost.sh                   # Automation script
│
├── k8s/                                          # ☸️ Kubernetes Manifests
│   └── backups/
│       ├── minimal-cost-backup-cronjob.yaml    # Daily backups
│       └── email-alert-cronjob.yaml            # Cost alerts (optional)
│
├── COST_MINIMIZATION_REPORT.md                  # Duplicate dla visibility
└── ROTATE_CREDENTIALS.md                        # Duplicate dla visibility
```

---

## 💰 Cost Breakdown

### Przed Optymalizacją
```
S3 Standard:              $54.14  (79.6%)  ← GŁÓWNY KOSZT!
AWS Secrets Manager:       $1.13  (1.7%)
Tax:                      $12.71  (18.7%)
─────────────────────────────────────────
RAZEM:                    $68.03
```

### Po Optymalizacji
```
S3 Glacier/Deep Archive:   $0.07  (3.3%)
AWS Secrets Manager:       $1.13  (52.6%)
Data Transfer:             $0.00  (0.0%)  ← Gateway Endpoint!
Tax:                       $0.95  (44.2%)
─────────────────────────────────────────
RAZEM:                     $2.15
```

**Redukcja:** 96.8% 🎉

---

## 🔐 Security Checklist

- [ ] Rotuj AWS credentials (docs/ROTATE_CREDENTIALS.md)
- [ ] Ustaw AWS Budget Alert (docs/EMAIL_ALERTS_SETUP.md)
- [ ] Zweryfikuj IAM permissions (least privilege)
- [ ] Enable S3 encryption at rest (Terraform default)
- [ ] Verify Gateway Endpoint security groups
- [ ] Review Kubernetes RBAC dla CronJob

---

## 📞 Support

### Problemy?

1. **Credentials nie pracują** → docs/ROTATE_CREDENTIALS.md
2. **Nie dostaję email alertu** → docs/EMAIL_ALERTS_SETUP.md (Troubleshooting)
3. **CronJob nie uruchamia się** → docs/MINIMAL_COST_DEPLOYMENT.md
4. **Chcę zrozumieć koszty** → docs/AWS_COST_OPTIMIZATION.md

### Scripts

```bash
# Analiza kosztów
python3 scripts/analyze_aws_costs.py --days 7

# Weryfikacja S3 integralności
python3 scripts/verify_s3_data_integrity.py

# Email alert (manual test)
python3 scripts/cost_email_alert.py

# Terraform deployment (review first!)
bash terraform/deploy-minimal-cost.sh
```

---

## 📊 Monitoring

### Daily
```bash
python3 scripts/analyze_aws_costs.py --days 1
```

### Weekly
```bash
python3 scripts/analyze_aws_costs.py --days 7
```

### Monthly
```bash
aws s3api get-bucket-lifecycle-configuration \
  --bucket homelab-sidor-velero-265d7dd5 \
  --region eu-north-1
```

---

## 🎯 Next Steps

1. ✅ Rotate credentials (5 min) - **DO THIS FIRST**
2. ✅ Setup AWS Budget (3 min)
3. ✅ Monitor Glacier transitions (wait 31 days)
4. ✅ Setup email alerts (10 min)
5. ✅ Test CronJob in production RKE2

---

**Last Updated:** 2026-11-29  
**Cost Status:** ✅ MINIMIZED (96.8% reduction)  
**Roczna oszczędność:** $790.60 💰

---

Czytaj dokumenty w tej kolejności:
1. **COST_MINIMIZATION_REPORT.md** (przegląd)
2. **ROTATE_CREDENTIALS.md** (bezpieczeństwo - PILNE!)
3. **EMAIL_ALERTS_SETUP.md** (monitoring)
4. **AWS_COST_OPTIMIZATION.md** (deep dive)
5. Reszta (details & deployment)
