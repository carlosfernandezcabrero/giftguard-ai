# 🎁 GiftGuard AI

> **Tu asistente inteligente para encontrar el regalo perfecto.**

GiftGuard AI es un sistema de agentes autónomos diseñado para resolver el eterno problema de "qué regalar". Utilizando el poder de los LLMs (Large Language Models) y búsqueda en tiempo real, GiftGuard analiza el perfil del destinatario, busca productos reales en el mercado y genera una recomendación personalizada y justificada.

---

## 🚀 Características Clave

- **🔍 Agente "Hunter" (Cazador)**: Realiza búsquedas de productos reales utilizando Google Shopping (vía SerpAPI).
- **⚖️ Sistema de Puntuación Inteligente**: Evalúa los productos basándose en reseñas, calificaciones, riqueza de la descripción y marca.
- **📝 Agente "Presenter" (Presentador)**: Genera un informe detallado y persuasivo explicando por qué el producto seleccionado es la mejor opción.
- **🏗️ Arquitectura Modular**: Separación clara entre agentes, herramientas y lógica de orquestación.
- **⚡ Búsqueda en Tiempo Real**: No alucina productos; encuentra enlaces de compra reales.

---

## 🛠️ Instalación y Configuración

### Prerrequisitos

- **Python 3.10** o superior.
- **Poetry** para la gestión de dependencias.
- Una **API Key de OpenAI**.
- Una **API Key de SerpAPI**.

### Pasos de Instalación

1. **Clonar el repositorio**:

    ```bash
    git clone https://github.com/tu-usuario/giftguard-ai.git
    cd giftguard-ai
    ```

2. **Instalar dependencias con Poetry**:

    ```bash
    poetry install
    ```

3. **Configurar Variables de Entorno**:

    Crea un archivo `.env` en la raíz del proyecto basándote en el ejemplo (o simplemente añade tus claves):

    ```bash
    cp .env.example .env
    ```

    Asegúrate de definir:

    ```ini
    OPENAI_API_KEY=tu_clave_de_openai
    SERPAPI_API_KEY=tu_clave_de_serpapi
    ```

---

## 💻 Uso

Para ejecutar GiftGuard AI, utiliza el script principal proporcionando una descripción del destinatario del regalo.

```bash
poetry run python src/main.py --description "Un amigo fanático de Star Wars que le gusta cocinar"
```

### Argumentos

| Argumento | Tipo | Requerido | Descripción |
| :--- | :--- | :---: | :--- |
| `--description` | `str` | ✅ | Descripción detallada de la persona para quien buscas el regalo. |

### Salida

El sistema generará un informe detallado en formato Markdown en:
`outputs/report.md`

---

## 📂 Estructura del Proyecto

<details>
<summary><strong>Haz clic para ver el árbol de directorios detallado</strong></summary>

```graphql
giftguard-ai/
├── outputs/            # Archivos generados (reportes)
├── src/
│   ├── agents/         # Lógica de los agentes de IA
│   │   ├── hunter.py     # Agente encargado de buscar y filtrar productos
│   │   └── presenter.py  # Agente encargado de redactar la recomendación
│   ├── configs/        # Configuraciones globales y variables de entorno
│   ├── models/         # Modelos de datos Pydantic (HunterResult, ScoredProduct)
│   ├── prompts/        # Plantillas de prompts para los LLMs
│   ├── tools/          # Herramientas utilizables por los agentes
│   │   ├── gift_scoring.py    # Lógica de puntuación de regalos
│   │   └── products_search.py # Integración con SerpAPI
│   ├── main.py         # Punto de entrada de la aplicación (CLI)
│   └── orchestrator.py # Coordinador del flujo entre agentes
├── pyproject.toml      # Configuración de Poetry y dependencias
└── README.md           # Documentación del proyecto
```

</details>

---

## 🧠 Arquitectura y Flujo

El sistema funciona mediante una orquestación secuencial de agentes:

1. **Input**: El usuario proporciona una descripción.
2. **Hunter Agent**:
    - Analiza la descripción.
    - Utiliza la herramienta `products_search` para encontrar candidatos en Google Shopping.
    - Aplica `gift_scoring` para puntuar objetivamente cada opción.
    - Selecciona el mejor candidato y alternativas.
3. **Presenter Agent**:
    - Recibe los datos estructurados del Hunter (definidos en `src/models/hunter_models.py`).
    - Redacta una justificación de venta convincente usando plantillas predefinidas.
4. **Output**: Se guarda el resultado final en un archivo Markdown.

---

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Si deseas mejorar GiftGuard AI:

1. Haz un Fork del repositorio.
2. Crea una rama para tu feature (`git checkout -b feature/nueva-feature`).
3. Haz tus cambios y commitea (`git commit -m 'Añadir nueva feature'`).
4. Haz push a la rama (`git push origin feature/nueva-feature`).
5. Abre un Pull Request.

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo `LICENSE` para más detalles.
