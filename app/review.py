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