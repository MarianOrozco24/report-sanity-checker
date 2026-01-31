#!/usr/bin/env python3
"""
Data Validation Tool
Analiza archivos CSV y XLSX para detectar duplicados y valores nulos.
"""

import pandas as pd
import sys
from pathlib import Path
from typing import Dict, Tuple
import argparse


class DataValidator:
    """Clase para validar datos en archivos CSV y XLSX."""
    
    def __init__(self, file_path: str):
        """
        Inicializa el validador con la ruta del archivo.
        
        Args:
            file_path: Ruta al archivo CSV o XLSX
        """
        self.file_path = Path(file_path)
        self.df = None
        self.file_extension = self.file_path.suffix.lower()
        
    def load_data(self) -> bool:
        """
        Carga los datos del archivo.
        
        Returns:
            True si se cargó correctamente, False en caso contrario
        """
        try:
            if self.file_extension == '.csv':
                # Intenta diferentes encodings comunes
                encodings = ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252']
                for encoding in encodings:
                    try:
                        self.df = pd.read_csv(self.file_path, encoding=encoding)
                        print(f"✓ Archivo CSV cargado exitosamente (encoding: {encoding})")
                        return True
                    except UnicodeDecodeError:
                        continue
                print("✗ Error: No se pudo decodificar el archivo CSV")
                return False
                
            elif self.file_extension in ['.xlsx', '.xls']:
                self.df = pd.read_excel(self.file_path)
                print(f"✓ Archivo Excel cargado exitosamente")
                return True
            else:
                print(f"✗ Error: Formato de archivo no soportado: {self.file_extension}")
                print("  Formatos soportados: .csv, .xlsx, .xls")
                return False
                
        except FileNotFoundError:
            print(f"✗ Error: Archivo no encontrado: {self.file_path}")
            return False
        except Exception as e:
            print(f"✗ Error al cargar el archivo: {str(e)}")
            return False
    
    def analyze_duplicates(self) -> Dict:
        """
        Analiza duplicados en el dataset.
        
        Returns:
            Diccionario con información sobre duplicados
        """
        total_rows = len(self.df)
        duplicate_rows = self.df.duplicated().sum()
        duplicate_percentage = (duplicate_rows / total_rows * 100) if total_rows > 0 else 0
        
        # Encuentra las filas duplicadas
        duplicates_df = self.df[self.df.duplicated(keep=False)]
        
        return {
            'total_rows': total_rows,
            'duplicate_rows': duplicate_rows,
            'unique_rows': total_rows - duplicate_rows,
            'duplicate_percentage': duplicate_percentage,
            'duplicates_df': duplicates_df
        }
    
    def analyze_nulls(self) -> Dict:
        """
        Analiza valores nulos en el dataset.
        
        Returns:
            Diccionario con información sobre valores nulos
        """
        null_counts = self.df.isnull().sum()
        null_percentages = (self.df.isnull().sum() / len(self.df) * 100)
        
        # Filtra solo las columnas con valores nulos
        columns_with_nulls = null_counts[null_counts > 0].to_dict()
        null_percentages_dict = null_percentages[null_counts > 0].to_dict()
        
        total_nulls = null_counts.sum()
        total_cells = self.df.shape[0] * self.df.shape[1]
        overall_null_percentage = (total_nulls / total_cells * 100) if total_cells > 0 else 0
        
        return {
            'total_nulls': total_nulls,
            'columns_with_nulls': columns_with_nulls,
            'null_percentages': null_percentages_dict,
            'overall_null_percentage': overall_null_percentage,
            'total_columns': self.df.shape[1],
            'columns_affected': len(columns_with_nulls)
        }
    
    def print_report(self):
        """Imprime un reporte completo de la validación."""
        if self.df is None:
            print("✗ Error: No hay datos cargados")
            return
        
        print("\n" + "="*70)
        print(f"REPORTE DE VALIDACIÓN DE DATOS")
        print("="*70)
        print(f"Archivo: {self.file_path.name}")
        print(f"Ruta completa: {self.file_path.absolute()}")
        print(f"Formato: {self.file_extension.upper()}")
        print("="*70)
        
        # Información general
        print(f"\n📊 INFORMACIÓN GENERAL")
        print(f"   Total de filas: {len(self.df):,}")
        print(f"   Total de columnas: {self.df.shape[1]}")
        print(f"   Columnas: {', '.join(self.df.columns.tolist())}")
        
        # Análisis de duplicados
        print(f"\n🔍 ANÁLISIS DE DUPLICADOS")
        dup_info = self.analyze_duplicates()
        print(f"   Total de filas: {dup_info['total_rows']:,}")
        print(f"   Filas duplicadas: {dup_info['duplicate_rows']:,}")
        print(f"   Filas únicas: {dup_info['unique_rows']:,}")
        print(f"   Porcentaje de duplicados: {dup_info['duplicate_percentage']:.2f}%")
        
        if dup_info['duplicate_rows'] > 0:
            print(f"\n   ⚠️  Se encontraron {dup_info['duplicate_rows']} filas duplicadas")
            print(f"   Primeras filas duplicadas:")
            print(dup_info['duplicates_df'].head(5).to_string(index=False))
        else:
            print(f"   ✓ No se encontraron duplicados")
        
        # Análisis de valores nulos
        print(f"\n🔍 ANÁLISIS DE VALORES NULOS")
        null_info = self.analyze_nulls()
        print(f"   Total de valores nulos: {null_info['total_nulls']:,}")
        print(f"   Porcentaje general de nulos: {null_info['overall_null_percentage']:.2f}%")
        print(f"   Columnas afectadas: {null_info['columns_affected']} de {null_info['total_columns']}")
        
        if null_info['columns_with_nulls']:
            print(f"\n   📋 Detalle por columna:")
            for col, count in null_info['columns_with_nulls'].items():
                percentage = null_info['null_percentages'][col]
                print(f"      • {col}: {count:,} nulos ({percentage:.2f}%)")
        else:
            print(f"   ✓ No se encontraron valores nulos")
        
        print("\n" + "="*70)
        print("FIN DEL REPORTE")
        print("="*70 + "\n")
    
    def export_issues(self, output_dir: str = None):
        """
        Exporta los problemas encontrados a archivos separados.
        
        Args:
            output_dir: Directorio donde guardar los archivos (opcional)
        """
        if self.df is None:
            print("✗ Error: No hay datos cargados")
            return
        
        if output_dir is None:
            output_dir = self.file_path.parent / "validation_results"
        else:
            output_dir = Path(output_dir)
        
        output_dir.mkdir(exist_ok=True)
        
        # Exportar duplicados
        dup_info = self.analyze_duplicates()
        if dup_info['duplicate_rows'] > 0:
            duplicates_file = output_dir / f"{self.file_path.stem}_duplicates.csv"
            dup_info['duplicates_df'].to_csv(duplicates_file, index=False)
            print(f"✓ Duplicados exportados a: {duplicates_file}")
        
        # Exportar resumen de nulos
        null_info = self.analyze_nulls()
        if null_info['columns_with_nulls']:
            nulls_file = output_dir / f"{self.file_path.stem}_null_summary.csv"
            null_summary = pd.DataFrame({
                'Columna': list(null_info['columns_with_nulls'].keys()),
                'Valores Nulos': list(null_info['columns_with_nulls'].values()),
                'Porcentaje': [f"{null_info['null_percentages'][col]:.2f}%" 
                              for col in null_info['columns_with_nulls'].keys()]
            })
            null_summary.to_csv(nulls_file, index=False)
            print(f"✓ Resumen de nulos exportado a: {nulls_file}")


def main():
    """Función principal del script."""
    parser = argparse.ArgumentParser(
        description='Valida archivos CSV y XLSX detectando duplicados y valores nulos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python data_validator.py archivo.csv
  python data_validator.py datos.xlsx
  python data_validator.py archivo.csv --export
  python data_validator.py archivo.csv --export --output-dir ./resultados
        """
    )
    
    parser.add_argument('file', help='Ruta al archivo CSV o XLSX a validar')
    parser.add_argument('--export', '-e', action='store_true', 
                       help='Exportar problemas encontrados a archivos CSV')
    parser.add_argument('--output-dir', '-o', 
                       help='Directorio donde guardar los resultados exportados')
    
    args = parser.parse_args()
    
    # Crear validador y procesar
    validator = DataValidator(args.file)
    
    if not validator.load_data():
        sys.exit(1)
    
    validator.print_report()
    
    if args.export:
        validator.export_issues(args.output_dir)


if __name__ == "__main__":
    main()
