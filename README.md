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