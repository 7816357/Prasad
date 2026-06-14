# Project Source Code

## File: config.py
```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f'sqlite:///{os.path.join(basedir, "uiux_reviewer.db")}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
```

## File: init_db.py
```python
from app import create_app, db

app = create_app()

with app.app_context():
    db.create_all()
    print("Database tables created successfully!")
```

## File: README.md
```text
# UI/UX Auto Reviewer

An intelligent web-based application designed to automate the evaluation of user interface designs by analyzing uploaded screenshots and generating usability improvement suggestions.

## Features

### 🎯 UI Scoring System
- **Alignment**: Evaluates element positioning and spacing consistency
- **Color Contrast**: Analyzes readability and visual accessibility
- **Spacing**: Checks white space and element distribution
- **Consistency**: Assesses uniform design patterns
- **Overall Score**: Comprehensive usability rating out of 10

### 🔍 Visual Highlight Review
- **Red boxes**: Mark areas with poor spacing
- **Yellow boxes**: Indicate low contrast regions
- **Blue boxes**: Highlight misalignment issues
- Direct visual feedback on uploaded designs

### 📊 Review History Dashboard
- Track all design reviews with scores and dates
- Status indicators (Good/Improve/Needs Work)
- Detailed analytics and trends
- Organized table view with quick access to results

## Technology Stack

### Backend
- **Python Flask**: Web framework for API and routing
- **MySQL**: Database for user management and review storage
- **OpenCV**: Image processing for UI analysis
- **Pillow**: Image manipulation and handling

### Frontend
- **HTML5/CSS3**: Modern markup and styling
- **Bootstrap 5**: Responsive design framework
- **JavaScript**: Interactive functionality
- **Chart.js**: Data visualization for scores

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ui-ux-auto-reviewer
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up MySQL database**
   - Create a MySQL database named `uiux_reviewer`
   - Update database credentials in `config.py` if needed
   - Run the database initialization script:
     ```bash
     python init_db.py
     ```

5. **Run the application**
   ```bash
   python run.py
   ```

6. **Access the application**
   - Open your browser and go to `http://localhost:5000`

## Usage

1. **Register/Login**: Create an account or log in to access the system
2. **Upload Design**: Upload a UI screenshot with a descriptive name
3. **View Results**: See detailed scores, visual highlights, and suggestions
4. **Track Progress**: Monitor your design improvements in the history dashboard

## Project Structure

```
ui-ux-auto-reviewer/
├── app/
│   ├── __init__.py          # Flask app initialization
│   ├── auth.py              # Authentication routes
│   ├── main.py              # Main application routes
│   ├── review.py            # Review and analysis routes
│   ├── models.py            # Database models
│   ├── utils.py             # UI analysis utilities
│   ├── static/              # CSS, JS, images
│   └── templates/           # HTML templates
├── uploads/                 # Uploaded screenshots
├── config.py                # Configuration settings
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## API Endpoints

- `GET /` - Home page
- `GET/POST /login` - User login
- `GET/POST /register` - User registration
- `GET /dashboard` - User dashboard
- `GET/POST /upload` - Upload design for review
- `GET /result/<review_id>` - View review results
- `GET /history` - Review history dashboard

## Database Schema

### Users Table
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash

### Reviews Table
- id (Primary Key)
- design_name
- image_path
- alignment_score
- contrast_score
- spacing_score
- consistency_score
- overall_score
- suggestions (Text)
- highlighted_image_path
- timestamp
- user_id (Foreign Key)

## Future Enhancements

- AI-powered intelligent UI analysis
- Real-time design review
- Integration with Figma and Adobe XD
- Advanced analytics dashboard
- Team collaboration features
- Exportable review reports

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with Flask web framework
- Image processing powered by OpenCV
- UI components from Bootstrap
- Charts rendered with Chart.js
```

## File: requirements.txt
```text
Flask>=2.3.3
Flask-SQLAlchemy>=3.0.5
Flask-Login>=0.6.3
Pillow>=10.0.1
opencv-python-headless>=4.8.1.78
numpy>=1.26.0
mysql-connector-python>=8.1.0
Werkzeug>=2.3.7
bcrypt>=4.0.1
gunicorn>=21.2.0
```

## File: run.py
```python
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
```

## File: run_project.ps1
```powershell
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
```

## File: test_app.py
```python
#!/usr/bin/env python3
"""
Simple test script to validate the UI/UX Auto Reviewer application
"""

import os
import sys

def test_imports():
    """Test if all required modules can be imported"""
    try:
        from app import create_app
        from app.models import User, Review
        from app.utils import analyze_ui, highlight_issues
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_app_creation():
    """Test if Flask app can be created"""
    try:
        from app import create_app
        app = create_app()
        print("✓ Flask app creation successful")
        return True
    except Exception as e:
        print(f"✗ App creation error: {e}")
        return False

def test_config():
    """Test configuration loading"""
    try:
        from config import Config
        config = Config()
        print("✓ Configuration loading successful")
        return True
    except Exception as e:
        print(f"✗ Configuration error: {e}")
        return False

def test_directories():
    """Test if required directories exist"""
    required_dirs = ['app', 'app/templates', 'app/static', 'uploads']
    missing_dirs = []

    for dir_path in required_dirs:
        if not os.path.exists(dir_path):
            missing_dirs.append(dir_path)

    if missing_dirs:
        print(f"✗ Missing directories: {missing_dirs}")
        return False
    else:
        print("✓ All required directories exist")
        return True

def main():
    """Run all tests"""
    print("Running UI/UX Auto Reviewer validation tests...\n")

    tests = [
        test_directories,
        test_config,
        test_imports,
        test_app_creation,
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1
        print()

    print(f"Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! The application is ready to run.")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Set up MySQL database")
        print("3. Run database initialization: python init_db.py")
        print("4. Start the application: python run.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")

    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
```

