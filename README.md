# Gastos CSV Analyzer

API y dashboard web para importar extractos bancarios en CSV, deduplicar movimientos, categorizar gastos por reglas y detectar anomalías estadísticas (IQR).

## Stack
- **Backend:** Python, FastAPI, SQLAlchemy, PostgreSQL
- **Frontend:** React, Vite, Tailwind CSS
- **Infra:** Docker, Docker Compose
- **Tests:** pytest

## Arquitectura
```mermaid
flowchart LR
    A[Usuario / React] -->|POST /imports CSV| B[FastAPI]
    B -->|Valida y calcula hash| C[Motor de Reglas]
    C -->|Guarda| D[(PostgreSQL)]
    D -->|Consulta| E[Detector IQR]
    E -->|JSON| A
```

## Decisiones de diseño
- **Montos con `NUMERIC(12,2)`:** evita errores de redondeo de punto flotante (`FLOAT`).
- **Idempotencia con `row_hash` (`UNIQUE`):** incluye un contador de ocurrencia por `(fecha, descripción, monto)` para evitar duplicados al reimportar sin perder compras idénticas en el mismo día.
- **Trazabilidad en `imports`:** registra cuántas filas se leyeron, insertaron y omitieron en cada carga.

## Cómo levantar el proyecto
*(Se completa al cerrar el setup de Docker)*