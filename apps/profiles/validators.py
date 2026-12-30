from django.core.exceptions import ValidationError
from PIL import Image


MAX_PROFILE_IMAGE_SIZE = 5 * 1024 * 1024
MAX_PROFILE_IMAGE_DIMENSION = 4096


def validate_profile_image(image):
    """Reject oversized or excessively large profile images."""
    if image.size > MAX_PROFILE_IMAGE_SIZE:
        raise ValidationError("Profile images must be 5 MB or smaller.")

    current_position = image.tell() if hasattr(image, "tell") else 0
    try:
        image.seek(0)
        image_file = Image.open(image)
        width, height = image_file.size
        image_file.verify()
    except (OSError, ValueError, Image.DecompressionBombError):
        raise ValidationError("Upload a valid image file.")
    finally:
        try:
            image.seek(current_position)
        except (AttributeError, OSError):
            pass

    if width > MAX_PROFILE_IMAGE_DIMENSION or height > MAX_PROFILE_IMAGE_DIMENSION:
        raise ValidationError("Image dimensions must not exceed 4096 × 4096 pixels.")
