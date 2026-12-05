# Sistema de Gestión de Planillas CAFAE · UGEL Chepén
## Especificación Integral de Lógica del Negocio, Procesos y Funcionamiento

---

## 1. Visión General y Propósito del Negocio

El **Sistema de Gestión de Planillas CAFAE** tiene como objetivo administrar de forma integral, confiable e inmutable el incentivo único otorgado a través del Fondo de Asistencia y Estímulo (CAFAE) al personal administrativo de la **UGEL Chepén** (Unidad de Gestión Educativa Local de Chepén), perteneciente al Sector Educación del Perú.

El sistema comprende la totalidad del ciclo de vida operativo mensual:
- Registro y mantenimiento de la nómina en el Maestro de Personal.
- Creación, cálculo, edición masiva y control de las planillas mensuales.
- Gestión de los 8 conceptos normativos de descuento y licencias sin goce de haber.
- Importación y conciliación masiva de descuentos remitidos en archivos de hoja de cálculo por entidades crediticias, fondos sindicales y cooperativas.
- Cierre formal con firmas de conformidad y control de versiones históricas inmutables.
- Emisión de los documentos institucionales oficiales: Planillas A4 apaisadas (PDF y Excel), Boletas de Pago individuales y en cuadernillo mensual completo, y Hojas de Trabajo de Remuneraciones por metas presupuestarias.
- Inteligencia administrativa compuesta por un Panel de Control (Dashboard) y 9 reportes obligatorios de liquidación.
- Auditoría forense inmutable de todas las mutaciones de datos.

### Los Dos Universos Operativos
La normativa y estructura administrativa de la UGEL Chepén define dos tipos de planilla totalmente segregados e independientes:
1. **Instituciones Educativas (II.EE.)**:
   - Comprende al personal administrativo que labora directamente en los colegios e instituciones educativas de la provincia de Chepén (niveles Inicial, Primaria, Secundaria, Básica Especial, Básica Alternativa y Técnico Productiva).
   - Cada trabajador está obligatoriamente adscrito a una Institución Educativa y a un Nivel Educativo.
   - Requiere formalmente un bloque de **4 firmas institucionales** para su cierre y emisión.
2. **Sede Administrativa (Sede UGEL)**:
   - Comprende al personal administrativo que labora en las oficinas y dependencias directas de la Sede Central de la UGEL Chepén.
   - Cada trabajador está obligatoriamente adscrito a un Área de Sede interna (Dirección, Gestión Pedagógica, Gestión Institucional, Administración, Finanzas, Asesoría Jurídica, etc.).
   - Requiere formalmente un bloque de **3 firmas institucionales** para su cierre y emisión.

---

## 2. Decisiones de Negocio Fundamentales

A partir de la revisión exhaustiva de las plantillas históricas y acuerdos de conciliación con el área de planillas de la entidad, rigen cinco reglas maestras innegociables:

### D.1 Principio de Ingreso Único (Retiro de Adicionales y Reintegros)
- Se retiran de todos los formatos vigentes y de los nuevos cálculos los conceptos de «Importe adicional», «Reintegro» y «Otros ingresos». No se admiten como campos editables ni como sumandos directos u ocultos.
- Todo cálculo mensual se basa en la relación directa:
  $$\text{TOTAL DESCUENTOS} = \sum_{k=1}^{8} \text{Concepto}_k$$
  $$\text{LÍQUIDO NETO} = \text{IMPORTE BASE} - \text{TOTAL DESCUENTOS}$$
- En caso de que un archivo de importación o histórico contenga columnas de ingreso adicional distintas de cero, el sistema detiene la operación y alerta al operador: nunca descarta importes silenciosamente ni los fusiona con el importe base.

### D.2 Remuneración de Sede Central
- Para el personal de la Sede UGEL, el importe mensual CAFAE antes de descuentos corresponde exclusivamente a **REMUN. TOTAL** (identificada históricamente en la columna I de las plantillas oficiales).
- No se suma el concepto presupuestario «RO» ni reintegros. Tampoco se asume un importe vacío como cero sin advertencia explícita.

### D.3 Distribución de Firmas Institucionales por Tipo de Planilla
- La **Dirección de Gestión Administrativa** pertenece por organigrama únicamente al circuito de firmas de **Instituciones Educativas (II.EE.)**.
- En consecuencia, la distribución estricta de autoridades requeridas al cierre es:
  - **Planilla II.EE. (4 Firmas obligatorias)**:
    1. Dirección de UGEL Chepén
    2. Dirección de Gestión Institucional (DGI)
    3. Dirección de Gestión Administrativa (DGA)
    4. Especialista en Finanzas
  - **Planilla Sede UGEL (3 Firmas obligatorias)**:
    1. Dirección de UGEL Chepén
    2. Dirección de Gestión Institucional (DGI)
    3. Especialista en Finanzas
- Los nombres y cargos de las personas son configurables en el catálogo institucional. Al cerrar una planilla, los nombres y cargos de ese momento quedan grabados de forma permanente en el historial de la versión, garantizando que futuras rotaciones de funcionarios no alteren documentos pasados.