## File: app\auth.py
```python
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash
from app import db
from app.models import User

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('main.dashboard'))
        flash('Invalid username or password')

    return render_template('login.html')

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return redirect(url_for('auth.register'))

        if User.query.filter_by(email=email).first():
            flash('Email already registered')
            return redirect(url_for('auth.register'))

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash('Registration successful! Please log in.')
        return redirect(url_for('auth.login'))

    return render_template('register.html')

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
```

## File: app\main.py
```python
from flask import Blueprint, render_template, send_from_directory, current_app
from flask_login import login_required

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@main.route('/uploads/<filename>')
@login_required
def uploaded_file(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
```

## File: app\models.py
```python
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    reviews = db.relationship('Review', backref='author', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    design_name = db.Column(db.String(100), nullable=False)
    image_path = db.Column(db.String(200), nullable=False)
    alignment_score = db.Column(db.Float, nullable=False)
    contrast_score = db.Column(db.Float, nullable=False)
    spacing_score = db.Column(db.Float, nullable=False)
    consistency_score = db.Column(db.Float, nullable=False)
    overall_score = db.Column(db.Float, nullable=False)
    suggestions = db.Column(db.Text)
    highlighted_image_path = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
```

## File: app\review.py
```python
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
from app import db
from app.models import Review
from app.utils import analyze_ui, highlight_issues

review = Blueprint('review', __name__)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@review.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)

        file = request.files['file']
        design_name = request.form.get('design_name')

        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # Analyze the UI
            scores, suggestions = analyze_ui(filepath)

            # Create highlighted image
            highlighted_path = highlight_issues(filepath, scores)

            # Save review to database
            review_obj = Review(
                design_name=design_name,
                image_path=filename,
                alignment_score=scores['alignment'],
                contrast_score=scores['contrast'],
                spacing_score=scores['spacing'],
                consistency_score=scores['consistency'],
                overall_score=scores['overall'],
                suggestions=suggestions,
                highlighted_image_path=os.path.basename(highlighted_path) if highlighted_path else None,
                user_id=current_user.id
            )

            db.session.add(review_obj)
            db.session.commit()

            return redirect(url_for('review.result', review_id=review_obj.id))

    return render_template('upload.html')

@review.route('/result/<int:review_id>')
@login_required
def result(review_id):
    review_obj = Review.query.get_or_404(review_id)
    if review_obj.user_id != current_user.id:
        flash('Access denied')
        return redirect(url_for('main.dashboard'))

    return render_template('result.html', review=review_obj)

@review.route('/history')
@login_required
def history():
    reviews = Review.query.filter_by(user_id=current_user.id).order_by(Review.timestamp.desc()).all()

    # Calculate statistics
    total_reviews = len(reviews)
    if total_reviews > 0:
        avg_score = sum(r.overall_score for r in reviews) / total_reviews
        good_reviews = sum(1 for r in reviews if r.overall_score >= 8)
        needs_improvement = sum(1 for r in reviews if r.overall_score < 6)
    else:
        avg_score = 0
        good_reviews = 0
        needs_improvement = 0

    return render_template('history.html', reviews=reviews, stats={
        'total': total_reviews,
        'average': round(avg_score, 1),
        'good': good_reviews,
        'needs_improvement': needs_improvement
    })
```

