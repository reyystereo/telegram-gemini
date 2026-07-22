# ADR 0001 — Memory Persistence Strategy

- **Status:** Accepted
- **Date:** 2026-07-22

---

# Context

Framework saat ini memiliki arsitektur memory sebagai berikut:

```
Agent
    │
    ▼
MemoryService
    │
    ▼
MemoryRepository
    │
    └── InMemoryRepository
```

Implementasi saat ini menggunakan object `Conversation` yang hidup di
RAM.

`Agent` mengambil `Conversation` melalui `MemoryRepository`, kemudian
memodifikasinya secara langsung.

Pendekatan ini bekerja karena implementasi RAM menggunakan referensi
object yang sama.

Namun implementasi berbasis database memiliki karakteristik yang
berbeda.

SQLite menyimpan data (rows), bukan object hidup.

Sebelum mengimplementasikan `SQLiteRepository`, diperlukan keputusan
arsitektur mengenai bagaimana persistence akan dilakukan.

---

# Problem

Framework membutuhkan mekanisme persistence yang:

- menjaga Domain Model tetap bersih,
- tidak mencampurkan SQL ke business logic,
- tetap sederhana,
- dapat berkembang di masa depan.

---

# Decision

Framework akan mengikuti prinsip-prinsip berikut.

## 1. Domain Model tetap persistence ignorant

Class seperti:

- Conversation
- Message

tidak mengetahui database maupun SQL.

---

## 2. Repository bertanggung jawab melakukan mapping

Repository menjadi satu-satunya layer yang mengubah:

```
Conversation
⇄
SQLite Rows
```

---

## 3. Business Layer tidak mengetahui storage

Agent maupun MemoryService tidak mengetahui apakah memory disimpan di:

- RAM
- SQLite
- PostgreSQL
- Redis

---

## 4. Arsitektur berkembang secara bertahap

Perubahan kontrak Repository hanya dilakukan apabila implementasi nyata
membuktikan adanya kebutuhan.

Framework tidak melakukan perubahan berdasarkan spekulasi.

---

# Alternatives Considered

## Automatic Persistence

Conversation menyimpan dirinya sendiri.

**Rejected**

Karena Domain Model menjadi mengetahui persistence.

---

## Unit of Work

Repository melacak seluruh perubahan object.

**Deferred**

Pendekatan ini cukup baik tetapi terlalu kompleks untuk kebutuhan
framework saat ini.

---

## MemoryService owns all mutations

Seluruh perubahan Conversation dilakukan melalui MemoryService.

**Deferred**

Pendekatan ini akan dievaluasi kembali apabila implementasi persistence
membutuhkannya.

---

# Consequences

Keuntungan:

- Layer tetap memiliki tanggung jawab yang jelas.
- Repository menjadi batas antara Domain dan Storage.
- Domain tetap sederhana.
- Implementasi storage baru lebih mudah ditambahkan.

Konsekuensi:

- Repository membutuhkan mekanisme sinkronisasi object dan storage.
- Strategi persistence akan diputuskan saat implementasi
  SQLiteRepository.

---

# Related Decisions

Belum ada.

ADR berikutnya dapat mereferensikan dokumen ini apabila berkaitan dengan
persistence.

---

# Notes

Framework menggunakan prinsip:

> Progressive Architecture

Arsitektur berkembang berdasarkan kebutuhan implementasi nyata,
bukan berdasarkan prediksi terhadap kebutuhan masa depan.
