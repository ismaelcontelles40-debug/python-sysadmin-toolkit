# Python SysAdmin Toolkit

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![OpenPyXL](https://img.shields.io/badge/OpenPyXL-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![Requests](https://img.shields.io/badge/Requests-20232A?style=for-the-badge&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Faker](https://img.shields.io/badge/Faker-FF6F00?style=for-the-badge&logo=python&logoColor=white)
![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge&logo=visual-studio-code&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

Toolkit de automatización y análisis de redes desarrollado en Python orientado a administradores de sistemas y entornos ASIR.

---

# Descripción

Este proyecto implementa un toolkit de administración de sistemas desarrollado en Python que permite automatizar tareas comunes de auditoría, monitorización y análisis de infraestructura.

El sistema incluye:
- análisis de logs SSH
- automatización del sistema operativo
- auditoría de dispositivos de red
- integración con APIs de threat intelligence
- generación de inventarios masivos
- análisis de datos con Pandas
- generación de informes Excel
- testing automatizado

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
├── data/                            # Datos y archivos generados
│   ├── auth.log                     # Logs SSH simulados
│   ├── inventory.csv               # Inventario generado automáticamente
│   └── reports/
│       └── inventory_report.xlsx   # Informe Excel generado con Pandas
│
├── docs/                            # Documentación técnica
│   └── python-sysadmin.md          # Explicación de Python en ASIR
│
├── src/                             # Código fuente principal
│   ├── sys_toolkit.py              # Menú principal CLI
│   ├── os_utils.py                 # Automatización del sistema operativo
│   ├── log_parser.py               # Parseo de logs SSH
│   ├── network_models.py           # Clases POO de dispositivos de red
│   ├── threat_intel.py             # Integración con APIs
│   ├── generate_inventory.py       # Generación masiva de inventario
│   └── inventory_manager.py        # Análisis de inventario con Pandas
│
├── tests/                           # Tests unitarios
│   └── test_toolkit.py             # Tests del parser de logs
│
├── requirements.txt                 # Dependencias Python
├── .gitignore                       # Exclusión de archivos innecesarios
└── README.md                        # Documentación principal
```

---

# Instalación

## Clonar repositorio

```bash
git clone https://github.com/ismaelcontelles40-debug/python-sysadmin-toolkit.git
cd python-sysadmin-toolkit
```

---

## Crear entorno virtual

```bash
python -m venv venv
```

---

## Activar entorno virtual

### Windows

```bash
.\venv\Scripts\activate
```

### Linux

```bash
source venv/bin/activate
```

---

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
- Validación de conectividad
- Automatización básica de red

---

## Auditoría de disco

- Comprobación de espacio libre
- Alertas automáticas
- Monitorización de almacenamiento

---

## Parseo de logs SSH

- Lectura eficiente de logs
- Extracción de IPs
- Conteo de ataques
- Eliminación de duplicados usando sets

---

## Threat Intelligence

- Integración con APIs REST
- Geolocalización de IPs
- Información de organizaciones atacantes

---

## Inventario de red

- Generación automática de 1000 servidores
- Datos ficticios realistas
- Exportación CSV

---

## Análisis con Pandas

- Filtrado de servidores vulnerables
- Agrupación por departamentos
- Estadísticas automáticas

---

## Informes Excel

- Exportación profesional con OpenPyXL
- Informes automatizados
- Generación de reportes ejecutivos

---

## Testing

- Tests unitarios con pytest
- Validación del parser SSH
- Verificación automática de funciones

---

# Ejecutar tests

```bash
pytest
```

---

# Ejemplo de uso

```bash
python src/sys_toolkit.py
```

Opciones disponibles:

```text
1. Comprobar conectividad
2. Comprobar espacio en disco
3. Analizar logs SSH
4. Auditar dispositivos de red
5. Threat Intelligence de IPs sospechosas
6. Generar inventario
7. Analizar inventario
8. Salir
```

---

# Resultados generados

El proyecto genera automáticamente:

- `inventory.csv`
- `inventory_report.xlsx`
- análisis de logs SSH
- informes de threat intelligence

---

# Autor
**Ismael Contelles**
Proyecto desarrollado para prácticas ASIR / Bootcamp Full Stack.