### D.4 Los Ocho Conceptos de Descuento Exhaustivos
Tanto en la nómina detallada como en el cuadro resumen consolidado de ambos tipos de planilla (II.EE. y Sede), deben figurar exactamente los ocho conceptos normativos:
1. **Banco Pichincha** (Créditos / Convenios bancarios)
2. **Caja Sullana** (Créditos / Ahorros en caja municipal)
3. **Sub-CAFAE** (Aportaciones / Cuotas institucionales de fondo)
4. **Convenio BRENTA** (Convenios comerciales y de salud)
5. **SITRASE** (Sindicato de Trabajadores del Sector Educación)
6. **SITASE / FENTASE** (Federación y Sindicatos Administrativos de Educación)
7. **Licencia sin goce de haber** (Días no laborados, calculado estrictamente)
8. **Otros descuentos** (Descuentos judiciales, mandatos legales o conceptos menores)

Los primeros seis conceptos y el octavo son editables e importables directamente en moneda. El séptimo concepto (**Licencia**) es estrictamente derivado a partir de los días de inasistencia (0 a 30) y no se almacena como un valor manual independiente.

### D.5 Tratamiento del Archivo Bancario (TXT)
- La emisión del archivo magnético bancario para el abono en cuentas del Banco de la Nación se rige por la especificación de 28 caracteres por línea (detallada en la Sección 8.5).
- Para garantizar absoluta seguridad financiera, ningún archivo no certificado por el banco es despachado a pago sin confirmación previa del operador sobre la prueba de validación oficial.

---

## 3. Modelo Funcional de Dominio y Entidades del Negocio

El dominio del sistema se modela en torno a las siguientes entidades y relaciones funcionales:

```mermaid
erDiagram
    PERIODOS ||--o{ PLANILLAS : contiene
    PLANILLAS ||--|{ PLANILLA_VERSIONES : evoluciona_en
    PLANILLA_VERSIONES ||--|{ PLANILLA_DETALLE : desagrega
    PLANILLA_DETALLE ||--|{ PLANILLA_DESCUENTOS : aplica
    PLANILLA_VERSIONES ||--o{ PLANILLA_FIRMAS : certifica
    PLANILLA_VERSIONES ||--o{ PLANILLA_PROGRAMAS : clasifica
    PLANILLA_VERSIONES ||--o{ IMPORTACIONES : recibe
    IMPORTACIONES ||--|{ IMPORTACION_DETALLE : procesa
    TRABAJADORES ||--o{ PLANILLA_DETALLE : snapshot_de
    INSTITUCIONES ||--o{ TRABAJADORES : adscribe_iiee
    AREAS_SEDE ||--o{ TRABAJADORES : adscribe_sede
    NIVELES ||--o{ TRABAJADORES : asigna_nivel
    METAS ||--o{ PLANILLA_DETALLE : imputa_presupuesto
```

### 3.1 Periodos y Planillas Lógicas
- **Periodo**: Unidad temporal compuesta por **Año** (número de cuatro dígitos) y **Mes** (1 a 12).
- **Planilla Lógica**: Agrupación institucional de nómina para un periodo determinado y un tipo específico (`IIEE` o `SEDE`). No puede existir más de una planilla lógica para el mismo periodo y tipo.

### 3.2 Versiones de Planilla (`planilla_versiones`)
Toda planilla evoluciona a través de versiones numeradas correlativamente (`1`, `2`, `3`...):
- **Estados de una versión**:
  - `BORRADOR`: Versión en preparación abierta a modificaciones de nómina, importaciones masivas y ajustes de días de licencia.
  - `EN_REVISION`: Estado de control operativo donde se verifican las alertas de descuadre y netos antes del cierre.
  - `CERRADA`: Estado final definitivo. La versión se convierte en un registro histórico inmutable: ningún dato, descuento, importe, firma ni trabajador puede ser alterado.
- **Orígenes de versión**:
  - `MAESTRO`: Generada a partir de los trabajadores activos en el catálogo maestro de personal.
  - `COPIA`: Generada por duplicación íntegra de la versión del mes inmediatamente anterior.
  - `REAPERTURA`: Generada a partir de una versión previamente cerrada para subsanar un error justificado.

### 3.3 Detalle de Planilla (`planilla_detalle`)
Representa la liquidación individual de cada trabajador dentro de una versión específica.
- Al generarse una versión, se captura una **instantánea fotográfica (snapshot)** de todos los datos del trabajador (DNI, nombres, adscripción, cargo, categoría, régimen, cuenta bancaria, importe base). Esto garantiza que si en el futuro se modifica la ficha del trabajador en el maestro, las planillas históricas pasadas se mantengan íntegras.
- Contiene los cálculos numéricos del mes: `importe`, `dias_licencia`, `monto_licencia`, `total_descuentos` y `neto`.

### 3.4 Descuentos por Detalle (`planilla_descuentos`)
Almacena el monto asignado a cada uno de los 7 conceptos editables (`PICHINCHA`, `CAJA_SULLANA`, `SUB_CAFAE`, `BRENTA`, `SITRASE`, `SITASE_FENTASE`, `OTROS`) para cada trabajador en la versión.

### 3.5 Firmas de Planilla (`planilla_firmas`)
Registra las autoridades que autorizan la versión, su posición en el documento (1 a 4), nombre completo y cargo oficial congelado al momento del cierre.

### 3.6 Programas y Metas Presupuestarias (`planilla_programas`)
Estructura presupuestaria histórica asociada a la versión para la emisión de la Hoja de Remuneraciones, asegurando que los clasificadores del gasto correspondan a los vigentes en dicho mes.

---

## 4. Reglas de Negocio del Maestro de Personal (Trabajadores)

