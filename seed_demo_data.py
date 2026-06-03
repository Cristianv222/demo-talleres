import sys
from decimal import Decimal
from django.utils import timezone
from datetime import date, timedelta
from inventario.models import CategoriaProducto, Marca, Producto
from clientes.models import Cliente
from taller.models import EspecialidadTecnica, CategoriaServicio, Tecnico, TipoServicio, OrdenTrabajo, ServicioOrden, RepuestoOrden
from django.contrib.auth import get_user_model

User = get_user_model()
admin_user = User.objects.filter(is_superuser=True).first()
if not admin_user:
    print("Error: Se necesita un superusuario para asociar los registros.")
    sys.exit(1)

print("Iniciando la inserción de datos de prueba para el Demo...")

# 1. Marcas
marcas_nombres = ['Motul', 'Brembo', 'Yamaha', 'Honda', 'Michelin', 'NGK']
marcas = {}
for m_nombre in marcas_nombres:
    marca, _ = Marca.objects.get_or_create(nombre=m_nombre, defaults={'activa': True})
    marcas[m_nombre] = marca
print(f"Marcas configuradas: {len(marcas)}")

# 2. Categorías de Producto
cat_lub, _ = CategoriaProducto.objects.get_or_create(
    codigo='LUB',
    defaults={'nombre': 'Lubricantes', 'porcentaje_ganancia': Decimal('20.00'), 'activa': True}
)
cat_fre, _ = CategoriaProducto.objects.get_or_create(
    codigo='FRE',
    defaults={'nombre': 'Frenos', 'porcentaje_ganancia': Decimal('25.00'), 'activa': True}
)
cat_tra, _ = CategoriaProducto.objects.get_or_create(
    codigo='TRA',
    defaults={'nombre': 'Transmisión', 'porcentaje_ganancia': Decimal('15.00'), 'activa': True}
)
cat_mot, _ = CategoriaProducto.objects.get_or_create(
    codigo='MOT',
    defaults={'nombre': 'Motor', 'porcentaje_ganancia': Decimal('30.00'), 'activa': True}
)
cat_acc, _ = CategoriaProducto.objects.get_or_create(
    codigo='ACC',
    defaults={'nombre': 'Accesorios', 'porcentaje_ganancia': Decimal('18.00'), 'activa': True}
)
print("Categorías de producto configuradas.")

# 3. Productos (Repuestos)
productos_data = [
    {
        'nombre': 'Aceite Motul 7100 10W40 4T (1L)',
        'categoria': cat_lub,
        'marca': marcas['Motul'],
        'codigo_unico': 'MOT710010W40',
        'precio_compra': Decimal('12.50'),
        'precio_venta': Decimal('18.50'),
        'stock_actual': Decimal('45.00'),
        'stock_minimo': Decimal('10.00'),
        'ubicacion_almacen': 'Estante A-1'
    },
    {
        'nombre': 'Pastillas de Freno Brembo Carbon Ceramic',
        'categoria': cat_fre,
        'marca': marcas['Brembo'],
        'codigo_unico': 'BREMBO-CC-01',
        'precio_compra': Decimal('18.00'),
        'precio_venta': Decimal('29.90'),
        'stock_actual': Decimal('20.00'),
        'stock_minimo': Decimal('5.00'),
        'ubicacion_almacen': 'Caja Frenos B-3'
    },
    {
        'nombre': 'Cadena de Transmisión Yamaha FZ16 D.I.D',
        'categoria': cat_tra,
        'marca': marcas['Yamaha'],
        'codigo_unico': 'DID-FZ16-520',
        'precio_compra': Decimal('25.00'),
        'precio_venta': Decimal('39.00'),
        'stock_actual': Decimal('15.00'),
        'stock_minimo': Decimal('3.00'),
        'ubicacion_almacen': 'Repisas C-2'
    },
    {
        'nombre': 'Bujía NGK Iridium CR9EIX',
        'categoria': cat_mot,
        'marca': marcas['NGK'],
        'codigo_unico': 'NGK-CR9EIX',
        'precio_compra': Decimal('6.00'),
        'precio_venta': Decimal('11.50'),
        'stock_actual': Decimal('60.00'),
        'stock_minimo': Decimal('15.00'),
        'ubicacion_almacen': 'Gavetero D-1'
    },
    {
        'nombre': 'Llanta Michelin Pilot Street 130/70-17',
        'categoria': cat_acc,
        'marca': marcas['Michelin'],
        'codigo_unico': 'MICH-PS-13070',
        'precio_compra': Decimal('45.00'),
        'precio_venta': Decimal('68.00'),
        'stock_actual': Decimal('8.00'),
        'stock_minimo': Decimal('2.00'),
        'ubicacion_almacen': 'Estante Llantas'
    }
]

