from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import os
from utils.helpers import Archivos, Formatos, Logger
from datetime import datetime


class ExportarExcel:
    """Exporta reportes a archivos Excel"""
    
    # Estilos
    HEADER_FILL = PatternFill(start_color="1f4788", end_color="1f4788", fill_type="solid")
    HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
    ALT_FILL = PatternFill(start_color="f0f0f0", end_color="f0f0f0", fill_type="solid")
    BORDER = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    @staticmethod
    def generar_reporte_ventas(ventas, fecha_inicio, fecha_fin):
        """Genera un reporte de ventas en Excel"""
        try:
            nombre_archivo = f"Reporte_Ventas_{fecha_inicio}_{fecha_fin}.xlsx"
            ruta_archivo = os.path.join(Archivos.obtener_ruta_reporte('excel'), nombre_archivo)
            
            wb = Workbook()
            ws = wb.active
            ws.title = "Ventas"
            
            # Encabezados
            encabezados = ['#', 'Número Venta', 'Fecha', 'Cliente', 'Subtotal', 'Impuesto', 'Total', 'Método Pago']
            ws.append(encabezados)
            
            # Estilo de encabezados
            for cell in ws[1]:
                cell.fill = ExportarExcel.HEADER_FILL
                cell.font = ExportarExcel.HEADER_FONT
                cell.alignment = Alignment(horizontal='center', vertical='center')
                cell.border = ExportarExcel.BORDER
            
            # Datos
            total_ventas = 0
            total_impuestos = 0
            
            for idx, venta in enumerate(ventas, 1):
                ws.append([
                    idx,
                    venta.get('numero_venta', ''),
                    Formatos.formato_fecha(venta.get('fecha_venta', '')),
                    venta.get('cliente_nombre', ''),
                    venta.get('subtotal', 0),
                    venta.get('impuesto', 0),
                    venta.get('total', 0),
                    venta.get('metodo_pago', '')
                ])
                
                # Aplicar alternancia de color
                if idx % 2 == 0:
                    for cell in ws[idx + 1]:
                        cell.fill = ExportarExcel.ALT_FILL
                
                for cell in ws[idx + 1]:
                    cell.border = ExportarExcel.BORDER
                    cell.alignment = Alignment(horizontal='center', vertical='center')
                
                total_ventas += venta.get('total', 0)
                total_impuestos += venta.get('impuesto', 0)
            
            # Fila de totales
            fila_total = len(ventas) + 2
            ws[f'A{fila_total}'] = 'TOTAL'
            ws[f'E{fila_total}'] = sum(v.get('subtotal', 0) for v in ventas)
            ws[f'F{fila_total}'] = total_impuestos
            ws[f'G{fila_total}'] = total_ventas
            
            for col in ['A', 'E', 'F', 'G']:
                cell = ws[f'{col}{fila_total}']
                cell.font = Font(bold=True, size=11)
                cell.fill = PatternFill(start_color="1f4788", end_color="1f4788", fill_type="solid")
                cell.font = Font(bold=True, color="FFFFFF", size=11)
                cell.border = ExportarExcel.BORDER
            
            # Ajustar ancho de columnas
            ws.column_dimensions['A'].width = 5
            ws.column_dimensions['B'].width = 18
            ws.column_dimensions['C'].width = 12
            ws.column_dimensions['D'].width = 20
            ws.column_dimensions['E'].width = 12
            ws.column_dimensions['F'].width = 12
            ws.column_dimensions['G'].width = 12
            ws.column_dimensions['H'].width = 15
            
            # Formato de moneda
            for fila in range(2, fila_total + 1):
                for col in ['E', 'F', 'G']:
                    ws[f'{col}{fila}'].number_format = '$#,##0.00'
            
            wb.save(ruta_archivo)
            Logger.exito(f"Reporte de ventas Excel generado: {ruta_archivo}")
            return ruta_archivo
            
        except Exception as e:
            Logger.error(f"Error al generar reporte de ventas Excel: {e}")
            print(f"Error: {e}")
            return None
    
    @staticmethod
    def generar_inventario(productos):
        """Genera un reporte de inventario en Excel"""
        try:
            nombre_archivo = f"Reporte_Inventario_{datetime.now().strftime('%Y%m%d')}.xlsx"
            ruta_archivo = os.path.join(Archivos.obtener_ruta_reporte('excel'), nombre_archivo)
            
            wb = Workbook()
            ws = wb.active
            ws.title = "Inventario"
            
            # Encabezados
            encabezados = ['#', 'Código', 'Nombre', 'Categoría', 'Precio', 'Stock Actual', 'Stock Mínimo', 'Estado']
            ws.append(encabezados)
            
            # Estilo de encabezados
            for cell in ws[1]:
                cell.fill = ExportarExcel.HEADER_FILL
                cell.font = ExportarExcel.HEADER_FONT
                cell.alignment = Alignment(horizontal='center', vertical='center')
                cell.border = ExportarExcel.BORDER
            
            # Datos
            for idx, producto in enumerate(productos, 1):
                stock_actual = producto.get('stock', 0)
                stock_minimo = producto.get('stock_minimo', 10)
                
                # Estado del stock
                if stock_actual <= stock_minimo:
                    estado = "BAJO"
                else:
                    estado = "OK"
                
                ws.append([
                    idx,
                    producto.get('codigo', ''),
                    producto.get('nombre', ''),
                    producto.get('categoria', ''),
                    producto.get('precio', 0),
                    stock_actual,
                    stock_minimo,
                    estado
                ])
                
                # Aplicar alternancia de color
                if idx % 2 == 0:
                    for cell in ws[idx + 1]:
                        cell.fill = ExportarExcel.ALT_FILL
                
                for cell in ws[idx + 1]:
                    cell.border = ExportarExcel.BORDER
                    cell.alignment = Alignment(horizontal='center', vertical='center')
                
                # Color para estado BAJO
                if estado == "BAJO":
                    ws[f'H{idx + 1}'].font = Font(bold=True, color="FF0000")
            
            # Ajustar ancho de columnas
            ws.column_dimensions['A'].width = 5
            ws.column_dimensions['B'].width = 12
            ws.column_dimensions['C'].width = 25
            ws.column_dimensions['D'].width = 15
            ws.column_dimensions['E'].width = 12
            ws.column_dimensions['F'].width = 12
            ws.column_dimensions['G'].width = 12
            ws.column_dimensions['H'].width = 10
            
            # Formato de moneda
            for fila in range(2, len(productos) + 2):
                ws[f'E{fila}'].number_format = '$#,##0.00'
            
            wb.save(ruta_archivo)
            Logger.exito(f"Reporte de inventario Excel generado: {ruta_archivo}")
            return ruta_archivo
            
        except Exception as e:
            Logger.error(f"Error al generar reporte de inventario Excel: {e}")
            print(f"Error: {e}")
            return None
    
    @staticmethod
    def generar_clientes(clientes):
        """Genera un reporte de clientes en Excel"""
        try:
            nombre_archivo = f"Reporte_Clientes_{datetime.now().strftime('%Y%m%d')}.xlsx"
            ruta_archivo = os.path.join(Archivos.obtener_ruta_reporte('excel'), nombre_archivo)
            
            wb = Workbook()
            ws = wb.active
            ws.title = "Clientes"
            
            # Encabezados
            encabezados = ['#', 'Nombre', 'Apellido', 'Cédula', 'Teléfono', 'Email', 'Ciudad', 'Compras', 'Total Gastado']
            ws.append(encabezados)
            
            # Estilo de encabezados
            for cell in ws[1]:
                cell.fill = ExportarExcel.HEADER_FILL
                cell.font = ExportarExcel.HEADER_FONT
                cell.alignment = Alignment(horizontal='center', vertical='center')
                cell.border = ExportarExcel.BORDER
            
            # Datos
            for idx, cliente in enumerate(clientes, 1):
                ws.append([
                    idx,
                    cliente.get('nombre', ''),
                    cliente.get('apellido', ''),
                    cliente.get('cedula', ''),
                    cliente.get('telefono', ''),
                    cliente.get('email', ''),
                    cliente.get('ciudad', ''),
                    cliente.get('numero_compras', 0),
                    cliente.get('total_gastado', 0)
                ])
                
                # Aplicar alternancia de color
                if idx % 2 == 0:
                    for cell in ws[idx + 1]:
                        cell.fill = ExportarExcel.ALT_FILL
                
                for cell in ws[idx + 1]:
                    cell.border = ExportarExcel.BORDER
                    cell.alignment = Alignment(horizontal='center', vertical='center')
            
            # Ajustar ancho de columnas
            ancho_cols = [5, 15, 15, 12, 15, 20, 15, 10, 15]
            for idx, ancho in enumerate(ancho_cols, 1):
                ws.column_dimensions[get_column_letter(idx)].width = ancho
            
            # Formato de moneda
            for fila in range(2, len(clientes) + 2):
                ws[f'I{fila}'].number_format = '$#,##0.00'
            
            wb.save(ruta_archivo)
            Logger.exito(f"Reporte de clientes Excel generado: {ruta_archivo}")
            return ruta_archivo
            
        except Exception as e:
            Logger.error(f"Error al generar reporte de clientes Excel: {e}")
            print(f"Error: {e}")
            return None