El Maestro de Personal es el registro central y fidedigno de los servidores administrativos sujetos al incentivo CAFAE.

### 4.1 Reglas de Segregación de Ámbitos
- Cada trabajador pertenece exclusivamente a un tipo: `IIEE` o `SEDE`.
- **Trabajador II.EE.**:
  - Debe tener obligatoriamente seleccionada una **Institución Educativa**.
  - Debe tener obligatoriamente asignado un **Nivel Educativo** (Inicial, Primaria, Secundaria, etc.).
  - No puede tener asignada un Área de Sede.
- **Trabajador Sede UGEL**:
  - Debe tener obligatoriamente seleccionada un **Área de Sede** (dependencia interna).
  - No puede tener asignada una Institución Educativa ni un Nivel Educativo.

### 4.2 Integridad del Documento de Identidad (DNI)
- El DNI debe constar de **exactamente 8 dígitos numéricos**.
- Se preservan estrictamente los ceros a la izquierda como cadena de texto (por ejemplo, `08451234`). Jamás se convierte a entero para evitar la mutilación de datos de identidad en planillas y bancos.
- La combinación de DNI dentro del maestro debe ser única para cada trabajador.

### 4.3 Modalidad de Pago
- El sistema contempla dos modalidades excluyentes:
  1. **Abono en Cuenta (CUENTA)**: Requiere registrar la Cuenta de Ahorros del Banco de la Nación (Multired). La cuenta se almacena como texto, limpiando guiones y espacios, normalizada a 10 dígitos.
  2. **Pago mediante Cheque (CHEQUE)**: Se utiliza para personal sin cuenta activa, mandatos judiciales o pagos provisionales. Exige el registro obligatorio del **Número de Cheque**.

### 4.4 Atributos Laborales y Presupuestarios
Cada ficha de trabajador consigna:
- **Cargo Institucional**: Puesto formal (Oficinista, Secretaria, Chofer, Técnico Administrativo, Contador, etc.).
- **Categoría Remunerativa**: Nivel de escala pública (F-1, F-2, F-3, SAB, SAC, SAD, STB, STC, STD, STE, etc.).
- **Situación Laboral**: Condición jurídica (Nombrado, Contratado, Destacado, Encargado, etc.).
- **Subtipo de Trabajador**: Clasificación operativa interna.
- **Régimen Laboral / Ley**: Base legal aplicable (Decreto Legislativo 276, Ley 29944, Ley 30512, etc.).
- **Régimen Pensionario**: Sistema previsional (D.L. 19990 ONP, D.L. 20530, AFP Integra, AFP Prima, AFP Profuturo, AFP Habitat).
- **Jornada Laboral**: Horas semanales reglamentarias (ej. 40 Horas).
- **Fechas**: Fecha de Nacimiento, Fecha de Ingreso y Fecha de Término (con validación de que la fecha de término no sea anterior a la de ingreso).
- **Tiempo de Servicio**: Cadena informativa calculada o formalmente reconocida.
- **Leyenda Permanente**: Glosa obligatoria que se imprimirá al pie de sus boletas mensuales (ej. número de resolución de nombramiento o contrato).
- **Importe Base**: Monto mensual en soles que percibe por incentivo CAFAE. Se almacena con precisión de dos decimales y debe ser mayor o igual a cero.

### 4.5 Desactivación y Ciclo de Baja
- Un trabajador puede ser marcado como **Inactivo**.
- **Regla de Inactividad**: Un trabajador inactivo no es cargado en ninguna planilla mensual que se genere a partir de esa fecha. Sin embargo, su historial completo, apariciones en planillas cerradas, boletas emitidas y reportes pasados permanecen absolutamente inalterables y consultables.

---

## 5. Motor de Cálculos Monetarios y Aritmética Financiera

El motor de cálculo opera bajo el principio de **cero pérdida de precisión**, aplicando aritmética fija a dos decimales y redondeo simétrico estándar hacia el centavo superior (*Half-Up*).

### 5.1 Precisión Monetaria
- Todo importe, descuento, jornada y neto se calcula con dos decimales exactos.
- No se permiten operaciones en punto flotante que introduzcan desvíos por redondeo binario.

### 5.2 Fórmula de Licencia sin Goce de Haber
El descuento por licencia sin goce de haber se genera cuando el servidor registra días de inasistencia justificada o injustificada sin retribución dentro del mes calendario:

- **Parámetros**:
  - Mes base institucional: **30 días reglamentarios**, independientemente de si el mes tiene 28, 29, 30 o 31 días.
  - Días de licencia permitidos: Entero de **0 a 30 días**.

- **Reglas de cálculo**:
  1. Si $\text{Días} = 0 \implies \text{Monto Licencia} = \text{S/ } 0.00$.
  2. Si $\text{Días} = 30 \implies \text{Monto Licencia} = \text{Importe Base}$ (descuento del 100% de la remuneración).
  3. Si $1 \le \text{Días} \le 29$, se aplica la fórmula directa **sin redondeo intermedio del valor del día**:
     $$\text{Monto Licencia} = \text{Redondear}\left(\frac{\text{Importe Base} \times \text{Días}}{30}\right)$$
     *Justificación*: Calcular primero el jornal diario $\left(\frac{\text{Importe}}{30}\right)$, redondearlo a dos decimales y luego multiplicarlo por los días acumula errores de centavos que descuadran la planilla frente a las auditorías contables.