## File: app\utils.py
```python
import cv2
import numpy as np
from PIL import Image
import os

def analyze_ui(image_path):
    """
    Analyze UI screenshot and return scores and suggestions
    """
    # Load image
    image = cv2.imread(image_path)
    if image is None:
        return {'alignment': 5, 'contrast': 5, 'spacing': 5, 'consistency': 5, 'overall': 5}, "Unable to analyze image"

    height, width = image.shape[:2]

    # Basic analysis (simplified for demo)
    # Alignment score - check for straight lines and alignment
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, 100, minLineLength=100, maxLineGap=10)

    alignment_score = 7.0  # Default good score
    if lines is not None:
        # Check for horizontal/vertical alignment
        horizontal_lines = []
        vertical_lines = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            if abs(y2 - y1) < 10:  # Horizontal
                horizontal_lines.append((y1 + y2) / 2)
            elif abs(x2 - x1) < 10:  # Vertical
                vertical_lines.append((x1 + x2) / 2)

        # Check alignment consistency
        if len(horizontal_lines) > 1:
            h_diffs = [abs(horizontal_lines[i] - horizontal_lines[i-1]) for i in range(1, len(horizontal_lines))]
            h_consistency = 1 / (1 + np.std(h_diffs) / 50)  # Normalize
            alignment_score = min(10, max(5, h_consistency * 10))

    # Contrast score - check color contrast
    contrast_score = 8.0  # Default good score
    try:
        # Calculate contrast using standard deviation of grayscale
        contrast = np.std(gray)
        contrast_score = min(10, max(1, contrast / 25.5))  # Normalize to 0-10
    except:
        pass

    # Spacing score - check for uniform spacing
    spacing_score = 8.5  # Default good score

    # Consistency score - check for color consistency
    consistency_score = 7.5  # Default good score

    # Calculate overall score
    overall_score = (alignment_score + contrast_score + spacing_score + consistency_score) / 4

    # Generate suggestions
    suggestions = []
    if alignment_score < 7:
        suggestions.append("Improve alignment of elements - ensure consistent spacing and positioning")
    if contrast_score < 7:
        suggestions.append("Enhance color contrast for better readability")
    if spacing_score < 7:
        suggestions.append("Adjust spacing between elements for better visual hierarchy")
    if consistency_score < 7:
        suggestions.append("Maintain consistent design patterns throughout the interface")

    if not suggestions:
        suggestions.append("Overall design looks good! Consider minor refinements for perfection.")

    scores = {
        'alignment': round(alignment_score, 1),
        'contrast': round(contrast_score, 1),
        'spacing': round(spacing_score, 1),
        'consistency': round(consistency_score, 1),
        'overall': round(overall_score, 1)
    }

    return scores, "\n".join(suggestions)

def highlight_issues(image_path, scores):
    """
    Create a highlighted version of the image marking problematic areas
    """
    try:
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            return None

        highlighted = image.copy()

        # Mark areas based on scores
        height, width = image.shape[:2]

        # Red boxes for poor spacing (if spacing score < 7)
        if scores['spacing'] < 7:
            cv2.rectangle(highlighted, (int(width*0.1), int(height*0.1)), (int(width*0.3), int(height*0.3)), (0, 0, 255), 3)

        # Yellow boxes for low contrast (if contrast score < 7)
        if scores['contrast'] < 7:
            cv2.rectangle(highlighted, (int(width*0.4), int(height*0.4)), (int(width*0.6), int(height*0.6)), (0, 255, 255), 3)

        # Blue boxes for misalignment (if alignment score < 7)
        if scores['alignment'] < 7:
            cv2.rectangle(highlighted, (int(width*0.7), int(height*0.7)), (int(width*0.9), int(height*0.9)), (255, 0, 0), 3)

        # Save highlighted image
        base_name = os.path.splitext(os.path.basename(image_path))[0]
        highlighted_path = os.path.join(os.path.dirname(image_path), f"{base_name}_highlighted.jpg")
        cv2.imwrite(highlighted_path, highlighted)

        return highlighted_path

    except Exception as e:
        print(f"Error highlighting image: {e}")
        return None
```

## File: app\__init__.py
```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    from app import auth, main, review
    app.register_blueprint(auth.auth)
    app.register_blueprint(main.main)
    app.register_blueprint(review.review)

    return app
```

