# Fuentes de datos

## Incluidas en este repositorio (`data/onei/`)

Tablas estadísticas oficiales de la **Oficina Nacional de Estadística e
Información (ONEI)** de Cuba — Anuario Demográfico e Indicadores. Datos de
acceso público publicados por la oficina estadística del Estado.

| Archivo | Contenido |
|---|---|
| `3.1poblacionresidenteporsexotasaanualdecrecimientoyrelaciondemasculinidad.xls` | Población residente por sexo, crecimiento y masculinidad |
| `3.3poblacionmediasegungruposdeedadessexoyzonas.xls` | Población media por grupos de edades, sexo y zonas |
| `3.7poblacionresidenteydensidaddepoblacionporprovinciassegunzonasurbanayrural.xls` | Densidad por provincias (urbana/rural) |
| `3.8poblacionresidentesegunedadlaboralporsexoyprovincias.xls` | Población residente por edad laboral, sexo y provincia |
| `3.12evoluciondelaestructuraporedadesdelapoblaciondecuba.xls` | Evolución de la estructura por edades |
| `3.13movimientonaturaldelapoblacionporprovincias.xls` | Movimiento natural (nacimientos/defunciones) por provincia |
| `3.15defuncionesporedadesquinquenalesysexo.xls` | Defunciones por edades quinquenales y sexo |
| `3.16defuncionesdemenoresdeunanoporsexo.xls` | Defunciones de menores de un año (mortalidad infantil) |
| `3.17esperanzadevidaporsexosyedadessimples.xls` | Esperanza de vida por sexo y edades simples |
| `3.22saldosmigratoriosytasadesaldomigratoriototalporprovincias.xls` | Saldos migratorios y tasas por provincia |
| `indicadoresdemograficos2025.pdf` | ONEI — Indicadores demográficos 2025 |
| `effective_population_2019_2025.csv` | Población a fin de año y media, y migración externa neta, serie corregida. Anuario Estadístico de Cuba (AEC) 2025, cuadros 3.1, 3.4 y 3.21. Incluye la cifra publicada primero para 2021 y 2022 |
| `effective_midyear_population_by_age_2021_2025.csv` | Población media por edad y sexo, serie corregida. AEC 2025, cuadro 3.3 |
| `deaths_by_age_2024_2025.csv` | Defunciones por edad y sexo. Ministerio de Salud Pública, Anuario Estadístico de Salud 2025. Suman algo menos que el total de la ONEI (135 954 frente a 136 214 en 2025) |
| `year_end_ages_2020_2025.csv` | Población por grandes grupos de edad al 31 de diciembre. 2025: AEC 2025, cuadro 3.2. 2020: el doble de la población media de 2021 menos la de fin de 2021, ambas como se publicaron primero (cuadro 3.3; Anuario Demográfico 2021, cuadro 1.10) |

## Series oficiales usadas para comprobar las defunciones (`data/proxies/`)

`official_annual_series.csv` lleva una columna `source` con el anuario y el cuadro
de cada valor.

| Serie | Fuente |
|---|---|
| Pensiones de sobrevivientes nuevas, altas y total de pensionados | AEC 2016, cuadro 7.14; AEC 2019, 2023 y 2024, cuadro 7.13 |
| Matrimonios | Anuario Demográfico 2024, cuadro 4.1; AEC 2025, cuadro 3.13 |
| Consumo eléctrico residencial | AEC 2019, 2023 y 2024, cuadros 10.12 y 10.13 |
| Padrón electoral | AEC 2024, capítulo 22 |
| Matrícula de 6 a 11 años | AEC 2025, cuadro 18.25 |
| Ingresos hospitalarios, residentes en hogares de ancianos, defunciones infantiles y maternas | Anuario Estadístico de Salud 2025, cuadros 138, 144, 11 y 61 |

`monthly_deaths_marriages.csv` contiene defunciones y matrimonios por mes, de los
anuarios demográficos de la ONEI.

No se encontró ninguna serie oficial de viviendas vacías, enterramientos,
cremaciones o ataúdes.