### 5.3 Liquidación Mensual del Trabajador
Para cada trabajador de la nómina, el sistema evalúa:

1. **Descuentos Voluntarios / Mandatarios ($D_i$)**:
   - $D_1 = \text{Pichincha}$
   - $D_2 = \text{Caja Sullana}$
   - $D_3 = \text{Sub-CAFAE}$
   - $D_4 = \text{Convenio BRENTA}$
   - $D_5 = \text{SITRASE}$
   - $D_6 = \text{SITASE / FENTASE}$
   - $D_7 = \text{Licencia S/G (calculada según sección 5.2)}$
   - $D_8 = \text{Otros Descuentos}$

2. **Total de Descuentos**:
   $$\text{Total Descuentos} = \sum_{k=1}^{8} D_k$$

3. **Líquido Neto**:
   $$\text{Neto} = \text{Importe Base} - \text{Total Descuentos}$$

### 5.4 Control de Neto Negativo
- Si $\text{Neto} < 0.00$, el trabajador queda en estado de **Alerta de Neto Negativo** (los descuentos superan a los ingresos).
- En versiones en estado `BORRADOR` o `EN_REVISION`, el sistema permite temporalmente este estado para facilitar la carga o importación masiva por etapas.
- **Regla de Bloqueo de Cierre**: Una versión que contenga al menos un trabajador con líquido neto negativo **no puede cerrarse bajo ninguna circunstancia**. El sistema rechaza el cierre e indica los DNI afectados para que el operador ajuste los descuentos.

### 5.5 Cuadre de Totales a Nivel de Planilla
Para una versión de planilla con $N$ trabajadores:
$$\text{Total Importe} = \sum_{j=1}^{N} \text{Importe}_j$$
$$\text{Total Descuento}_k = \sum_{j=1}^{N} D_{k,j} \quad \text{para cada concepto } k \in [1, 8]$$
$$\text{Total General Descuentos} = \sum_{k=1}^{8} \text{Total Descuento}_k$$
$$\text{Total Líquido Neto} = \sum_{j=1}^{N} \text{Neto}_j$$

**Condición obligatoria de conciliación cruzada**:
$$\text{Total Líquido Neto} = \text{Total Importe} - \text{Total General Descuentos}$$

---

## 6. Ciclo de Vida y Flujo Operativo Mensual de Planillas

El procesamiento mensual se rige por una máquina de estados controlada que asegura trazabilidad, inmutabilidad y control concurrente.

```mermaid
stateDiagram-v2
    [*] --> BORRADOR : Crear (desde Maestro o Copia Mes Anterior)
    BORRADOR --> BORRADOR : Editar importes / licencias / descuentos
    BORRADOR --> BORRADOR : Importar descuentos Excel (Actualizar / Reemplazar)
    BORRADOR --> BORRADOR : Limpiar descuentos (parcial o total)
    BORRADOR --> EN_REVISION : Pasar a revisión
    EN_REVISION --> BORRADOR : Reabrir edición operativa
    EN_REVISION --> CERRADA : Cierre Definitivo (Admin + 4 o 3 Firmas + Sin Netos Negativos)
    CERRADA --> BORRADOR : Reapertura Justificada (Crea nueva versión v+1, v actual queda inmutable)
```

### 6.1 Fase 1: Creación de la Planilla Mensual
El operador selecciona el **Año**, **Mes** y **Tipo** (`IIEE` o `SEDE`). Existen dos modalidades de generación:

#### Modalidad A: Desde Maestro de Personal
1. Se verifica que no exista previamente una planilla para ese periodo y tipo.
2. Se crea la versión 1 en estado `BORRADOR` con origen `MAESTRO`.
3. Se copian todos los programas presupuestarios activos.
4. Se copian las firmas maestras vigentes (4 para II.EE. o 3 para Sede).
5. Se seleccionan todos los trabajadores del tipo correspondiente que estén en estado **Activo = true**.
6. Para cada trabajador se crea un registro en el detalle histórico:
   - Los días de licencia se inician en 0.
   - El monto de licencia se inicia en 0.00.
   - Los 7 conceptos de descuento se inicializan en 0.00.
   - El líquido neto inicial es idéntico a su importe base.

#### Modalidad B: Copia Íntegra del Mes Anterior
1. Se determina el mes calendario inmediatamente anterior (contemplando el cambio de año: enero toma diciembre del año previo).
2. Se localiza la versión final del periodo previo.
3. Se crea la versión 1 en estado `BORRADOR` con origen `COPIA`, registrando el identificador de la versión fuente.
4. Se duplica íntegramente la nómina de trabajadores del mes anterior:
   - Se conservan los importes base y cuentas de pago.
   - Se copian íntegramente los montos de los 7 conceptos de descuento que venían aplicándose (descuentos recurrentes).
   - **Regla de reinicio de licencias**: Los días de licencia y montos de licencia se reinician obligatoriamente en 0, dado que las inasistencias no son recurrentes por defecto.

### 6.2 Fase 2: Edición Operativa y Concurrencia
Durante la fase de borrador, el personal de planillas puede:
- Modificar manualmente importes individuales si hubo un reajuste autorizado.
- Registrar los días de licencia (0 a 30) de los servidores afectados, provocando el recálculo automático inmediato del jornal y neto.
- Editar directamente cualquiera de los 7 descuentos monetarios.
- **Control de Concurrencia Optimista (`revision_edicion`)**: Cada modificación incrementa un contador de revisión en la base de datos. Si dos operadores intentan guardar cambios simultáneos sobre la misma planilla, el segundo intento es rechazado para evitar sobreescrituras ciegas de datos.