for p_data in productos_data:
    p, created = Producto.objects.update_or_create(
        codigo_unico=p_data['codigo_unico'],
        defaults={
            'nombre': p_data['nombre'],
            'categoria': p_data['categoria'],
            'marca': p_data['marca'],
            'precio_compra': p_data['precio_compra'],
            'precio_venta': p_data['precio_venta'],
            'stock_actual': p_data['stock_actual'],
            'stock_minimo': p_data['stock_minimo'],
            'ubicacion_almacen': p_data['ubicacion_almacen'],
            'activo': True
        }
    )
print("Productos e Inventario configurados.")

# 4. Especialidades Técnicas
esp_prev, _ = EspecialidadTecnica.objects.get_or_create(nombre='Mecánica Preventiva', defaults={'activa': True})
esp_elec, _ = EspecialidadTecnica.objects.get_or_create(nombre='Sistema Eléctrico', defaults={'activa': True})
esp_iny, _ = EspecialidadTecnica.objects.get_or_create(nombre='Inyección Electrónica', defaults={'activa': True})
esp_trans, _ = EspecialidadTecnica.objects.get_or_create(nombre='Transmisión y Embrague', defaults={'activa': True})
print("Especialidades técnicas configuradas.")

# 5. Categorías de Servicio
cats_servicios = [
    {'codigo': 'MNT', 'nombre': 'Mantenimiento General', 'color': '#28a745'},
    {'codigo': 'REP', 'nombre': 'Reparaciones Técnicas', 'color': '#ffc107'},
    {'codigo': 'DIA', 'nombre': 'Diagnóstico y Electrónica', 'color': '#17a2b8'}
]
cats_serv = {}
for cs_data in cats_servicios:
    cs, _ = CategoriaServicio.objects.get_or_create(
        codigo=cs_data['codigo'],
        defaults={'nombre': cs_data['nombre'], 'color': cs_data['color'], 'activa': True}
    )
    cats_serv[cs_data['codigo']] = cs
print("Categorías de servicios configuradas.")

# 6. Tipos de Servicio (Servicios del taller)
servicios_taller_data = [
    {
        'codigo': 'SERV-MNT-EXPRESS',
        'nombre': 'Mantenimiento Express (Cambio Aceite/Filtro)',
        'categoria': cats_serv['MNT'],
        'precio': Decimal('15.00'),
        'tiempo_estimado_horas': Decimal('0.50'),
        'nivel_dificultad': 'BASICO'
    },
    {
        'codigo': 'SERV-MNT-COMPLETO',
        'nombre': 'Afinamiento Completo & Limpieza Inyectores',
        'categoria': cats_serv['MNT'],
        'precio': Decimal('45.00'),
        'tiempo_estimado_horas': Decimal('3.00'),
        'nivel_dificultad': 'AVANZADO',
        'requiere_especialidad': esp_iny
    },
    {
        'codigo': 'SERV-DIA-COMP',
        'nombre': 'Diagnóstico Computarizado OBD2',
        'categoria': cats_serv['DIA'],
        'precio': Decimal('20.00'),
        'tiempo_estimado_horas': Decimal('1.00'),
        'nivel_dificultad': 'INTERMEDIO',
        'requiere_especialidad': esp_elec
    },
    {
        'codigo': 'SERV-REP-ARRAS',
        'nombre': 'Reemplazo de Kit de Arrastre',
        'categoria': cats_serv['REP'],
        'precio': Decimal('25.00'),
        'tiempo_estimado_horas': Decimal('1.50'),
        'nivel_dificultad': 'INTERMEDIO',
        'requiere_especialidad': esp_trans
    }
]

tipos_servicio = {}
for s_data in servicios_taller_data:
    s, _ = TipoServicio.objects.get_or_create(
        codigo=s_data['codigo'],
        defaults={
            'nombre': s_data['nombre'],
            'categoria': s_data['categoria'],
            'precio': s_data['precio'],
            'tiempo_estimado_horas': s_data['tiempo_estimado_horas'],
            'nivel_dificultad': s_data['nivel_dificultad'],
            'requiere_especialidad': s_data.get('requiere_especialidad'),
            'activo': True
        }
    )
    tipos_servicio[s_data['codigo']] = s
print("Tipos de servicio configurados.")

