pip install -r ./requirements.txt

cd ./Project

python manage.py collectstatic --noinput
python manage.py migrate

python manage.py shell << EOF
from django.contrib.auth import get_user_model
from Api.models import Rol
try:
    for nombre in ["user", "admin"]:
        Rol.objects.get_or_create(nombre_rol=nombre)

    User = get_user_model()

    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            'universopop',
            'universo.pop226@gmail.com',
            'universopop226'
        )
except err:
    print("Datos fueron creados anteriormente")
EOF