### 6.3 Operación de Limpieza de Descuentos
Para escenarios donde una planilla generada por copia requiere rehacerse o reiniciar los descuentos:
- **Limpieza de un Concepto Específico**: Pone en 0.00 el concepto indicado en toda la nómina de la versión.
- **Limpieza de Licencias**: Restablece a 0 los días de licencia de todos los trabajadores.
- **Limpieza Total**: Pone en 0.00 los 7 descuentos y en 0 los días de licencia de la nómina completa, restableciendo el líquido neto al importe base de cada trabajador.
- *Garantía*: Esta acción jamás modifica ni elimina los importes base de los servidores.

### 6.4 Fase 3: Cierre Definitivo de Planilla (Exclusivo Administrador)
El cierre es la ceremonia administrativa que certifica la validez legal y financiera de la planilla:

- **Requisitos de Validación Previos al Cierre**:
  1. El usuario debe poseer el rol institucional de `ADMINISTRADOR`.
  2. No debe haber ningún trabajador con líquido neto negativo en la versión.
  3. Se deben presentar y seleccionar exactamente las firmas institucionales requeridas:
     - Exactamente **4 firmas** válidas para `IIEE`.
     - Exactamente **3 firmas** válidas para `SEDE`.
  4. La versión a cerrar debe estar en estado `BORRADOR` o `EN_REVISION`.
  5. Se valida la revisión de concurrencia: si otro usuario editó la planilla durante la pantalla de confirmación, el cierre se aborta.

- **Efectos del Cierre**:
  1. Se bloquea transaccionalmente la versión.
  2. Se guardan en la versión los nombres y cargos de los firmantes.
  3. Se calculan y congelan los totales finales (`total_trabajadores`, `total_importe`, `total_descuentos`, `total_neto`).
  4. La versión pasa a estado `CERRADA`, registrando fecha, hora exacta y el usuario responsable.
  5. **Inmutabilidad Absoluta**: A partir de este instante, ningún proceso, usuario ni administrador puede alterar filas, montos, descuentos o encabezados de esta versión.

### 6.5 Fase 4: Reapertura Justificada de Planillas (Exclusivo Administrador)
Si posterior al cierre formal se detecta una omisión judicial, un error de descuento o una resolución de cese tardía:
- El sistema no permite modificar la versión cerrada (para preservar la evidencia forense de lo que se cerró originalmente).
- El Administrador debe ingresar un **Motivo Justificado de Reapertura** (texto obligatorio descriptivo, mínimo de caracteres, sujeto a auditoría).
- **Mecanismo de Versionado**:
  1. La versión previa permanece cerrada, inmutable y disponible en el archivo histórico.
  2. El sistema genera una nueva versión sucesiva (por ejemplo, `v2` tras reabrir `v1`), con estado `BORRADOR` y origen `REAPERTURA`.
  3. Se duplica íntegramente el detalle, programas, firmas y descuentos de la versión cerrada para que el operador realice las correcciones requeridas sobre la nueva versión.
  4. Al finalizar los ajustes, la nueva versión (`v2`) debe someterse a su propio proceso de validación y cierre definitivo.

---

## 7. Proceso de Importación Masiva de Descuentos por Excel

Mensualmente, cooperativas, sindicatos y financieras remiten planillas de cobranza en archivos Excel (.xlsx / .xls). El sistema dispone de un motor de ingesta y conciliación que evita la digitación manual y garantiza la integridad de los datos.

```mermaid
flowchart TD
    A[Carga de Archivo Excel] --> B[Almacenamiento y Hash SHA-256]
    B --> C[Extracción de Filas: DNI y Monto]
    C --> D{Análisis de Frecuencia DNI}
    D -- DNI Repetido en Archivo --> E[Estado: DNI_DUPLICADO]
    D -- DNI Único en Archivo --> F{Búsqueda en Planilla Actual}
    F -- No existe en Planilla --> G[Estado: NO_ENCONTRADO]
    F -- Monto <= 0 o no numérico --> H[Estado: MONTO_INVALIDO]
    F -- Existe en Planilla --> I{Comparación de Nombres}
    I -- Coincidencia razonable --> J[Estado: IDENTIFICADO\n(Seleccionado por defecto)]
    I -- Discrepancia sustancial --> K[Estado: REVISAR\n(Desmarcado por defecto)]
    E & G & H & K --> L[Revisión y Resolución por el Operador]
    J --> M[Confirmación de Modalidad]
    L --> M
    M -- ACTUALIZAR --> N[Aplica solo a seleccionados\nConserva otros montos]
    M -- REEMPLAZAR --> O[Pone concepto en 0.00 general\nAplica seleccionados]
    N & O --> P[Transacción Segura\nIncremento de Revisión]
```

### 7.1 Ingesta, Seguridad y Trazabilidad del Archivo
1. Al subir un archivo, se calcula su huella digital criptográfica **SHA-256** y se almacena en el repositorio institucional de archivos junto con su peso en bytes, fecha y usuario.
2. Se asocia a un registro formal de importación con estado inicial `PROCESANDO`.

### 7.2 Clasificación Automática de Filas
El motor extrae los campos de DNI y Monto de cada fila, clasificándolos en 5 estados excluyentes:

