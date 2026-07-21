# ADR-002

## Title

Provider Registry

---

## Status

Accepted

---

## Context

Menggunakan banyak `if` pada ProviderFactory akan semakin sulit dirawat ketika jumlah provider bertambah.

---

## Decision

ProviderFactory menggunakan Provider Registry.

Provider baru cukup didaftarkan pada Registry tanpa mengubah logika Factory.

---

## Consequences

Positif:

- Factory tetap kecil
- Penambahan provider lebih mudah
- Mengikuti Open/Closed Principle

Negatif:

- Membutuhkan satu file tambahan