# 7. Técnicos
tecnicos_data = [
    {
        'nombres': 'Carlos',
        'apellidos': 'Mendoza',
        'identificacion': '1718192021',
        'tipo_identificacion': 'CEDULA',
        'celular': '0998877665',
        'email': 'carlos.m@vpmotos.com',
        'fecha_ingreso': date.today() - timedelta(days=365),
        'porcentaje_comision': Decimal('10.00'),
        'salario_base': Decimal('460.00'),
        'especialidades_list': [esp_prev, esp_elec]
    },
    {
        'nombres': 'Luis',
        'apellidos': 'Ramírez',
        'identificacion': '1728293031',
        'tipo_identificacion': 'CEDULA',
        'celular': '0995544332',
        'email': 'luis.r@vpmotos.com',
        'fecha_ingreso': date.today() - timedelta(days=180),
        'porcentaje_comision': Decimal('12.00'),
        'salario_base': Decimal('500.00'),
        'especialidades_list': [esp_iny, esp_trans]
    }
]

tecnicos = []
for t_data in tecnicos_data:
    t, created = Tecnico.objects.get_or_create(
        identificacion=t_data['identificacion'],
        defaults={
            'nombres': t_data['nombres'],
            'apellidos': t_data['apellidos'],
            'tipo_identificacion': t_data['tipo_identificacion'],
            'celular': t_data['celular'],
            'email': t_data['email'],
            'fecha_ingreso': t_data['fecha_ingreso'],
            'porcentaje_comision': t_data['porcentaje_comision'],
            'salario_base': t_data['salario_base'],
            'estado': 'ACTIVO',
            'activo': True
        }
    )
    if created or t.especialidades.count() == 0:
        t.especialidades.set(t_data['especialidades_list'])
        t.save()
    tecnicos.append(t)
print("Técnicos del taller configurados.")

# 8. Clientes
clientes_data = [
    {
        'nombres': 'Juan',
        'apellidos': 'Pérez',
        'identificacion': '1718192033',
        'tipo_identificacion': 'CEDULA',
        'celular': '0987654321',
        'email': 'juan.perez@gmail.com',
        'direccion': 'Av. Amazonas N24-45',
        'ciudad': 'Quito',
        'provincia': 'Pichincha'
    },
    {
        'nombres': 'María',
        'apellidos': 'Rodríguez',
        'identificacion': '1728293044',
        'tipo_identificacion': 'CEDULA',
        'celular': '0991234567',
        'email': 'maria.rod@outlook.com',
        'direccion': 'Plaza de Toros y Colectora',
        'ciudad': 'Quito',
        'provincia': 'Pichincha'
    },
    {
        'nombres': 'Andrés',
        'apellidos': 'Falconi',
        'identificacion': '1738394055',
        'tipo_identificacion': 'CEDULA',
        'celular': '0999998888',
        'email': 'andres.falconi@hotmail.com',
        'direccion': 'Panamericana Norte Km 12',
        'ciudad': 'Cayambe',
        'provincia': 'Pichincha'
    }
]

clientes = []
for c_data in clientes_data:
    c, _ = Cliente.objects.update_or_create(
        identificacion=c_data['identificacion'],
        defaults={
            'nombres': c_data['nombres'],
            'apellidos': c_data['apellidos'],
            'tipo_identificacion': c_data['tipo_identificacion'],
            'celular': c_data['celular'],
            'email': c_data['email'],
            'direccion': c_data['direccion'],
            'ciudad': c_data['ciudad'],
            'provincia': c_data['provincia'],
            'activo': True
        }
    )
    clientes.append(c)
print("Clientes configurados.")

