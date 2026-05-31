Y si dentro de un año pasar a servidor:

Navegador
    ↓
FastAPI
    ↓
Services (los mismos)
    ↓
Base de datos

-----------------------------------
mi_proyecto/
│
├── core/                      <-- Tu lógica de negocio (Python puro)
│   ├── __init__.py
│   └── procesador.py          <-- Tus scripts actuales
│
├── gui/                       <-- Tu Frontend (PySide6)
│   ├── __init__.py
│   ├── ventana_principal.ui   <-- El diseño desde Qt Designer
│   └── ui_ventana.py          <-- El archivo compilado (.py)
│
└── main.py                    <-- El Controlador y punto de entrada
---------------------------