1. **IDENTIFICADO**:
   - El DNI contiene 8 dígitos válidos, figura una sola vez en el archivo Excel y coincide exactamente con un trabajador de la planilla en edición.
   - Los nombres del archivo concuerdan razonablemente con los apellidos registrados.
   - *Comportamiento*: Queda **marcado (seleccionado)** automáticamente para aplicación.
2. **REVISAR**:
   - El DNI existe en la planilla, pero el nombre reportado en el archivo discrepa sustancialmente del registrado en el sistema (por ejemplo, homónimos por error de digitación en la entidad emisora).
   - *Comportamiento*: Queda **desmarcado** por defecto. El operador debe verificar si procede y marcarlo manualmente registrando una justificación.
3. **DNI_DUPLICADO**:
   - El mismo DNI aparece dos o más veces dentro del mismo archivo Excel con importes iguales o distintos.
   - *Comportamiento*: Queda **desmarcado** obligatoriamente. El sistema impide sumarlos a ciegas para evitar cobros dobles no autorizados; el operador debe resolver cuál fila corresponde o gestionar el archivo corregido.
4. **NO_ENCONTRADO**:
   - El DNI no pertenece a ningún trabajador incorporado en la versión de la planilla actual (por ejemplo, personal cesado, perteneciente a otra UGEL o de otro régimen).
   - *Comportamiento*: Fila rechazada no aplicable.
5. **MONTO_INVALIDO**:
   - El importe de la fila contiene texto no numérico, celdas en blanco o un valor menor o igual a cero.
   - *Comportamiento*: Fila rechazada no aplicable.

### 7.3 Modalidades de Aplicación a la Planilla
Una vez que el operador revisa la bandeja de clasificación y confirma la selección final, elige la modalidad de afectación:

- **Modalidad ACTUALIZAR**:
  - Aplica los montos únicamente a los trabajadores que hayan quedado seleccionados en la bandeja.
  - Los trabajadores que ya tenían un monto en ese concepto y no venían en este archivo **conservan intacto su monto anterior**.
  - Ideal para adiciones parciales o cobranzas complementarias.
- **Modalidad REEMPLAZAR**:
  - Pone en **S/ 0.00** ese concepto de descuento específico para la **totalidad de trabajadores** de la planilla.
  - Acto seguido, aplica los nuevos montos a los trabajadores seleccionados.
  - Ideal para conceptos mensuales que se renuevan al 100% (por ejemplo, la cobranza mensual completa de un banco o sindicato).

### 7.4 Garantía de Idempotencia
Cada proceso de importación genera una clave de idempotencia única. Una importación aplicada no puede volver a ejecutarse accidentalmente, evitando duplicaciones de descuentos en la nómina.

---

## 8. Especificación de Documentos y Salidas Oficiales

El sistema genera cuatro documentos institucionales oficiales y una estructura bancaria:

### 8.1 Planilla Oficial en PDF
- **Formato**: Hoja A4 horizontal (Landscape), con márgenes técnicos ajustados para archivo de legajo.
- **Encabezados Institucionales**:
  - Logo oficial de la UGEL Chepén.
  - Título formal: «PLANILLA DE PAGO DEL INCENTIVO ÚNICO - CAFAE».
  - Periodo (Mes y Año), Tipo de Planilla (II.EE. o Sede Central) y Número de Versión.
  - Los encabezados de tabla se repiten en la parte superior de cada una de las páginas impresas.
- **Contenido del Detalle**:
  - Numeración correlativa, DNI (8 dígitos con ceros iniciales), Apellidos y Nombres completos.
  - Institución Educativa o Área de Sede, Cargo, Categoría y Situación.
  - Cuenta Bancaria / Cheque.
  - Importe Bruto Base.
  - Desglose de los 8 descuentos: Pichincha, Caja Sullana, Sub-CAFAE, BRENTA, SITRASE, SITASE/FENTASE, Licencia S/G y Otros.
  - Total Descuentos y Líquido Neto a Cobrar.
- **Cierre y Firmas**:
  - En la última página, inmediatamente debajo del consolidado general de sumas, se imprime el **bloque indivisible de firmas institucionales**:
    - 4 casilleros de firma para II.EE.
    - 3 casilleros de firma para Sede UGEL.
  - Cada casillero consigna el nombre completo del titular y su cargo formal congelado al cierre.

### 8.2 Planilla Oficial en Excel (.xlsx)
- Diseñada con fidelidad milimétrica a las matrices históricas de la UGEL Chepén.
- **Tipos de Datos y Celdas**:
  - DNI y Números de Cuenta formateados obligatoriamente como **Texto** (preservando ceros a la izquierda y evitando notación científica `1.04E+07`).
  - Importes monetarios formateados numéricamente con máscara de moneda y dos decimales (`#,##0.00`).
  - Fórmulas de suma en los subtotales y totales generales para facilitar la auditoría de los revisores.

### 8.3 Hoja de Trabajo de Remuneraciones
- Documento técnico presupuestario exigido para la afectación contable y la emisión del devengado en el SIAF.
- **Regla Fundamental**: Agrupa exclusivamente por **Metas Presupuestarias**, sumando de forma estricta el **IMPORTE BRUTO BASE** de los trabajadores asignados a cada meta.
- No mezcla descuentos ni netos.
- **Estructura para Instituciones Educativas (II.EE.)**:
  - Subtotal Educación Básica Regular (Inicial, Primaria, Secundaria).
  - Subtotal Educación Básica Alternativa (EBA Inicial, EBA Avanzado).
  - Subtotal Educación Especial (EBE Inicial, EBE Primaria).
  - Subtotal Educación Técnico Productiva (CETPRO).
  - Otras metas educativas específicas.
  - Total General Presupuestario.
