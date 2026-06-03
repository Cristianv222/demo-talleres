# cron_reset.py
import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vpmotos.settings')
django.setup()

from django.core.management import call_command
from core.models import Sucursal

def reset_database():
    print("Iniciando reinicio de base de datos demo...")
    
    # Flush db
    call_command('flush', '--no-input')
    print("Base de datos limpia.")
    
    # Run seed script
    print("Ejecutando seed_demo_data.py...")
    try:
        with open('seed_demo_data.py', 'r', encoding='utf-8') as f:
            code = f.read()
            exec(code, globals())
        print("Datos semilla sembrados con éxito.")
    except Exception as e:
        print(f"Error al sembrar datos semilla: {e}")
    
    # Update sucursal name
    s = Sucursal.objects.filter(nombre='VPMOTOS Matriz').first()
    if s:
        s.nombre = 'OPENMOTORS Matriz'
        s.save()
        print("Sucursal principal actualizada a OPENMOTORS Matriz.")
    else:
        # En caso de que se haya creado genérica
        s_gen = Sucursal.objects.first()
        if s_gen and s_gen.nombre != 'OPENMOTORS Matriz':
            s_gen.nombre = 'OPENMOTORS Matriz'
            s_gen.save()
            print(f"Sucursal principal renombrada a OPENMOTORS Matriz.")
            
    # Set next reset file
    media_dir = 'media'
    if not os.path.exists(media_dir):
        os.makedirs(media_dir)
        
    next_reset = datetime.now() + timedelta(days=4)
    with open(os.path.join(media_dir, 'next_reset.txt'), 'w', encoding='utf-8') as f:
        f.write(next_reset.isoformat())
    print(f"Próximo reinicio programado para: {next_reset}")

if __name__ == '__main__':
    reset_database()
