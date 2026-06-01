from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
from datetime import datetime
import os
from utils.helpers import Archivos, Formatos, Logger


class ExportarPDF:
    """Exporta reportes a archivos PDF"""
    
    @staticmethod
    def generar_factura(venta_data, cliente_data, detalles, empresa_data, nombre_archivo=None):
        """Genera una factura PDF"""
        try:
            if not nombre_archivo:
                nombre_archivo = f"Factura_{venta_data['numero_venta'].replace('-', '_')}.pdf"
            
            ruta_archivo = os.path.join(Archivos.obtener_ruta_reporte('pdf'), nombre_archivo)
            
            # Crear documento PDF
            doc = SimpleDocTemplate(ruta_archivo, pagesize=letter)
            elementos = []
            estilos = getSampleStyleSheet()
            
            # Estilo personalizado
            titulo_estilo = ParagraphStyle(
                'Titulo',
                parent=estilos['Heading1'],
                fontSize=20,
                textColor=colors.HexColor('#1f4788'),
                spaceAfter=12,
                alignment=TA_CENTER
            )
            
            encabezado_estilo = ParagraphStyle(
                'Encabezado',
                parent=estilos['Normal'],
                fontSize=10,
                alignment=TA_LEFT
            )
            
            # Encabezado de la factura
            titulo = Paragraph(f"<b>{empresa_data.get('nombre_empresa', 'Nexora Business')}</b>", titulo_estilo)
            elementos.append(titulo)
            
            # Información de la empresa
            empresa_info = [
                f"RFC: {empresa_data.get('rfc_empresa', '')}",
                f"Dirección: {empresa_data.get('direccion_empresa', '')}",
                f"Teléfono: {empresa_data.get('telefono_empresa', '')}",
                f"Email: {empresa_data.get('email_empresa', '')}"
            ]
            
            for info in empresa_info:
                elementos.append(Paragraph(info, encabezado_estilo))
            
            elementos.append(Spacer(1, 0.2 * inch))
            
            # Información de la factura
            numero_venta = Paragraph(
                f"<b>FACTURA #{venta_data['numero_venta']}</b>",
                ParagraphStyle('NumeroVenta', parent=estilos['Normal'], fontSize=14, alignment=TA_CENTER)
            )
            elementos.append(numero_venta)
            
            # Fecha y datos del cliente
            fecha_venta = Formatos.formato_fecha_hora(venta_data.get('fecha_venta', datetime.now()))
            tabla_info = Table([
                ['Fecha de Venta:', fecha_venta, 'Método de Pago:', venta_data.get('metodo_pago', '')],
                ['Cliente:', f"{cliente_data.get('nombre', '')} {cliente_data.get('apellido', '')}", 'Cédula:', cliente_data.get('cedula', '')],
                ['Teléfono:', cliente_data.get('telefono', ''), 'Email:', cliente_data.get('email', '')]
            ], colWidths=[1.2*inch, 1.8*inch, 1.2*inch, 1.8*inch])
            
            tabla_info.setStyle(TableStyle([
                ('FONT', (0, 0), (-1, -1), 'Helvetica', 9),
                ('FONT', (0, 0), (0, -1), 'Helvetica-Bold', 9),
                ('FONT', (2, 0), (2, -1), 'Helvetica-Bold', 9),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
            ]))
            
            elementos.append(tabla_info)
            elementos.append(Spacer(1, 0.2 * inch))
            
            # Tabla de detalles de productos
            datos_tabla = [['Código', 'Producto', 'Cantidad', 'Precio Unit.', 'Subtotal']]
            
            for detalle in detalles:
                datos_tabla.append([
                    detalle.get('codigo', ''),
                    detalle.get('nombre', '')[:30],
                    str(detalle.get('cantidad', 0)),
                    Formatos.formato_moneda(detalle.get('precio_unitario', 0)),
                    Formatos.formato_moneda(detalle.get('subtotal', 0))
                ])
            
            tabla_detalles = Table(datos_tabla, colWidths=[0.8*inch, 2.5*inch, 0.8*inch, 1.2*inch, 1.2*inch])
            
            tabla_detalles.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')])
            ]))
            
            elementos.append(tabla_detalles)
            elementos.append(Spacer(1, 0.2 * inch))
            
            # Totales
            tabla_totales = Table([
                ['', 'Subtotal:', Formatos.formato_moneda(venta_data.get('subtotal', 0))],
                ['', 'Impuesto:', Formatos.formato_moneda(venta_data.get('impuesto', 0))],
                ['', 'TOTAL:', Formatos.formato_moneda(venta_data.get('total', 0))]
            ], colWidths=[2.5*inch, 1.2*inch, 1.2*inch])
            
            tabla_totales.setStyle(TableStyle([
                ('FONT', (0, 0), (-1, -1), 'Helvetica', 10),
                ('FONT', (1, 2), (2, 2), 'Helvetica-Bold'),
                ('FONTSIZE', (1, 2), (2, 2), 12),
                ('ALIGN', (1, 0), (2, -1), 'RIGHT'),
                ('BACKGROUND', (1, 2), (2, 2), colors.HexColor('#1f4788')),
                ('TEXTCOLOR', (1, 2), (2, 2), colors.whitesmoke),
                ('GRID', (1, 0), (2, -1), 0.5, colors.grey)
            ]))
            
            elementos.append(tabla_totales)
            
            if venta_data.get('cambio', 0) > 0:
                elementos.append(Spacer(1, 0.1 * inch))
                cambio_text = Paragraph(
                    f"<b>Cambio: {Formatos.formato_moneda(venta_data.get('cambio', 0))}</b>",
                    ParagraphStyle('Cambio', parent=estilos['Normal'], fontSize=11, alignment=TA_RIGHT)
                )
                elementos.append(cambio_text)
            
            elementos.append(Spacer(1, 0.3 * inch))
            
            # Pie de factura
            pie = Paragraph(
                "<i>Gracias por su compra. Este documento es una prueba de transacción.</i>",
                ParagraphStyle('Pie', parent=estilos['Normal'], fontSize=9, alignment=TA_CENTER)
            )
            elementos.append(pie)
            
            # Construir PDF
            doc.build(elementos)
            Logger.exito(f"Factura generada: {ruta_archivo}")
            return ruta_archivo
            
        except Exception as e:
            Logger.error(f"Error al generar factura PDF: {e}")
            print(f"Error: {e}")
            return None
    
    @staticmethod
    def generar_reporte_ventas(ventas, fecha_inicio, fecha_fin, empresa_data):
        """Genera un reporte de ventas en PDF"""
        try:
            nombre_archivo = f"Reporte_Ventas_{fecha_inicio}_{fecha_fin}.pdf"
            ruta_archivo = os.path.join(Archivos.obtener_ruta_reporte('pdf'), nombre_archivo)
            
            doc = SimpleDocTemplate(ruta_archivo, pagesize=A4)
            elementos = []
            estilos = getSampleStyleSheet()
            
            # Título
            titulo = Paragraph(
                f"<b>REPORTE DE VENTAS</b><br/>{fecha_inicio} al {fecha_fin}",
                ParagraphStyle('Titulo', parent=estilos['Heading1'], alignment=TA_CENTER, fontSize=16)
            )
            elementos.append(titulo)
            elementos.append(Spacer(1, 0.2 * inch))
            
            # Tabla de ventas
            datos_tabla = [['# Venta', 'Fecha', 'Cliente', 'Subtotal', 'Impuesto', 'Total']]
            
            total_general = 0
            impuesto_general = 0
            
            for venta in ventas:
                datos_tabla.append([
                    venta.get('numero_venta', '')[-10:],
                    Formatos.formato_fecha(venta.get('fecha_venta', '')),
                    venta.get('cliente_nombre', '')[:25],
                    Formatos.formato_moneda(venta.get('subtotal', 0)),
                    Formatos.formato_moneda(venta.get('impuesto', 0)),
                    Formatos.formato_moneda(venta.get('total', 0))
                ])
                total_general += venta.get('total', 0)
                impuesto_general += venta.get('impuesto', 0)
            
            tabla = Table(datos_tabla, colWidths=[1.2*inch, 1*inch, 1.8*inch, 0.9*inch, 0.9*inch, 0.9*inch])
            
            tabla.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4788')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('ALIGN', (2, 0), (2, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 8),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')])
            ]))
            
            elementos.append(tabla)
            elementos.append(Spacer(1, 0.2 * inch))
            
            # Totales
            totales_text = f"Total Ventas: {Formatos.formato_moneda(total_general)} | Total Impuestos: {Formatos.formato_moneda(impuesto_general)}"
            totales = Paragraph(
                f"<b>{totales_text}</b>",
                ParagraphStyle('Totales', parent=estilos['Normal'], fontSize=11, alignment=TA_RIGHT)
            )
            elementos.append(totales)
            
            doc.build(elementos)
            Logger.exito(f"Reporte de ventas generado: {ruta_archivo}")
            return ruta_archivo
            
        except Exception as e:
            Logger.error(f"Error al generar reporte de ventas: {e}")
            print(f"Error: {e}")
            return None