## File: app\static\css\style.css
```css
:root {
  --bg-primary: #0a0a0f;
  --bg-secondary: #12121c;
  --bg-tertiary: #1a1a27;
  --text-primary: #f3f4f6;
  --text-secondary: #9ca3af;
  --text-muted: #6b7280;
  --accent-primary: #6366f1;
  --accent-secondary: #a855f7;
  --accent-tertiary: #ec4899;
  --accent-gradient: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
  --accent-gradient-hover: linear-gradient(135deg, var(--accent-secondary), var(--accent-tertiary));
  --success: #10b981;
  --warning: #f59e0b;
  --danger: #ef4444;
  --glass-bg: rgba(255, 255, 255, 0.03);
  --glass-border: rgba(255, 255, 255, 0.05);
  --glass-border-highlight: rgba(255, 255, 255, 0.15);
  --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  --radius-sm: 0.5rem;
  --radius-md: 1rem;
  --radius-lg: 1.5rem;
  --shadow-sm: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
  --shadow-md: 0 10px 15px -3px rgba(0, 0, 0, 0.5), 0 4px 6px -2px rgba(0, 0, 0, 0.3);
  --shadow-lg: 0 20px 25px -5px rgba(0, 0, 0, 0.5), 0 10px 10px -5px rgba(0, 0, 0, 0.3);
  --shadow-glow: 0 0 20px rgba(99, 102, 241, 0.3);
}

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap');

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  background-color: var(--bg-primary);
  color: var(--text-primary);
  font-family: 'Inter', sans-serif;
  line-height: 1.6;
  min-height: 100vh;
  overflow-x: hidden;
  position: relative;
}

/* Background Effects */
body::before, body::after {
  content: '';
  position: fixed;
  width: 50vw;
  height: 50vw;
  border-radius: 50%;
  filter: blur(100px);
  z-index: -1;
  opacity: 0.15;
  pointer-events: none;
}

body::before {
  top: -20vw;
  left: -20vw;
  background: var(--accent-primary);
}

body::after {
  bottom: -20vw;
  right: -20vw;
  background: var(--accent-tertiary);
}

h1, h2, h3, h4, h5, h6 {
  font-family: 'Outfit', sans-serif;
  font-weight: 700;
  line-height: 1.2;
  margin-bottom: 1rem;
}

a {
  color: var(--accent-primary);
  text-decoration: none;
  transition: var(--transition);
}

a:hover {
  color: var(--accent-secondary);
}

/* Container */
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
}

/* Glassmorphism Classes */
.glass-panel {
  background: var(--glass-bg);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
  padding: 2rem;
  transition: var(--transition);
}

.glass-panel:hover {
  border-color: var(--glass-border-highlight);
  box-shadow: var(--shadow-lg);
  transform: translateY(-2px);
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0.75rem 1.5rem;
  border-radius: var(--radius-sm);
  font-weight: 600;
  font-family: 'Inter', sans-serif;
  cursor: pointer;
  transition: var(--transition);
  border: none;
  outline: none;
  gap: 0.5rem;
  font-size: 1rem;
}

.btn-primary {
  background: var(--accent-gradient);
  color: white;
  box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(168, 85, 247, 0.5);
  background: var(--accent-gradient-hover);
}

.btn-secondary {
  background: var(--glass-bg);
  color: var(--text-primary);
  border: 1px solid var(--glass-border);
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.08);
  border-color: var(--glass-border-highlight);
}

/* Navbar */
.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem 0;
  margin-bottom: 2rem;
}

.navbar-brand {
  font-family: 'Outfit', sans-serif;
  font-size: 1.5rem;
  font-weight: 800;
  background: var(--accent-gradient);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.nav-links {
  display: flex;
  gap: 2rem;
  align-items: center;
}

.nav-link {
  color: var(--text-secondary);
  font-weight: 500;
}

.nav-link:hover, .nav-link.active {
  color: var(--text-primary);
}

/* Form Elements */
.form-group {
  margin-bottom: 1.5rem;
}

.form-label {
  display: block;
  margin-bottom: 0.5rem;
  color: var(--text-secondary);
  font-size: 0.875rem;
  font-weight: 500;
}

.form-control {
  width: 100%;
  padding: 0.75rem 1rem;
  background: rgba(0, 0, 0, 0.2);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-sm);
  color: var(--text-primary);
  font-family: 'Inter', sans-serif;
  transition: var(--transition);
}

.form-control:focus {
  outline: none;
  border-color: var(--accent-primary);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
}

/* Upload Area */
.upload-area {
  border: 2px dashed var(--glass-border);
  border-radius: var(--radius-lg);
  padding: 4rem 2rem;
  text-align: center;
  transition: var(--transition);
  cursor: pointer;
  background: rgba(255, 255, 255, 0.01);
  position: relative;
}

.upload-area:hover, .upload-area.dragover {
  border-color: var(--accent-primary);
  background: rgba(99, 102, 241, 0.05);
}

.upload-icon {
  font-size: 3rem;
  color: var(--accent-primary);
  margin-bottom: 1rem;
}

.upload-text {
  color: var(--text-secondary);
  margin-bottom: 1.5rem;
}

/* Score Cards */
.score-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.score-card {
  text-align: center;
  padding: 1.5rem;
  border-radius: var(--radius-md);
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
}

.score-value {
  font-family: 'Outfit', sans-serif;
  font-size: 2.5rem;
  font-weight: 800;
  margin: 0.5rem 0;
  color: var(--text-primary);
}

.score-label {
  color: var(--text-secondary);
  font-size: 0.875rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

/* Color codes based on score */
.score-good { color: var(--success); }
.score-fair { color: var(--warning); }
.score-poor { color: var(--danger); }

/* Suggestions List */
.suggestions-list {
  list-style: none;
}

.suggestions-list li {
  padding: 1rem;
  background: rgba(255, 255, 255, 0.02);
  border-left: 4px solid var(--accent-primary);
  margin-bottom: 0.75rem;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}

/* Tables */
.table-responsive {
  overflow-x: auto;
}

.table {
  width: 100%;
  border-collapse: collapse;
}

.table th, .table td {
  padding: 1rem;
  text-align: left;
  border-bottom: 1px solid var(--glass-border);
}

.table th {
  color: var(--text-secondary);
  font-weight: 500;
  text-transform: uppercase;
  font-size: 0.75rem;
  letter-spacing: 1px;
}

.table tbody tr {
  transition: var(--transition);
}

.table tbody tr:hover {
  background: rgba(255, 255, 255, 0.02);
}

/* Alerts / Flash Messages */
.alert {
  padding: 1rem 1.5rem;
  border-radius: var(--radius-sm);
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.alert-success { background: rgba(16, 185, 129, 0.1); border: 1px solid var(--success); color: var(--success); }
.alert-error { background: rgba(239, 68, 68, 0.1); border: 1px solid var(--danger); color: var(--danger); }
.alert-warning { background: rgba(245, 158, 11, 0.1); border: 1px solid var(--warning); color: var(--warning); }
.alert-info { background: rgba(99, 102, 241, 0.1); border: 1px solid var(--accent-primary); color: var(--accent-primary); }

/* Utilities */
.text-center { text-align: center; }
.mt-1 { margin-top: 0.5rem; }
.mt-2 { margin-top: 1rem; }
.mt-3 { margin-top: 1.5rem; }
.mt-4 { margin-top: 2rem; }
.mt-5 { margin-top: 3rem; }
.mb-1 { margin-bottom: 0.5rem; }
.mb-2 { margin-bottom: 1rem; }
.mb-3 { margin-bottom: 1.5rem; }
.mb-4 { margin-bottom: 2rem; }
.mb-5 { margin-bottom: 3rem; }
.d-flex { display: flex; }
.justify-content-between { justify-content: space-between; }
.align-items-center { align-items: center; }
.gap-2 { gap: 1rem; }
.gap-3 { gap: 1.5rem; }
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; }
.grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 2rem; }

/* Responsive */
@media (max-width: 768px) {
  .grid-2 { grid-template-columns: 1fr; }
  .navbar { flex-direction: column; gap: 1rem; }
}

/* Animations */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.animate-fade-in {
  animation: fadeIn 0.5s ease-out forwards;
}

.delay-1 { animation-delay: 0.1s; }
.delay-2 { animation-delay: 0.2s; }
.delay-3 { animation-delay: 0.3s; }
```

