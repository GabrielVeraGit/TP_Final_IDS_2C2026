# Sistema de Venta de Entradas de Cine — TP Final IDS (2C 2026)

Aplicación web integral para la gestión y compra de entradas de cine, desarrollada como Trabajo Práctico Final de la materia **Introducción al Desarrollo de Software**.

---

## Integrantes

| Nombre y Apellido | Padrón | GitHub |
| :--- | :--- | :--- |
| Gabriel Vera | 114517 | [@GabrielVeraGit](https://github.com/GabrielVeraGit) |
| Jose Condori | 112843 | [@JoseArmandoCondori](https://github.com/JoseArmandoCondori) |
| Jesus Meza | 113014 | [@jmeza03](https://github.com/jmeza03) |
| Bianca Osimani | 115743 | [@BiancaO555](https://github.com/BiancaO555) |

---

## Prerrequisitos

Antes de iniciar el proyecto, asegúrate de contar con lo siguiente:
* Tener tu motor de base de datos instalado y **en ejecución**.
* Tener las credenciales y claves de API necesarias para configurar el entorno.

---

## Variables de Entorno (`.env`)

Durante la inicialización se solicitarán las siguientes variables de entorno (o puedes configurarlas manualmente en tu archivo `.env`):

| Variable | Descripción | Obtención / Formato |
| :--- | :--- | :--- |
| `DB_USER` | Usuario del motor de base de datos. | Configurado en tu gestor de BD. |
| `DB_PASSWORD` | Contraseña del usuario de la base de datos. | Configurado en tu gestor de BD. |
| `EMAIL_REMITENTE` | Correo electrónico utilizado para enviar notificaciones/entradas. | Cuenta de Gmail habilitada. |
| `PASSWORD_REMITENTE` | Contraseña de aplicación del correo remitente. | Código de 16 caracteres alfabéticos (sin espacios ni símbolos) generado por Google. |
| `OMDB_API_KEY` | Clave de acceso para consultar información de películas. | Obtener en [OMDb API](https://www.omdbapi.com/). |
| `GEMINI_API_KEY` | Clave de acceso para funcionalidades con IA. | Obtener en [Google AI Studio](https://aistudio.google.com/api-keys). |
| `DEEPL_API_KEY` | Clave de acceso para el servicio de traducción. | Obtener en [DeepL API](https://developers.deepl.com/api-reference). |

---

## Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/GabrielVeraGit/TP_Final_IDS_2C2026.git
   cd TP_Final_IDS_2C2026
   ```

2. **Inicializar el entorno:**
   Ejecuta el script de configuración inicial para instalar dependencias, cargar las variables de entorno,  crear la base de datos y lanzar el proyecto:
   ```bash
   chmod +x init.sh
   ./init.sh
   ```

3. **Despliegue de la aplicación:**
   Al lanzar el proyecto, el sistema se levantará dividido en dos servicios principales:
   * **API Backend:** corriendo en el puerto `5001` (`http://localhost:5001`)
   * **Aplicativo Frontend:** corriendo en el puerto `5002` (`http://localhost:5002`)

---

## Documentación de la API

Para consultar el detalle de los *endpoints*, parámetros y respuestas disponibles, revisa el archivo de especificación OpenAPI incluido en el repositorio:
* [`swagger.yaml`](./swagger.yaml)