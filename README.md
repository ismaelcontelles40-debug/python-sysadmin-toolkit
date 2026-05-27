# Python SysAdmin Toolkit

Toolkit de automatización y análisis de redes desarrollado en Python orientado a administradores de sistemas y entornos ASIR.

El proyecto incluye herramientas para:
- análisis de logs SSH
- automatización de tareas del sistema operativo
- auditoría de dispositivos de red
- integración con APIs de threat intelligence
- generación de inventarios masivos
- análisis de inventarios con Pandas
- generación de informes Excel
- testing automatizado con pytest

---

# Tecnologías utilizadas

- Python 3
- Pandas
- OpenPyXL
- Requests
- Faker
- Pytest

---

# Estructura del proyecto

```bash
python-sysadmin-toolkit/
│
├── data/
│   ├── auth.log
│   ├── inventory.csv
│   └── reports/
│       └── inventory_report.xlsx
│
├── docs/
│
├── src/
│   ├── sys_toolkit.py
│   ├── os_utils.py
│   ├── log_parser.py
│   ├── network_models.py
│   ├── threat_intel.py
│   ├── generate_inventory.py
│   └── inventory_manager.py
│
├── tests/
│   └── test_toolkit.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Instalación

## Clonar repositorio

```bash
git clone <repo-url>
cd python-sysadmin-toolkit
```

## Crear entorno virtual

```bash
python -m venv venv
```

## Activar entorno virtual

### Windows

```bash
.\venv\Scripts\activate
```

### Linux

```bash
source venv/bin/activate
```

## Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecutar proyecto

```bash
python src/sys_toolkit.py
```

---

# Funcionalidades

## Comprobación de conectividad

- Ping automático de hosts
- Validación de respuesta

## Auditoría de disco

- Espacio libre
- Alertas automáticas

## Parseo de logs SSH

- Detección de intentos fallidos
- Extracción de IPs
- Conteo de ataques

## Threat Intelligence

- Geolocalización de IPs
- Consulta de organización atacante
- Uso de APIs REST

## Inventario de red

- Generación automática de 1000 servidores
- Datos ficticios realistas
- Exportación CSV

## Análisis con Pandas

- Filtrado de servidores vulnerables
- Agrupación por departamentos
- Estadísticas automáticas

## Informes Excel

- Exportación profesional con OpenPyXL
- Informes para gerencia

## Testing

- Tests unitarios con pytest

---

# Ejecutar tests

```bash
pytest
```

---

# Autor
**Ismael Contelles**
Proyecto desarrollado para prácticas ASIR / Bootcamp Full Stack.