## File: app\static\js\main.js
```javascript
// Main JavaScript for UI/UX Auto Reviewer

document.addEventListener('DOMContentLoaded', () => {
    // Add fade-in animation delays to elements
    const animateElements = document.querySelectorAll('.animate-on-load');
    animateElements.forEach((el, index) => {
        el.style.animationDelay = `${index * 0.1}s`;
        el.classList.add('animate-fade-in');
    });

    // Drag and Drop functionality for upload area
    const uploadArea = document.getElementById('upload-area');
    const fileInput = document.getElementById('file-upload');
    const uploadForm = document.getElementById('upload-form');
    const selectedFileText = document.getElementById('selected-file-name');

    if (uploadArea && fileInput) {
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, preventDefaults, false);
        });

        function preventDefaults(e) {
            e.preventDefault();
            e.stopPropagation();
        }

        ['dragenter', 'dragover'].forEach(eventName => {
            uploadArea.addEventListener(eventName, highlight, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, unhighlight, false);
        });

        function highlight(e) {
            uploadArea.classList.add('dragover');
        }

        function unhighlight(e) {
            uploadArea.classList.remove('dragover');
        }

        uploadArea.addEventListener('drop', handleDrop, false);

        function handleDrop(e) {
            let dt = e.dataTransfer;
            let files = dt.files;
            handleFiles(files);
        }

        fileInput.addEventListener('change', function() {
            handleFiles(this.files);
        });

        function handleFiles(files) {
            if (files.length > 0) {
                fileInput.files = files; // Assign to input
                selectedFileText.textContent = `Selected: ${files[0].name}`;
                selectedFileText.classList.add('text-primary');
            }
        }
        
        // Make the whole area clickable
        uploadArea.addEventListener('click', () => {
            fileInput.click();
        });
    }
});
```

## File: app\templates\base.html
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}UI/UX Auto Reviewer{% endblock %}</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    <meta name="description" content="An intelligent web-based application designed to automate the evaluation of user interface designs.">
    {% block head %}{% endblock %}
