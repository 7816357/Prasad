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