- **Estructura para Sede UGEL**:
  - Agrupación por la Meta Presupuestaria de Gestión Administrativa / Sede Central.

### 8.4 Boletas de Pago CAFAE
- Documento acreditativo individual entregable a cada trabajador:
  - Formato estandarizado de media cuartilla o cuartilla completa con membrete de la UGEL Chepén.
  - Identificación del servidor: DNI, Nombres, Cargo, Categoría, Régimen Laboral y Régimen Pensionario.
  - Modalidad de Pago: Número de Cuenta Multired o Número de Cheque.
  - **Cuerpo de Liquidación**:
    - Columna de Ingresos: Consigna **exclusivamente un único concepto** denominado «INCENTIVO ÚNICO CAFAE» con el importe bruto del trabajador.
    - Columna de Descuentos: Detalle de los descuentos aplicados de los 8 conceptos normativos que resulten mayores a cero.
    - Líquido Neto en soles, expresado en número y texto formal.
  - **Leyenda Permanente**: Impresión de la glosa legal o administrativa registrada en la ficha del trabajador.
- **Modalidades de Descarga**:
  - Individual: Para atención de solicitudes específicas por trabajador.
  - **Cuadernillo Mensual Completo en PDF**: Genera en un solo archivo descargable la totalidad de las boletas de la planilla mensual, ordenadas correlativamente para impresión masiva.

### 8.5 Archivo Bancario TXT (Banco de la Nación)
Estructura técnica de dispersión electrónica para abono masivo en cuentas de ahorro:
- **Longitud fija por línea**: **28 caracteres exactos**, sin comas, comillas ni separadores.
- **Formato de fin de línea**: Estándar CRLF (`\r\n`).
- **Desglose de campos**:
  1. *Caracteres 1 al 3*: **Código de Transacción** (`041` para Haberes / Remuneraciones; `341` para Abonos No Remunerativos).
  2. *Caracteres 4 al 13*: **Número de Cuenta Multired** (10 dígitos numéricos exactos del Banco de la Nación, completados con ceros a la izquierda si tuviese menos).
  3. *Caracteres 14 al 28*: **Importe Neto en Céntimos** (15 dígitos numéricos sin punto ni coma decimal, completados con ceros a la izquierda). Por ejemplo, un neto de S/ 1,250.50 se codifica como `000000000125050`.
- **Criterios de Exclusión**:
  - Trabajadores cuya modalidad sea CHEQUE.
  - Trabajadores sin cuenta bancaria registrada o con cuenta vacía.
  - Trabajadores con líquido neto igual a cero (descuento del 100% por licencia o retenciones).

---

## 9. Sistema de Reportes e Inteligencia Administrativa

El sistema incorpora un Panel de Control ejecutivo y 9 reportes administrativos que permiten la conciliación contable previa y posterior a la dispersión de fondos. Cada informe extrae sus datos **exclusivamente de la versión seleccionada**, impidiendo la mezcla de cifras entre versiones abiertas y cerradas.

### 9.1 Panel de Control (Dashboard)
Presenta en tiempo real:
- **Tarjeta Institucional II.EE.**: Muestra el último periodo registrado de colegios, número de versión activa, estado (`BORRADOR`, `EN_REVISION`, `CERRADA`), cantidad de personal en nómina y masa salarial líquida.
- **Tarjeta Institucional Sede UGEL**: Muestra el estado del último periodo de la sede central y sus totales.
- **Indicadores Clave**: Total de trabajadores activos en el maestro institucional, cantidad de colegios registrados y contador de alertas de líquido neto negativo pendientes de subsanación.

### 9.2 Los 9 Reportes Administrativos Obligatorios

| N° | Reporte Administrativo | Objetivo Funcional y Reglas de Agrupación |
|---|---|---|
| **1** | **Resumen Mensual General** | Cuadro consolidado de la versión: Total de personal, masa bruta de importes, masa de licencias, suma global de los 8 descuentos y masa líquida neta. Permite certificar el cuadre de sumas de la planilla. |
| **2** | **Importe por Institución Educativa** | Detalla colegio por colegio (con código modular y nombre): cantidad de administrativos en planilla, importe bruto, total de retenciones y líquido neto asignado a cada institución. |
| **3** | **Importe por Meta Presupuestaria** | Reporte oficial para el devengado financiero. Agrupa los fondos por meta presupuestaria sumando exclusivamente los importes brutos (Hoja de Trabajo de Remuneraciones). |
| **4** | **Descuentos por Entidad / Concepto** | Consolida cada uno de los 8 conceptos normativos (Pichincha, Sullana, Sub-CAFAE, BRENTA, SITRASE, SITASE, Licencias, Otros): cantidad de servidores afectados y monto total acumulado a transferir a cada entidad receptora. |
| **5** | **Líquido Neto por Institución / Área** | Clasifica el importe neto efectivo a desembolsar agrupado por dependencia de destino, facilitando la programación de pagos. |
| **6** | **Trabajadores por Nivel Educativo** | Distribución del gasto y cantidad de servidores agrupados por nivel de enseñanza (Inicial, Primaria, Secundaria, CETPRO, Especial, etc.). |
| **7** | **Trabajadores por Situación Laboral** | Agrupación presupuestaria por condición contractual (Nombrados frente a Contratados y Destacados). |
| **8** | **Reporte Especial de Licencias sin Goce** | Relación nominativa exclusiva del personal que registró días de inasistencia en el mes: DNI, nombre, adscripción, importe base, días descontados, monto de la licencia retenido y líquido neto resultante. |
| **9** | **Reporte Comparativo Mensual** | Comparador analítico entre dos versiones o entre el mes actual y el mes anterior: detecta variaciones de masa salarial, altas o bajas de personal y fluctuaciones atípicas de descuentos. |