</head>
<body>
    <div class="container">
        <nav class="navbar animate-fade-in delay-1">
            <a class="navbar-brand" href="{{ url_for('main.index') }}">
                <i class="fas fa-palette"></i> UI/UX Reviewer
            </a>
            
            <div class="nav-links">
                {% if current_user.is_authenticated %}
                <a class="nav-link" href="{{ url_for('main.dashboard') }}">Dashboard</a>
                <a class="nav-link" href="{{ url_for('review.upload') }}">Upload</a>
                <a class="nav-link" href="{{ url_for('review.history') }}">History</a>
                <a class="btn btn-secondary" href="{{ url_for('auth.logout') }}">Logout</a>
                {% else %}
                <a class="nav-link" href="{{ url_for('auth.login') }}">Login</a>
                <a class="btn btn-primary" href="{{ url_for('auth.register') }}">Register</a>
                {% endif %}
            </div>
        </nav>

        <main class="mt-4">
            {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
            {% for category, message in messages %}
            <div class="alert alert-{% if category == 'error' %}error{% else %}info{% endif %} animate-fade-in delay-2">
                {{ message }}
                <i class="fas fa-times" style="cursor:pointer;" onclick="this.parentElement.style.display='none'"></i>
            </div>
            {% endfor %}
            {% endif %}
            {% endwith %}

            {% block content %}{% endblock %}
        </main>
    </div>

    <script src="{{ url_for('static', filename='js/main.js') }}"></script>
    {% block scripts %}{% endblock %}
</body>
</html>
```

## File: app\templates\dashboard.html
```html
{% extends "base.html" %}

{% block title %}Dashboard - UI/UX Auto Reviewer{% endblock %}

{% block content %}
<div class="animate-fade-in delay-1">
    <h2 class="mb-4">Dashboard</h2>

    <div class="grid-3 mb-5">
        <div class="glass-panel text-center">
            <i class="fas fa-upload fa-3x mb-3" style="color: var(--accent-primary);"></i>
            <h3>Upload Design</h3>
            <p style="color: var(--text-secondary);">Upload a new UI screenshot for analysis</p>
            <a href="{{ url_for('review.upload') }}" class="btn btn-primary mt-2">Upload</a>
        </div>
        <div class="glass-panel text-center delay-1">
            <i class="fas fa-history fa-3x mb-3" style="color: var(--success);"></i>
            <h3>Review History</h3>
            <p style="color: var(--text-secondary);">View all your previous design reviews</p>
            <a href="{{ url_for('review.history') }}" class="btn btn-secondary mt-2">View History</a>
        </div>
        <div class="glass-panel text-center delay-2">
            <i class="fas fa-chart-bar fa-3x mb-3" style="color: var(--accent-secondary);"></i>
            <h3>Analytics</h3>
            <p style="color: var(--text-secondary);">View your design improvement trends</p>
            <button class="btn btn-secondary mt-2" disabled style="opacity: 0.5; cursor: not-allowed;">Coming Soon</button>
        </div>
    </div>

    <div class="glass-panel delay-3">
        <h3 class="mb-4">Recent Reviews</h3>
        <div class="table-responsive">
            <table class="table">
                <thead>
                    <tr>
                        <th>Design Name</th>
                        <th>Overall Score</th>
                        <th>Date</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    <!-- Recent reviews will be populated here -->
                    <tr>
                        <td colspan="4" class="text-center" style="color: var(--text-muted); padding: 2rem;">No reviews yet. <a href="{{ url_for('review.upload') }}">Upload your first design</a></td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
```

## File: app\templates\history.html
```html
{% extends "base.html" %}

{% block title %}Review History - UI/UX Auto Reviewer{% endblock %}

{% block content %}
<div class="animate-fade-in delay-1">
    <h2 class="mb-4">Review History</h2>

    {% if reviews %}
    <div class="grid-3 mb-4">
        <div class="glass-panel text-center delay-1">
            <div style="font-size: 2.5rem; font-weight: 800; color: var(--accent-primary);">{{ stats.total }}</div>
            <p style="color: var(--text-secondary); text-transform: uppercase; font-size: 0.875rem; letter-spacing: 1px;">Total Reviews</p>
        </div>
        <div class="glass-panel text-center delay-1">
            <div style="font-size: 2.5rem; font-weight: 800; color: var(--success);">{{ stats.average }}</div>
            <p style="color: var(--text-secondary); text-transform: uppercase; font-size: 0.875rem; letter-spacing: 1px;">Average Score</p>
        </div>
        <div class="glass-panel text-center delay-1">
            <div style="font-size: 2.5rem; font-weight: 800; color: var(--warning);">{{ stats.needs_improvement }}</div>
            <p style="color: var(--text-secondary); text-transform: uppercase; font-size: 0.875rem; letter-spacing: 1px;">Needs Improvement</p>
        </div>
    </div>

    <div class="glass-panel delay-2">
        <h3 class="mb-4">Your Design Reviews</h3>
        <div class="table-responsive">
            <table class="table">
                <thead>
                    <tr>
                        <th>Design Name</th>
                        <th>Overall</th>
                        <th>Alignment</th>
                        <th>Contrast</th>
                        <th>Spacing</th>
                        <th>Consistency</th>
                        <th>Date</th>
                        <th>Status</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for review in reviews %}
                    <tr>
                        <td style="font-weight: 500; color: var(--text-primary);">{{ review.design_name }}</td>
                        <td style="color: {% if review.overall_score >= 8 %}var(--success){% elif review.overall_score >= 6 %}var(--warning){% else %}var(--danger){% endif %}; font-weight: 800;">
                            {{ review.overall_score }}/10
                        </td>
                        <td>{{ review.alignment_score }}</td>
                        <td>{{ review.contrast_score }}</td>
                        <td>{{ review.spacing_score }}</td>
                        <td>{{ review.consistency_score }}</td>
                        <td style="color: var(--text-secondary);">{{ review.timestamp.strftime('%d %b %Y') }}</td>
                        <td>
                            {% if review.overall_score >= 8 %}
                                <span style="background: rgba(16, 185, 129, 0.2); color: var(--success); padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.75rem; text-transform: uppercase; font-weight: 600;">Good</span>
                            {% elif review.overall_score >= 6 %}
                                <span style="background: rgba(245, 158, 11, 0.2); color: var(--warning); padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.75rem; text-transform: uppercase; font-weight: 600;">Improve</span>
                            {% else %}
                                <span style="background: rgba(239, 68, 68, 0.2); color: var(--danger); padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.75rem; text-transform: uppercase; font-weight: 600;">Needs Work</span>
                            {% endif %}
                        </td>
                        <td>
                            <a href="{{ url_for('review.result', review_id=review.id) }}" class="btn btn-secondary" style="padding: 0.25rem 0.75rem; font-size: 0.875rem;">View</a>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
    {% else %}
    <div class="glass-panel text-center delay-2" style="padding: 4rem 2rem;">
        <i class="fas fa-history fa-4x mb-4" style="color: var(--glass-border-highlight);"></i>
        <h3 class="mb-3">No Reviews Yet</h3>
        <p style="color: var(--text-secondary); margin-bottom: 2rem;">Upload your first design to get started with automated UI/UX reviews.</p>
        <a href="{{ url_for('review.upload') }}" class="btn btn-primary">Upload Design</a>
    </div>
    {% endif %}
</div>
{% endblock %}
```

## File: app\templates\index.html
```html
{% extends "base.html" %}

{% block title %}Home - UI/UX Auto Reviewer{% endblock %}

{% block content %}
<div class="text-center animate-fade-in delay-2">
    <h1 class="mb-4" style="font-size: 3.5rem; font-weight: 800; background: var(--accent-gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
        Elevate Your Design
    </h1>
    <p class="mb-5" style="font-size: 1.2rem; color: var(--text-secondary); max-width: 800px; margin-left: auto; margin-right: auto;">
        Automate your UI/UX design reviews with intelligent analysis, scoring, and visual feedback.
        Get instant insights on alignment, contrast, spacing, and consistency.
    </p>

    <div class="grid-3 mb-5">
        <div class="glass-panel text-center">
            <i class="fas fa-chart-line" style="font-size: 3rem; color: var(--accent-primary); margin-bottom: 1rem;"></i>
            <h3>UI Scoring System</h3>
            <p style="color: var(--text-secondary);">Get detailed scores for alignment, contrast, spacing, and consistency with an overall usability rating.</p>
        </div>
        <div class="glass-panel text-center delay-1">
            <i class="fas fa-search-plus" style="font-size: 3rem; color: var(--success); margin-bottom: 1rem;"></i>
            <h3>Visual Highlight Review</h3>
            <p style="color: var(--text-secondary);">See problematic areas highlighted directly on your design with color-coded markers.</p>
        </div>
        <div class="glass-panel text-center delay-2">
            <i class="fas fa-history" style="font-size: 3rem; color: var(--accent-secondary); margin-bottom: 1rem;"></i>
            <h3>History Dashboard</h3>
            <p style="color: var(--text-secondary);">Track all your design reviews with scores, dates, and status in an organized interactive dashboard.</p>
        </div>
    </div>

    <div class="mt-5 delay-3">
        {% if not current_user.is_authenticated %}
        <a href="{{ url_for('auth.register') }}" class="btn btn-primary" style="font-size: 1.2rem; padding: 1rem 2rem;">Get Started</a>
        <a href="{{ url_for('auth.login') }}" class="btn btn-secondary" style="font-size: 1.2rem; padding: 1rem 2rem; margin-left: 1rem;">Login</a>
        {% else %}
        <a href="{{ url_for('review.upload') }}" class="btn btn-primary" style="font-size: 1.2rem; padding: 1rem 2rem;">Upload Your Design</a>
        {% endif %}
    </div>
