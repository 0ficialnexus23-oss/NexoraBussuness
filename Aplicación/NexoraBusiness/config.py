# Configuración de Nexora Business

# Versión
VERSION = "1.0.0"
NOMBRE_APP = "Nexora Business"
AUTOR = "Senior Software Developer"

# Base de datos
DATABASE_NAME = "nexora_business.db"
DATABASE_BACKUP_DAYS = 7  # Días para mantener backups

# Interfaz gráfica
THEME = "dark"
COLOR_THEME = "blue"
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900

# Seguridad
PASSWORD_MIN_LENGTH = 6
USERNAME_MIN_LENGTH = 3
SESSION_TIMEOUT = 3600  # 1 hora en segundos

# Negocio
TAX_PERCENTAGE = 16.0  # Porcentaje de impuesto predeterminado
CURRENCY_SYMBOL = "$"
CURRENCY_NAME = "MXN"

# Logs
LOG_FILE = "system.log"
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

# Límites
MAX_SEARCH_RESULTS = 100
MAX_ROWS_PER_PAGE = 50
MAX_BACKUP_SIZE = 100  # MB

# Directorios
REPORTS_PDF_DIR = "reports/pdf"
REPORTS_EXCEL_DIR = "reports/excel"
BACKUPS_DIR = "backups"
ASSETS_DIR = "assets"

# Formatos
DATE_FORMAT = "%d/%m/%Y"
TIME_FORMAT = "%H:%M:%S"
DATETIME_FORMAT = "%d/%m/%Y %H:%M:%S"

# Características
ENABLE_CLOUD_SYNC = False
ENABLE_NOTIFICATIONS = True
ENABLE_AUTO_BACKUP = True

# API (Futuro)
API_ENABLED = False
API_PORT = 5000

# Reportes
REPORT_PAGE_SIZE = "A4"  # Tamaño de página
REPORT_FONT_SIZE = 11

print(f"Configuración cargada: {NOMBRE_APP} v{VERSION}")
