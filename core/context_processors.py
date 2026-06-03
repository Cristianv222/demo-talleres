"""
Context processors para agregar información de sucursales
a todos los templates
"""


def sucursal_actual(request):
    """
    Context processor que agrega información de la sucursal actual
    a todos los templates. En modo esquema único, siempre busca la principal.
    """
    context = {
        'sucursal_actual': None,
        'es_admin_general': False,
        'puede_cambiar_sucursal': False,
        'nombre_sucursal': 'Matriz',
        'codigo_sucursal': 'MATRIZ',
    }
    
    # Solo procesar si el usuario está autenticado
    if not request.user.is_authenticated:
        return context
    
    # En modo sucursal única, la sucursal actual es siempre la principal
    from core.models import Sucursal
    try:
        sucursal = Sucursal.get_sucursal_principal()
        if sucursal:
            context['sucursal_actual'] = sucursal
            context['nombre_sucursal'] = sucursal.nombre_corto
            context['codigo_sucursal'] = sucursal.codigo
    except Exception:
        pass

    # MantenerFlags de compatibilidad
    if request.user.is_superuser or getattr(request.user, 'puede_ver_todas_sucursales', False):
        context['es_admin_general'] = True
    
    return context


def demo_reset_info(request):
    """
    Agrega información del reinicio automático de la demo a todos los templates
    """
    import os
    from datetime import datetime, timedelta
    from django.conf import settings
    
    media_dir = os.path.join(settings.BASE_DIR, 'media')
    reset_file = os.path.join(media_dir, 'next_reset.txt')
    
    if not os.path.exists(media_dir):
        try:
            os.makedirs(media_dir)
        except Exception:
            pass
        
    next_reset = None
    if not os.path.exists(reset_file):
        next_reset = datetime.now() + timedelta(days=4)
        try:
            with open(reset_file, 'w', encoding='utf-8') as f:
                f.write(next_reset.isoformat())
        except Exception:
            pass
    else:
        try:
            with open(reset_file, 'r', encoding='utf-8') as f:
                dt_str = f.read().strip()
                next_reset = datetime.fromisoformat(dt_str)
        except Exception:
            next_reset = datetime.now() + timedelta(days=4)
            
    # Calcular tiempo restante
    if next_reset:
        ahora = datetime.now()
        if ahora > next_reset:
            tiempo_restante_str = "Pendiente de reinicio"
        else:
            diff = next_reset - ahora
            dias_restantes = diff.days
            horas_restantes = diff.seconds // 3600
            minutos_restantes = (diff.seconds % 3600) // 60
            
            parts = []
            if dias_restantes > 0:
                parts.append(f"{dias_restantes} d")
            if horas_restantes > 0:
                parts.append(f"{horas_restantes} h")
            if minutos_restantes > 0 or len(parts) == 0:
                parts.append(f"{minutos_restantes} m")
                
            tiempo_restante_str = " ".join(parts)
    else:
        tiempo_restante_str = "N/A"
        
    return {
        'demo_modo': True,
        'demo_tiempo_restante': tiempo_restante_str
    }