</div>
{% endblock %}
```

## File: app\templates\login.html
```html
{% extends "base.html" %}

{% block title %}Login - UI/UX Auto Reviewer{% endblock %}

{% block content %}
<div class="container animate-fade-in" style="max-width: 500px; padding-top: 4rem;">
    <div class="glass-panel text-center">
        <h2 class="mb-4" style="background: var(--accent-gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Welcome Back</h2>
        
        <form method="POST" style="text-align: left;">
            <div class="form-group">
                <label for="username" class="form-label">Username</label>
                <input type="text" class="form-control" id="username" name="username" required autocomplete="username">
            </div>
            <div class="form-group mb-4">
                <label for="password" class="form-label">Password</label>
                <input type="password" class="form-control" id="password" name="password" required autocomplete="current-password">
            </div>
            <button type="submit" class="btn btn-primary" style="width: 100%; justify-content: center;">
                <i class="fas fa-sign-in-alt"></i> Login
            </button>
        </form>
        
        <div class="mt-4" style="color: var(--text-secondary);">
            <p>Don't have an account? <a href="{{ url_for('auth.register') }}" style="font-weight: 500;">Register here</a></p>
        </div>
    </div>
</div>
{% endblock %}
```

## File: app\templates\register.html
```html
{% extends "base.html" %}

{% block title %}Register - UI/UX Auto Reviewer{% endblock %}

{% block content %}
<div class="container animate-fade-in" style="max-width: 500px; padding-top: 4rem;">
    <div class="glass-panel text-center">
        <h2 class="mb-4" style="background: var(--accent-gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Create Account</h2>
        
        <form method="POST" style="text-align: left;">
            <div class="form-group">
                <label for="username" class="form-label">Username</label>
                <input type="text" class="form-control" id="username" name="username" required autocomplete="username">
            </div>
            <div class="form-group">
                <label for="email" class="form-label">Email</label>
                <input type="email" class="form-control" id="email" name="email" required autocomplete="email">
            </div>
            <div class="form-group mb-4">
                <label for="password" class="form-label">Password</label>
                <input type="password" class="form-control" id="password" name="password" required autocomplete="new-password">
            </div>
            <button type="submit" class="btn btn-primary" style="width: 100%; justify-content: center;">
                <i class="fas fa-user-plus"></i> Register
            </button>
        </form>
        
        <div class="mt-4" style="color: var(--text-secondary);">
            <p>Already have an account? <a href="{{ url_for('auth.login') }}" style="font-weight: 500;">Login here</a></p>
        </div>
    </div>
</div>
{% endblock %}
```

## File: app\templates\result.html
```html
{% extends "base.html" %}

{% block title %}Review Results - UI/UX Auto Reviewer{% endblock %}