# 9. Órdenes de Trabajo de prueba
# Orden 1: En Proceso (Yamaha FZ25)
orden1, created1 = OrdenTrabajo.objects.get_or_create(
    moto_placa='PDH-1234',
    estado='EN_PROCESO',
    defaults={
        'cliente': clientes[0],
        'moto_marca': 'Yamaha',
        'moto_modelo': 'FZ25',
        'moto_cilindraje': '250cc',
        'moto_color': 'Negro Mate',
        'moto_año': '2023',
        'tecnico_principal': tecnicos[0],
        'motivo_ingreso': 'Falla eléctrica intermitente y necesita cambio de aceite y bujía.',
        'diagnostico_inicial': 'Batería con carga aceptable. Posible falla en bujía o capuchón. Aceite degradado.',
        'prioridad': 'ALTA',
        'kilometraje_entrada': 12500,
        'nivel_combustible': '1/2',
        'usuario_creacion': admin_user
    }
)
if created1 or orden1.servicios.count() == 0:
    ServicioOrden.objects.create(
        orden=orden1,
        tipo_servicio=tipos_servicio['SERV-MNT-EXPRESS'],
        tiempo_estimado=Decimal('0.50'),
        precio_servicio=Decimal('15.00'),
        tecnico_asignado=tecnicos[0]
    )
    ServicioOrden.objects.create(
        orden=orden1,
        tipo_servicio=tipos_servicio['SERV-DIA-COMP'],
        tiempo_estimado=Decimal('1.00'),
        precio_servicio=Decimal('20.00'),
        tecnico_asignado=tecnicos[0]
    )
    # Agregar repuesto
    p_aceite = Producto.objects.get(codigo_unico='MOT710010W40')
    RepuestoOrden.objects.create(
        orden=orden1,
        producto=p_aceite,
        nombre_personalizado=p_aceite.nombre,
        cantidad=1,
        precio_unitario=Decimal('18.50'),
        subtotal=Decimal('18.50')
    )
    orden1.actualizar_precios()

# Orden 2: Completada (Honda CB190R)
orden2, created2 = OrdenTrabajo.objects.get_or_create(
    moto_placa='QW-9876',
    estado='COMPLETADO',
    defaults={
        'cliente': clientes[1],
        'moto_marca': 'Honda',
        'moto_modelo': 'CB190R',
        'moto_cilindraje': '190cc',
        'moto_color': 'Rojo Repsol',
        'moto_año': '2022',
        'tecnico_principal': tecnicos[1],
        'motivo_ingreso': 'Desgaste en kit de arrastre y pastillas de freno traseras desgastadas.',
        'diagnostico_inicial': 'Requiere cambio inmediato de kit de arrastre y pastillas traseras.',
        'trabajo_realizado': 'Se realiza el reemplazo de kit de arrastre DID y pastillas Brembo traseras.',
        'prioridad': 'NORMAL',
        'kilometraje_entrada': 24800,
        'nivel_combustible': '1/4',
        'usuario_creacion': admin_user
    }
)
if created2 or orden2.servicios.count() == 0:
    ServicioOrden.objects.create(
        orden=orden2,
        tipo_servicio=tipos_servicio['SERV-REP-ARRAS'],
        tiempo_estimado=Decimal('1.50'),
        precio_servicio=Decimal('25.00'),
        tecnico_asignado=tecnicos[1],
        completado=True
    )
    p_pastillas = Producto.objects.get(codigo_unico='BREMBO-CC-01')
    p_cadena = Producto.objects.get(codigo_unico='DID-FZ16-520')
    
    RepuestoOrden.objects.create(
        orden=orden2,
        producto=p_pastillas,
        nombre_personalizado=p_pastillas.nombre,
        cantidad=1,
        precio_unitario=Decimal('29.90'),
        subtotal=Decimal('29.90')
    )
    RepuestoOrden.objects.create(
        orden=orden2,
        producto=p_cadena,
        nombre_personalizado=p_cadena.nombre,
        cantidad=1,
        precio_unitario=Decimal('39.00'),
        subtotal=Decimal('39.00')
    )
    orden2.actualizar_precios()

# Orden 3: Pendiente (KTM Duke 390)
orden3, created3 = OrdenTrabajo.objects.get_or_create(
    moto_placa='ABC-0987',
    estado='PENDIENTE',
    defaults={
        'cliente': clientes[2],
        'moto_marca': 'KTM',
        'moto_modelo': 'Duke 390',
        'moto_cilindraje': '373cc',
        'moto_color': 'Naranja',
        'moto_año': '2024',
        'tecnico_principal': tecnicos[1],
        'motivo_ingreso': 'Afinamiento completo por tironeos a altas RPM.',
        'prioridad': 'URGENTE',
        'kilometraje_entrada': 8900,
        'nivel_combustible': 'LLENO',
        'usuario_creacion': admin_user
    }
)
if created3 or orden3.servicios.count() == 0:
    ServicioOrden.objects.create(
        orden=orden3,
        tipo_servicio=tipos_servicio['SERV-MNT-COMPLETO'],
        tiempo_estimado=Decimal('3.00'),
        precio_servicio=Decimal('45.00'),
        tecnico_asignado=tecnicos[1]
    )
    orden3.actualizar_precios()

print("Órdenes de Trabajo de prueba configuradas exitosamente.")
print("Semillero del demo finalizado con éxito!")
