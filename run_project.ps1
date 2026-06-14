# Create virtual environment if it doesn't exist
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment using uv..."
    uv venv
}

# Install dependencies
Write-Host "Installing dependencies..."
uv pip install -r requirements.txt

# Initialize database
Write-Host "Initializing database..."
uv run python init_db.py

# Run the application
Write-Host "Starting UI/UX Auto Reviewer..."
uv run python run.py