## Crisis humanitaria (`data/crisis/`)

`crisis_indicators.csv` contiene los indicadores de la imagen `i7_crisis`, cada uno con
su fuente y su enlace.

| Indicador | Fuente |
|---|---|
| Médicos, operaciones, mortalidad infantil | Ministerio de Salud Pública, Anuario Estadístico de Salud 2025, cuadros 102, 135 y 23 |
| PIB 2018–2025, personas que necesitan ayuda, medicinas, agua | Naciones Unidas, conferencia de prensa del coordinador residente en Cuba, 15 de diciembre de 2026 |
| Ayuda de alimentos y nivel de hambre | La misma conferencia, transcripción automática. No hay una clasificación IPC oficial de Cuba: la equivalencia con la fase 4 es una estimación de la ONU |
| Demanda eléctrica sin cubrir, 29 de julio de 2026 | Unión Eléctrica: previsión publicada por EFE y dato recogido después por IPS Cuba |

## Naciones Unidas (`data/un/`)

`wpp2024_cuba_age_groups.csv`: población de Cuba a mitad de año en tres grupos de edad,
1950–2023. Naciones Unidas, *World Population Prospects 2024*, licencia CC BY 3.0 IGO.
Solo se usa el reparto por edad de 1950–2005.

## Organización Mundial de la Salud (`data/who/`)

Defunciones que Cuba informa a la OMS, por causa, edad y sexo: 2021–2023, y todas
las causas para 2017–2020. Véase `EXTERNAL_DATA.md`.

PDFs de terceros usados en la investigación se citan pero **no se redistribuyen**
en el repositorio (derechos de autor). Ver `../literature/SOURCES.md`. Un
`sources.zip` local del autor, si existe, está en `.gitignore`.

Fuente en línea: ONEI — <https://www.onei.gob.cu/poblacion-0>

## Referenciadas, NO redistribuidas (por derechos de autor de terceros)

Estos documentos se usaron como fuentes pero **no se incluyen** en el repositorio
porque son obra de terceros. Consúltense en sus editoriales originales.

- **Brønnum-Hansen, H. & Albizu-Campos Espiñeira, J. C. (2023).** *[artículo sobre
  esperanza de vida en Cuba].* *Journal of Population Research.*
  doi:10.1007/s12546-023-09296-w
- **Albizu-Campos Espiñeira, J. C. (2024).** *Cuba. Emigración, vaciamiento
  demográfico y población, 2024.* (informe).
- **Albizu-Campos Espiñeira, J. C.** *La mortalidad materna en Cuba. «El color
  cuenta».* (informe).
- *Mortalidad por cáncer en Cuba* y *Factográfico ene-2025: Mortalidad por cáncer
  en Cuba* (Registro Nacional de Cáncer / factográficos).
- *Socioeconomic and Demographic Correlates of Nutrition in Cuba* (artículo académico).
- *Cuba: Demographic or Systemic Crisis?* (Cuba Capacity Building Project).
- *COMPUMAT 2025 — WGIM* (ponencia).

## Fuentes externas para la validación de la emigración (libro mayor por destino)

- **Estados Unidos** — U.S. Department of Homeland Security / CBP encounters e
  I-220A/parole; ~800 mil asentados 2020–2025.
- **España** — INE, Estadística del Padrón y concesiones de nacionalidad; ~130–135 mil.
- **Uruguay** — Ministerio del Interior / residencias; ~35 mil.
- **Otros destinos** — Rep. Dominicana, Serbia/Rusia, México y Brasil (asentados),
  reportes de prensa e informes migratorios regionales.
- **CEPAL** — proyecciones de población de América Latina y el Caribe (comparación regional).
- **ONU DESA** — *World Population Prospects* (línea que no actualiza la migración reciente).

> Nota sobre el conteo: el «libro mayor por destino» suma solo a quienes se
> **asentaron**, evitando el doble conteo del tránsito (p. ej. el puente aéreo de
> Nicaragua o el paso por México ya contabilizados en el destino final, EE. UU.).
