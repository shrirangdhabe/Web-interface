# Web interface

This is the Flask web interface for the Project Farm bot with Robotic arm, branded as **Shri's Agri Bot**.

Quick start

```powershell
cd "C:\Users\LENOVO\Desktop\Project Farm bot with Robotic arm\Backend_code_logic\Web interface"
.\.venv\Scripts\Activate.ps1
$env:FLASK_APP = 'app.py'
flask run
```

Or run directly:

```powershell
python app.py
```

Contact

- Email: `contact@shrisagribot.example`

Notes

- The project uses a virtual environment in `.venv`.
- Static files are in `static/` and templates are in `templates/`.
- Save dependencies with `python -m pip freeze > requirements.txt`.