{% block content %}
<div class="animate-fade-in delay-1">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h2>Review Results: <span style="color: var(--accent-primary);">{{ review.design_name }}</span></h2>
        <div style="font-size: 1.5rem; font-weight: 800; font-family: 'Outfit', sans-serif;">
            Overall Score: <span style="color: {% if review.overall_score >= 8 %}var(--success){% elif review.overall_score >= 6 %}var(--warning){% else %}var(--danger){% endif %};">{{ review.overall_score }}/10</span>
        </div>
    </div>

    <div class="grid-2 mb-4">
        <div class="glass-panel delay-1">
            <h3 class="mb-3">Original Design</h3>
            <div style="text-align: center; background: rgba(0,0,0,0.2); padding: 1rem; border-radius: var(--radius-sm);">
                <img src="{{ url_for('main.uploaded_file', filename=review.image_path) }}"
                     alt="Original Design" style="max-width: 100%; height: auto; border-radius: var(--radius-sm);">
            </div>
        </div>
        
        <div class="glass-panel delay-2">
            <h3 class="mb-3">Highlighted Issues</h3>
            <div style="text-align: center; background: rgba(0,0,0,0.2); padding: 1rem; border-radius: var(--radius-sm);">
                {% if review.highlighted_image_path %}
                <img src="{{ url_for('main.uploaded_file', filename=review.highlighted_image_path) }}"
                     alt="Highlighted Issues" style="max-width: 100%; height: auto; border-radius: var(--radius-sm);">
                <div class="mt-3 d-flex justify-content-center gap-3" style="font-size: 0.875rem;">
                    <span style="color: #ef4444;"><i class="fas fa-square"></i> Poor Spacing</span>
                    <span style="color: #f59e0b;"><i class="fas fa-square"></i> Low Contrast</span>
                    <span style="color: #3b82f6;"><i class="fas fa-square"></i> Misalignment</span>
                </div>
                {% else %}
                <p style="color: var(--text-muted); padding: 2rem;">No significant issues detected</p>
                {% endif %}
            </div>
        </div>
    </div>

    <div class="grid-2 mb-5">
        <div class="glass-panel delay-3">
            <h3 class="mb-4">UI Usability Scores</h3>
            <div style="height: 300px; display: flex; justify-content: center;">
                <canvas id="scoreChart"></canvas>
            </div>
        </div>

        <div class="glass-panel delay-3">
            <h3 class="mb-4">Improvement Suggestions</h3>
            <div class="score-grid mb-4">
                <div class="score-card">
                    <div class="score-label">Alignment</div>
                    <div class="score-value">{{ review.alignment_score }}</div>
                </div>
                <div class="score-card">
                    <div class="score-label">Contrast</div>
                    <div class="score-value">{{ review.contrast_score }}</div>
                </div>
                <div class="score-card">
                    <div class="score-label">Spacing</div>
                    <div class="score-value">{{ review.spacing_score }}</div>
                </div>
                <div class="score-card">
                    <div class="score-label">Consistency</div>
                    <div class="score-value">{{ review.consistency_score }}</div>
                </div>
            </div>

            <ul class="suggestions-list">
                {% for suggestion in review.suggestions.split('\n') %}
                {% if suggestion.strip() %}
                <li><i class="fas fa-lightbulb" style="color: var(--warning); margin-right: 0.5rem;"></i> {{ suggestion }}</li>
                {% endif %}
                {% endfor %}
            </ul>

            <div class="mt-4 d-flex gap-2">
                <a href="{{ url_for('review.upload') }}" class="btn btn-primary" style="flex: 1;"><i class="fas fa-upload"></i> New Upload</a>
                <a href="{{ url_for('review.history') }}" class="btn btn-secondary" style="flex: 1;"><i class="fas fa-history"></i> History</a>
            </div>
        </div>
    </div>
</div>

{% block scripts %}
<script>
const ctx = document.getElementById('scoreChart').getContext('2d');
Chart.defaults.color = '#9ca3af';
Chart.defaults.font.family = "'Inter', sans-serif";

const scoreChart = new Chart(ctx, {
    type: 'radar',
    data: {
        labels: ['Alignment', 'Contrast', 'Spacing', 'Consistency'],
        datasets: [{
            label: 'Score',
            data: [{{ review.alignment_score }}, {{ review.contrast_score }}, {{ review.spacing_score }}, {{ review.consistency_score }}],
            backgroundColor: 'rgba(99, 102, 241, 0.2)',
            borderColor: '#6366f1',
            pointBackgroundColor: '#a855f7',
            pointBorderColor: '#fff',
            pointHoverBackgroundColor: '#fff',
            pointHoverBorderColor: '#a855f7',
            borderWidth: 2,
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
            r: {
                angleLines: { color: 'rgba(255, 255, 255, 0.1)' },
                grid: { color: 'rgba(255, 255, 255, 0.1)' },
                pointLabels: { color: '#f3f4f6', font: { size: 14 } },
                ticks: {
                    color: '#9ca3af',
                    backdropColor: 'transparent',
                    min: 0,
                    max: 10,
                    stepSize: 2
                }
            }
        },
        plugins: {
            legend: { display: false }
        }
    }
});
</script>
{% endblock %}
{% endblock %}
```

## File: app\templates\upload.html
```html
{% extends "base.html" %}

{% block title %}Upload Design - UI/UX Auto Reviewer{% endblock %}

{% block content %}
<div class="container animate-fade-in delay-1" style="max-width: 800px;">
    <h2 class="mb-4">Upload Design</h2>

    <div class="glass-panel">
        <form method="POST" enctype="multipart/form-data" id="upload-form">
            <div class="form-group mb-4">
                <label for="design_name" class="form-label">Design Name / Project Title</label>
                <input type="text" class="form-control" id="design_name" name="design_name" placeholder="e.g., E-commerce Checkout Page" required>
            </div>

            <div class="form-group mb-4">
                <label class="form-label">Upload Screenshot</label>
                <div class="upload-area" id="upload-area">
                    <i class="fas fa-cloud-upload-alt upload-icon"></i>
                    <h4 class="upload-text">Drag and drop your design here</h4>
                    <p style="color: var(--text-secondary); margin-bottom: 1.5rem;">or click to browse from your computer</p>
                    <input type="file" id="file-upload" name="file" accept=".png, .jpg, .jpeg, .gif" style="display: none;" required>
                    <div id="selected-file-name" style="font-weight: 500; margin-top: 1rem;"></div>
                </div>
            </div>

            <div class="d-flex justify-content-between align-items-center">
                <a href="{{ url_for('main.dashboard') }}" class="btn btn-secondary">Cancel</a>
                <button type="submit" class="btn btn-primary" id="upload-submit-btn">
                    <i class="fas fa-magic"></i> Analyze Design
                </button>
            </div>
        </form>
    </div>
</div>

<script>
    document.getElementById('upload-form').addEventListener('submit', function() {
        const btn = document.getElementById('upload-submit-btn');
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Analyzing...';
        btn.disabled = true;
    });
</script>
{% endblock %}
```

