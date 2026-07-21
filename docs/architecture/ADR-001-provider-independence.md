# ADR-001

## Title

Provider Independence

---

## Status

Accepted

---

## Context

Framework tidak boleh bergantung pada satu AI Provider.

AI Provider dapat berubah sewaktu-waktu karena:

- Perubahan API
- Perubahan harga
- Gangguan layanan
- Kebutuhan model yang berbeda

---

## Decision

Framework menggunakan:

- Base Provider
- Provider Factory
- Provider Registry

Sehingga provider dapat diganti tanpa mengubah Agent atau Telegram.

---

## Consequences

Positif:

- Mudah menambah provider baru
- Risiko vendor lock-in lebih kecil
- Arsitektur lebih fleksibel

Negatif:

- Sedikit tambahan abstraksi
