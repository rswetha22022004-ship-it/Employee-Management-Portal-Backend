import qrcode
import io
from django.core.files.base import ContentFile

def generate_employee_qr(employee):
    """Generate a QR code image for the given Employee instance and save it."""
    data = (
        f"Employee ID : {employee.employee_id}\n"
        f"Name        : {employee.first_name} {employee.last_name}\n"
        f"Email       : {employee.email}\n"
        f"Phone       : {employee.phone}\n"
        f"Department  : {employee.department}\n"
        f"Designation : {employee.designation}\n"
        f"Joined      : {employee.date_of_join}"
    )

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color='black', back_color='white')
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)

    filename = f"qr_{employee.employee_id}.png"
    employee.qr_code.save(filename, ContentFile(buffer.read()), save=True)