### 9.3 Reportes Complementarios de Conciliación
- **General de Descuentos Detallado**: Sábana completa de la nómina con las 8 columnas de descuento visibles para cada servidor.
- **Modalidad de Pago**: Cuadro de conciliación que totaliza cuánto importe se pagará mediante abono en cuenta bancaria y cuánto se emitirá mediante cheques físicos.

---

## 10. Seguridad Funcional, Perfiles y Auditoría Forense

El sistema implementa una arquitectura de seguridad basada en el principio de mínimo privilegio y control estricto de transacciones.

### 10.1 Perfiles de Usuario y Matriz de Permisos

| Capacidad Funcional | ADMINISTRADOR | PLANILLAS (Operador) | CONSULTA (Auditor) |
|---|:---:|:---:|:---:|
| Visualizar Dashboard y Reportes | Sí | Sí | Sí |
| Descargar PDF, Excel y Boletas emitidas | Sí | Sí | Sí |
| Registrar y editar personal en el Maestro | Sí | Sí | No |
| Crear y editar planillas mensuales (Borrador) | Sí | Sí | No |
| Importar archivos Excel de descuentos | Sí | Sí | No |
| Limpiar descuentos masivos | Sí | Sí | No |
| Modificar Catálogos y Metas Presupuestarias | Sí | No | No |
| Administrar cuentas de usuario | Sí | No | No |
| Cierre Definitivo de Planillas | **Sí** | No | No |
| Reapertura Justificada de Planillas | **Sí** | No | No |
| Consultar Auditoría Forense Inmutable | Sí | No | No |

### 10.2 Políticas de Seguridad de Acceso
- **Autenticación Fuerte**: Contraseñas procesadas mediante el algoritmo criptográfico de derivación de claves Argon2id, resistente a ataques por GPU y tablas arcoíris.
- **Contraseñas Temporales**: Al crear un usuario o restablecer su acceso, se genera una contraseña temporal de primer uso; el sistema exige obligatoriamente su cambio antes de permitir cualquier operación en el sistema.
- **Control de Inactividad y Caducidad**: Sesiones con expiración automática por inactividad prolongada (30 minutos) o duración máxima absoluta (8 horas).
- **Protección contra Fuerza Bruta**: Bloqueo progresivo tras intentos fallidos consecutivos por cuenta y por origen de red.
- **Protección del Último Administrador**: Regla de salvaguarda que impide desactivar o despojar de privilegios a la última cuenta de administrador activa del sistema.

### 10.3 Auditoría Forense Inmutable (*Append-Only*)
- Toda operación que altere el estado del sistema (creación de trabajador, edición de importes, aplicación de descuentos, limpieza, cierre y reapertura) genera un asiento inmutable de auditoría.
- Cada asiento registra:
  - Identificador único del evento y marca de tiempo.
  - Usuario responsable y rol desempeñado.
  - Entidad afectada (trabajador, planilla, importación, etc.) y tipo de acción.
  - **Comparador diferencial de campos**: Registro de `valor_anterior` frente a `valor_nuevo` de cada dato modificado.
  - No se almacenan contraseñas, tokens ni datos sensibles en texto claro dentro de la auditoría.
- La tabla de auditoría es de inserción exclusiva (*append-only*); ninguna interfaz de usuario permite editar o purgar los registros de auditoría.

---

## 11. Catálogos y Parámetros del Sistema

Para asegurar independencia de mantenimiento por parte de la administración de la UGEL, el sistema organiza su configuración en catálogos estructurados:

1. **Instituciones Educativas**: Código modular, nombre oficial de la escuela, nivel educativo correspondiente, distrito de ubicación geográfica y meta presupuestaria opcional vinculada.
2. **Áreas de Sede Central**: Nombre formal de la dirección, jefatura o área administrativa, y su meta presupuestaria asociada.
3. **Niveles Educativos y Metas Presupuestarias**: Relación de clasificadores del gasto y asignación de metas por nivel de enseñanza.
4. **Estructura de Programas Presupuestarios**: Árbol jerárquico multinivel (Programa, Subprograma, Actividad) con control estricto que impide ciclos de dependencia jerárquica.
5. **Partidas Presupuestarias**: Clasificadores oficiales del gasto público (ej. `2.1.1 1.1 2`).
6. **Parámetros Laborales**: Tablas maestras de Cargos, Categorías Remunerativas, Situaciones Laborales y Subtipos de Trabajador.
7. **Firmas Institucionales**: Registro de directores y especialistas autorizados, con sus nombres completos y cargos oficiales vigentes.
8. **Identidad Institucional**: Parámetros globales de la institución (Razón social de la UGEL Chepén, denominación del fondo CAFAE y zona horaria legal `America/Lima`).
