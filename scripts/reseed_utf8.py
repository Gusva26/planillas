"""Restaura los datos con codificación UTF-8 pura sin pasar por tuberías de PowerShell."""
import subprocess

CONTAINER = 'cafae-postgres-dev'

def run_cmd(cmd, check=True):
    print(f"-> Ejecutando: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    if check and res.returncode != 0:
        print("ERROR:", res.stderr)
        raise RuntimeError(f"Fallo comando: {' '.join(cmd)}")
    return res

def psql(sql):
    res = subprocess.run(
        ['docker', 'exec', '-i', CONTAINER, 'psql', '-U', 'cafae_migrator', '-d', 'cafae_dev', '-v', 'ON_ERROR_STOP=1'],
        input=sql, capture_output=True, text=True, encoding='utf-8'
    )
    if res.returncode != 0:
        print("ERROR SQL:", res.stderr)
        raise RuntimeError("Fallo SQL")
    return res

def main():
    print("=== Paso 1: Copiar archivos SQL directamente al contenedor ===")
    run_cmd(['docker', 'cp', 'database/seed_datos_reales.sql', f'{CONTAINER}:/tmp/seed_datos_reales.sql'])
    run_cmd(['docker', 'cp', 'scripts/poblar_140_iiee_25_sede_y_mas_planillas.sql', f'{CONTAINER}:/tmp/poblar_140.sql'])
    run_cmd(['docker', 'cp', 'scripts/poblar_fechas_nacimiento.sql', f'{CONTAINER}:/tmp/poblar_fechas.sql'])

    print("\n=== Paso 2: Desactivar todos los triggers de cafae temporalmente ===")
    disable_triggers_sql = """
    DO $$
    DECLARE
        r RECORD;
    BEGIN
        FOR r IN (SELECT tablename FROM pg_tables WHERE schemaname = 'cafae') LOOP
            EXECUTE format('ALTER TABLE cafae.%I DISABLE TRIGGER ALL;', r.tablename);
        END LOOP;
    END $$;
    """
    psql(disable_triggers_sql)
    print("Triggers desactivados.")

    print("\n=== Paso 3: Limpiar tablas de datos preservando usuarios, roles y sesiones ===")
    cleanup_sql = """
    SET search_path TO cafae, public;

    TRUNCATE
        auditoria_cambios,
        auditoria,
        documentos_generados,
        importacion_detalle,
        importaciones,
        archivos,
        observaciones_planilla,
        planilla_descuentos,
        planilla_firmas,
        planilla_programas,
        planilla_detalle,
        planilla_versiones,
        planillas,
        periodos,
        trabajadores,
        instituciones,
        nivel_metas,
        metas,
        niveles,
        areas_sede,
        cargos,
        categorias,
        situaciones,
        subtipos_trabajador,
        firmas,
        programas,
        partidas_presupuestarias
    RESTART IDENTITY CASCADE;
    """
    psql(cleanup_sql)
    print("Tablas limpiadas exitosamente.")

    print("\n=== Paso 4: Reactivar triggers ===")
    enable_triggers_sql = """
    DO $$
    DECLARE
        r RECORD;
    BEGIN
        FOR r IN (SELECT tablename FROM pg_tables WHERE schemaname = 'cafae') LOOP
            EXECUTE format('ALTER TABLE cafae.%I ENABLE TRIGGER ALL;', r.tablename);
        END LOOP;
    END $$;
    """
    psql(enable_triggers_sql)
    print("Triggers reactivados.")

    print("\n=== Paso 5: Ejecutar seed_datos_reales.sql directamente dentro del contenedor ===")
    run_cmd(['docker', 'exec', '-i', CONTAINER, 'psql', '-U', 'cafae_migrator', '-d', 'cafae_dev', '-v', 'ON_ERROR_STOP=1', '-f', '/tmp/seed_datos_reales.sql'])

    print("\n=== Paso 6: Ejecutar poblar_140.sql directamente dentro del contenedor ===")
    run_cmd(['docker', 'exec', '-i', CONTAINER, 'psql', '-U', 'cafae_migrator', '-d', 'cafae_dev', '-v', 'ON_ERROR_STOP=1', '-f', '/tmp/poblar_140.sql'])

    print("\n=== Paso 7: Ejecutar poblar_fechas.sql directamente dentro del contenedor ===")
    run_cmd(['docker', 'exec', '-i', CONTAINER, 'psql', '-U', 'cafae_migrator', '-d', 'cafae_dev', '-v', 'ON_ERROR_STOP=1', '-f', '/tmp/poblar_fechas.sql'])

    print("\n=== Paso 8: Verificación de símbolos y caracteres en la BD ===")
    check_sql = """
    SELECT 'niveles' as tabla, nombre as muestra FROM cafae.niveles WHERE nombre LIKE '%Jard%' OR nombre LIKE '%sica%' LIMIT 3;
    SELECT 'instituciones' as tabla, nombre as muestra FROM cafae.instituciones WHERE nombre LIKE '%8038%' OR nombre LIKE '%Vallejo%' LIMIT 3;
    SELECT 'areas' as tabla, nombre as muestra FROM cafae.areas_sede WHERE nombre LIKE '%GESTI%' LIMIT 2;
    SELECT 'firmas' as tabla, nombre_completo as muestra FROM cafae.firmas LIMIT 2;
    """
    res = psql(check_sql)
    print(res.stdout)

if __name__ == '__main__':
    main()
