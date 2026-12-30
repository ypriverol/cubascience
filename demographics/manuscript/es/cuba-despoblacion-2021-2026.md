> **Generado automáticamente** desde `latex/main.tex` por `scripts/render_manuscript_md.py`. No editar a mano: los cambios se pierden.
> Informe completo. PDF: `Cuba_despoblacion_2021-2026_informe_completo.pdf`; artículo de dos páginas: `Cuba_despoblacion_2021-2026_manuscrito.pdf`.
> Preprint; no revisado por pares. Código y datos: <https://github.com/ypriverol/cubascience> (`demographics/`).

# Auditoría de escenarios de la caída poblacional de Cuba, 2021–2026

Yasset Pérez-Riverol\
*Investigador independiente*\
`ypriverol@gmail.com`

Informe completo del artículo de dos páginas · Preprint · 30 de diciembre de 2026\
Conjuntos de escenarios, una comprobación de consistencia con la mortalidad infantil,\
descomposición del exceso de mortalidad y triangulación de registros independientes\
Versión en inglés y material suplementario, solo en inglés (esperanza de vida; provincias):\
`manuscript/en/cuba-depopulation-2021-2026-supplement.pdf`

## Resumen

**Antecedentes.** Cuba pierde población a uno de los ritmos más rápidos del hemisferio occidental en tiempos de paz. No se ha completado ningún censo desde 2012. La Oficina Nacional de Estadística e Información (ONEI) retiró más de un millón de personas de su recuento publicado en 2024, y después rebajó su propia cifra de fin de 2021 en 227 874. Los niveles publicados para fin de 2025 todavía abarcan de $`\sim`$<!-- -->8.0 a $`\sim`$<!-- -->11.0 millones. Este trabajo audita la caída del recuento 2021–2025 con conjuntos de escenarios transparentes, separa la migración del cambio demográfico interno, y reporta una continuación de escenario hasta fin de 2026.

**Métodos.** Resolvemos la identidad contable demográfica bajo tres escenarios —piso, central y superior—, cada uno especificado por tres números: la sobrestimación del padrón a fin de 2021 que la ONEI todavía no ha corregido, un multiplicador sobre la emigración neta de la ONEI, y el subregistro residual de defunciones. Las cifras puntuales son de forma cerrada y exactas por linealidad; un Monte Carlo reducido reporta únicamente rangos de sensibilidad a los supuestos. Ningún parámetro se informa con una verosimilitud, de modo que son valores de escenario, no estimaciones, y los rangos no son intervalos de confianza. Todos los resultados se enuncian sobre una sola base: el stock oficial de fin de 2021 tal como la ONEI lo publica ahora. Los registros externos se usan como techos o corroboración blanda; el escenario central nunca se trata como validación externa de sí mismo. Por separado, descomponemos el cambio en las defunciones anuales desde 2019 mediante estandarización indirecta por edad, separándolo en un término de tamaño poblacional, un término de envejecimiento y un término residual de tasas reportado como exceso de defunciones respecto de la tabla de tasas por edad de 2019. Combinamos dos contrafactuales, las tasas de 2019 constantes y la propia tendencia de Cuba antes de la crisis, en un solo rango, y contrastamos el registro de defunciones con otras seis series oficiales.

**Resultados.** Frente al stock oficial de fin de 2021 (10.89 millones), la brecha a fin de 2025 abarca **1.59–2.25 millones** (**14.6–20.7%**) entre tres conjuntos de supuestos; un escenario nulo que toma a la ONEI al pie de la letra da 1.45 millones, exactamente y por construcción, y se reporta junto a ellos. El escenario central sitúa la población viva en **8.86 millones** a fin de 2025, una brecha de **2.02 millones** (18.6%). La propia ONEI ha publicado 1.45 millones de esa caída; los otros **0.57 millones** son la corrección añadida por este trabajo y su afirmación real. Alrededor del **90%** de la brecha es emigración. La continuación a fin de 2026 sitúa el escenario central cerca de **8.57 millones**. Cuba registró 27 100 defunciones más en 2025 que en 2019, o unas 31 300 más una vez añadidas las defunciones no registradas estimadas, aunque la población se redujo. Medido con las tasas por edad de 2019, una población más envejecida añadió unas **17 600** defunciones al año, una población menor restó unas 18 300, y unas **32 200** (rango del 90%: 26 200–38 500) fueron exceso. En 2022–2025, después de la ola pandémica, ese exceso es de **83 300** (60 700–107 000). La mortalidad ya subía lentamente antes de la crisis, y parte del exceso puede ser la continuación de esa alza. Con ambos contrafactuales combinados, el exceso es de **138 600** defunciones (104 000–172 000) en 2021–2025 y de 76 900 (48 300–103 600) en 2022–2025. Solo dos de las otras seis series sirven para comprobar las defunciones, ambas del sistema de pensiones. No muestran indicios de defunciones sin registrar en 2021–2022, pero tampoco muestran el alza de defunciones de 2023–2024, que por tanto descansa solo en el registro de defunciones. Los matrimonios, el consumo eléctrico de los hogares, los ingresos hospitalarios y las plazas en hogares de ancianos responden a otras causas y no cuentan muertes.

**Conclusiones.** La despoblación es predominantemente migratoria en el recuento, reforzada por el desplome de los nacimientos, la mortalidad elevada y el envejecimiento acelerado. Frente al stock oficial de 2021, la brecha a fin de 2026 es de alrededor de una de cada cinco personas. La mortalidad es una fracción pequeña de la pérdida de recuento pero un costo humano grande: la mayor parte de la presión al alza sobre las defunciones no se explica por el envejecimiento, y sigue creciendo.

**Palabras clave:** Cuba; demografía; emigración; decrecimiento natural; mortalidad infantil; fecundidad; envejecimiento; calidad de los datos estadísticos.

# Introducción

Contar cubanos se ha vuelto un asunto en disputa. El último censo completado fue el de 2012; el censo previsto para 2022 se ha pospuesto repetidamente y ahora se promete para 2026 (ONEI 2022). Sin censo, la población publicada depende de proyecciones y de un registro migratorio rezagado (Preston et al. 2001; United Nations, Department of Economic and Social Affairs, Population Division 2024). En julio de 2024 la ONEI informó una “población efectiva” de 10 055 968 a fin de 2023 (cerca de un millón por debajo de los niveles publicados previamente), luego 9 748 007 (fin de 2024) y 9 434 593 (fin de 2025) (ONEI 2024, 2025b). Su anuario de 2025 también corrige los años anteriores: la población de fin de 2021, publicada primero como 11 113 215, es ahora 10 885 341 (ONEI 2026). Este trabajo usa la serie corregida en todo el texto.

Coexisten tres series incompatibles (Figura <a href="#fig:pop" data-reference-type="ref" data-reference="fig:pop">9</a>): la trayectoria de *World Population Prospects* de Naciones Unidas, cercana a 10.9 millones (que todavía supone una emigración neta del orden de $`2\times10^4`$ al año) (United Nations, Department of Economic and Social Affairs, Population Division 2024; Economic Commission for Latin America and the Caribbean (ECLAC) 2023); la serie oficial revisada de la ONEI (9.43 millones a fin de 2025); y estudios independientes que sitúan la población viva más cerca de 8.0–8.6 millones (Albizu-Campos Espiñeira 2025, 2024). Casi tres millones de personas separan los extremos. Este trabajo presenta una auditoría de escenarios de la caída del recuento 2021–2025 con conjuntos de distribuciones a priori transparentes, separa los componentes migratorio e interno, compara la contabilidad migratoria oficial con los registros de los países de destino, y reporta una continuación de escenario a fin de 2026.

La transición de la fecundidad cubana fue de las más tempranas y profundas de América Latina (Díaz-Briquets and Pérez 1982; Hollerbach et al. 1984; Díaz-Briquets 2014), de modo que una fecundidad por debajo del reemplazo no es novedad. Lo nuevo es la *velocidad* de la pérdida de recuento bajo emigración y decrecimiento natural combinados, en un contexto regional donde América Latina y el Caribe todavía crecen en conjunto (Economic Commission for Latin America and the Caribbean (ECLAC) 2023; United Nations, Department of Economic and Social Affairs, Population Division 2024). Contracciones comparables en tiempos de paz en otros países han estado impulsadas sobre todo por la emigración; Venezuela es el paralelo regional más cercano. Lo usamos solo como contexto cualitativo: las magnitudes del Cuadro <a href="#tab:hist" data-reference-type="ref" data-reference="tab:hist">7</a> no son equivalentes a las nuestras, y ninguna cifra venezolana entra en cálculo alguno de este trabajo.

**Tesis central.** La pérdida de recuento es mayoritariamente emigración, pero un segundo motor “interno” (caída de nacimientos, exceso de mortalidad y envejecimiento) sostendría la contracción incluso si la emigración se frenara (Lee and Mason 2014; Lesthaeghe 2010). Los dos motores no son independientes: la salida selectiva de adultos en edad laboral y de mujeres en edad reproductiva causa buena parte de la caída de la fecundidad, de modo que muchos “nacimientos que no ocurren” son un efecto migratorio diferido (Bongaarts and Sobotka 2012; Díaz-Briquets 2014).

# Métodos

La ecuación de balance es la identidad contable demográfica estándar (Preston et al. 2001). Los agregados registrados por la ONEI para 2022–2025 son anclas fijas (ONEI 2026): nacimientos $`B^{\mathrm{reg}}=325\,217`$, defunciones $`D^{\mathrm{reg}}=502\,149`$, y emigración neta consistente con la identidad $`R=1\,273\,816`$. Los nacimientos, y las defunciones de 2023–2025, están en el cuadro 3.13 del anuario 2025 de la ONEI. Las defunciones de 2022 son el total de su cuadro de defunciones por edades (3.15), 120 098; el cuadro 3.13 del anuario 2025 da 120 108. $`R`$ es igual a la suma de la migración externa neta anual de su cuadro 3.21. La información que Cuba envía a la Organización Mundial de la Salud reproduce los totales de defunciones de 2021–2023 con una diferencia máxima de 30 (World Health Organization 2026). Todas estas fuentes dependen del mismo registro estatal, de modo que no pueden revelar un error que compartan. La población oficial a fin de 2021 es $`P^{\mathrm{off}}_{2021}=10\,885\,341`$. Cada extracción Monte Carlo muestrea correcciones latentes y aplica
``` math
\begin{align}
P_{2021} &= P^{\mathrm{off}}_{2021} - U_0, \\
D &= D^{\mathrm{reg}}\,D_{\mathrm{fac}} \;\;(+\;\text{pulso epidémico opcional en B/C}), \\
M_{\mathrm{net}} &= R\,M, \\
\Delta &= (D - B) + M_{\mathrm{net}}, \\
P_{2025} &= P_{2021} - \Delta,
\end{align}
```
donde $`U_0`$ es la sobrestimación a fin de 2021 que queda después de la corrección de la ONEI (personas ya efectivamente en el exterior pero aún en el padrón), $`M\ge 1`$ escala la emigración neta de la ONEI, y $`D_{\mathrm{fac}}\ge 1`$ escala las defunciones registradas. La pérdida se reporta sobre una sola base: el stock *oficial* de fin de 2021. La brecha que define tiene tres partes aditivas: la sobrestimación restante $`U_0`$, la emigración neta $`R\,M`$ y el decrecimiento natural.

La ONEI ya ha retirado 227 874 personas de su stock de fin de 2021. Nuestra distribución a priori de la sobrestimación, $`U_0^{\ast}`$, se fijó frente al stock publicado primero, de modo que restarla entera del stock corregido retiraría dos veces a las mismas personas. Restamos solo la parte que excede la corrección de la propia ONEI,
``` math
\begin{equation}
U_0=\max\left(U_0^{\ast}-227\,874,\;0\right).
\end{equation}
```
En el escenario central su media es de 0.116 millones.

Cada escenario son tres números, y la cifra puntual es la aritmética anterior evaluada en sus medias (para $`U_0`$, la media exacta del término truncado). Es exacta porque la identidad es lineal en las tres. La forma cerrada y un Monte Carlo sobre las mismas marginales coinciden dentro de mil personas (989 en el escenario superior). El Monte Carlo ($`N=2\times10^5`$, marginales independientes) se usa únicamente para reportar una banda interna, que es una dispersión *predictiva a priori* bajo marginales Beta fijas y no error muestral. La **envolvente entre escenarios** es el enunciado primario (Pérez-Riverol 2026a, 2026b).

Definimos tres escenarios. El **conservador** añade una corrección modesta. *No* es una cota inferior consistente con la ONEI: su $`M`$ medio es 1.089, un 9% más de emigración que la reportada. El caso de corrección cero es el escenario nulo. El **central** eleva el prior migratorio por encima de la ONEI y acota el subregistro de defunciones al 9%, apenas por encima del 7.5% en que el primer total informado de 2022 superó al definitivo, un recorte que nunca se explicó. El **superior** define el techo de la envolvente. Se han retirado otros dos conjuntos de priores: una variante ajustada por crisis quedaba a 0.02 millones del escenario central —el mismo escenario con otros diales— y un acompañante de reconstrucción vital basado en un índice ponderado a mano ha sido superado por la descomposición del exceso de mortalidad, que estima la misma cantidad a partir de datos por edad observados y no de una puntuación adimensional. Son **escenarios** (narrativas a priori), no estimadores identificados de una población viva única. El $`U_0`$ restante y $`M>1`$ todavía pueden describir a las mismas personas, es decir, emigrantes que el registro aún no ha retirado. Deben leerse juntos, como una sola corrección del registro, y reportamos siempre el piso junto al escenario central.

| Símbolo | Marginal | Interpretación |
|:---|:---|:---|
| $`U_0^{\ast}`$ | $`700\,000\times\mathrm{Beta}(2.0,2.4)`$ | Sobrestimación del stock de fin de 2021 publicado primero; solo se resta la parte por encima de 227 874 |
| $`M`$ | $`1+0.72\times\mathrm{Beta}(2.2,2.4)`$ | Multiplicador sobre la emigración neta ONEI $`R`$ |
| $`D_{\mathrm{fac}}`$ | $`1+0.09\times\mathrm{Beta}(1.8,3.2)`$ | Subregistro residual de defunciones (canal de ancianos en el domicilio) |

<a id="tab:priors"></a>Especificación de distribuciones a priori del escenario central (tres marginales; sin estructura de dependencia). La cifra puntual usa las medias a priori de estas tres marginales. Escalas Beta: $`U_0^{\ast}\in[0,700\,000]`$, $`M\in[1,1.72]`$, $`D_{\mathrm{fac}}\in[1,1.09]`$. Ruido de nacimientos independiente $`B=B^{\mathrm{reg}}\mathcal{N}(1,0.01^2)`$.

La mortalidad infantil subió de 5.0 a 9.9 por mil nacidos vivos (2019–2025), un incremento del $`\sim`$<!-- -->98% en la *tasa*. Ambos valores proceden del anuario del Ministerio de Salud Pública (Ministerio de Salud Pública 2026). La mayor parte es el denominador: las *defunciones* infantiles pasaron de 552 a 674, un 22%, mientras los nacidos vivos caían un 38%. El conteo es además volátil: 754 en 2021 y 508 en 2024. Ambas cifras importan y reportar solo la tasa sobrestima la señal. Las defunciones infantiles son comparativamente difíciles de ocultar (ocurren en hospitales y hay escrutinio internacional), de modo que la tasa infantil suele tratarse como un centinela de alta integridad del *estrés* del sistema de salud. Una advertencia lo matiza: existe literatura que cuestiona la clasificación fetal tardía y neonatal precoz en el margen de viabilidad en Cuba (Berdine et al. 2018), de modo que parte de cualquier alza puede ser relajación de la práctica de clasificación y no deterioro. En el mismo período la tasa bruta de mortalidad registrada subió de 9.7 a 14.2 por mil ($`\sim`$<!-- -->46%). Ambas se movieron con fuerza al alza a la vez, que es el aspecto de un sistema que se deteriora con un registro de defunciones intacto; un registro que ocultara muertes a gran escala mostraría el centinela subiendo mientras la mortalidad general se mantiene plana. El subregistro residual en el escenario central queda limitado a un canal pequeño de ancianos fallecidos en el domicilio (central $`\sim`$<!-- -->3%, tope 9%) (Pérez-Riverol 2026b). Las series de pensiones que se presentan más abajo dan una comprobación separada de ese rango.

La mortalidad es un estimando separado del recuento y responde a una pregunta distinta: ¿qué parte del alza de las defunciones se explica porque la población residente es más vieja, y qué parte no? Una línea base de tasa bruta no puede responderla, porque carga a la crisis todo el desplazamiento etario, del 20.4% de 60 años y más en 2019 al 26.7% en 2025. Por eso usamos una estandarización indirecta por edad (Preston et al. 2001).

Sea $`m^{2019}_a`$ la tasa de mortalidad por edad en 2019 sobre los grupos $`a\in\{0\text{--}14,\,15\text{--}59,\,60\text{--}64,\,65\text{--}74,\,75\text{--}84,\,85+\}`$. Las defunciones proceden del cuadro 3.15 de la ONEI, que termina en un grupo abierto de 70 y más. Le sumamos su grupo de 65–69 y repartimos el total de 65 y más con las proporciones de la información que Cuba envía a la Organización Mundial de la Salud, que da edades quinquenales también por encima de los 70 (World Health Organization 2026). La población es la del cuadro de la ONEI de población media por edades (3.3). Separar las edades mayores importa. La cohorte nacida en los años sesenta está entrando ahora a los 60–64, de modo que ese grupo pasó del 25.7% de la población de 60 y más en 2019 al 31.4% en 2025, y en 2019 la tasa de mortalidad era seis veces mayor a los 85 y más que a los 65–74. Un único grupo abierto leería un cambio de composición como un cambio de mortalidad. Las defunciones esperadas en el año $`t`$ bajo un sistema de salud inalterado de 2019 son $`E_t=\sum_a m^{2019}_a P_{a,t}`$, y el cambio en las defunciones anuales desde 2019 se descompone exactamente en
``` math
\begin{align}
\text{tamaño} &= (P_t-P_{2019})\,\mathrm{TBM}_{2019}/1000, \\
\text{envejecimiento} &= \textstyle\sum_a m^{2019}_a (P_{a,t}-P_{a,2019})/1000 - \text{tamaño}, \\
\text{tasas} &= D_t\,D_{\mathrm{fac}} - E_t,
\end{align}
```
con $`D_t D_{\mathrm{fac}} - E_{\mathrm{ref}} = \text{tamaño}+\text{envejecimiento}+\text{tasas}`$, donde $`E_{\mathrm{ref}}=\sum_a \tilde m_a P_{a,2019}`$ aplica la misma tabla perturbada a la estructura de 2019. Frente al conteo *registrado* de 2019 la identidad no se cumple por extracción —el ruido de la tabla no se cancela y deja una dispersión de $`\pm`$<!-- -->5 000 en 2025—, y por eso la referencia es $`E_{\mathrm{ref}}`$ y no $`D_{2019}`$. Es una descomposición de tipo Kitagawa aplicada a un *conteo* de defunciones y no a una diferencia de tasas brutas; el término de tamaño es el análogo, en conteos, de mantener fija la exposición (Kitagawa 1955). El término de tasas es el *exceso de defunciones respecto de la tabla de tasas por edad de 2019*. Deliberadamente no lo llamamos “atribuible al deterioro del sistema de salud”. La misma fórmula aplicada a 2021 devuelve $`\sim`$<!-- -->62 400, que es una pandemia y no un sistema de salud; un residual contra una tabla fija absorbe la mortalidad pandémica y pos-aguda, la deriva de codificación, el desplazamiento de mortalidad, la emigración selectiva por salud y el error de denominador sin distinguir entre ellos. Atribuir exigiría una exposición identificada, evidencia de causa de muerte compatible con el mecanismo, y la exclusión cuantitativa de las alternativas: nada de lo cual tenemos.

La población por edad es *observada* para todos los años de 2019 a 2025, en los cuadros corregidos a partir de 2021; solo 2026 se proyecta, un año hacia adelante. En la trayectoria del escenario central retiramos además los emigrantes adicionales que ese escenario supone, un 8% de ellos de 60 años o más (una distribución a priori experta, no una medición). Esto hace que la descomposición sea menos sensible a la disputa sobre la población que una tasa bruta, porque el 82% de las defunciones cubanas de 2019 ocurrieron a los 60 años o más, mientras que alrededor del 77% de los emigrantes tienen entre 15 y 59 años. En 2025, $`E_t`$ difiere en 2 600 defunciones (2.4%) entre la trayectoria oficial y la del escenario central, frente a 5 100 con una tasa bruta de 2019: la estandarización elimina alrededor de la mitad de la sensibilidad al denominador, no toda. Llevar la proporción del 8% a 0 o a 16% mueve el exceso de 2025 en unas 700 defunciones y el total de 2022–2025 en unas 2 100. La proyección de 2026 avanza un año cada grupo quinquenal y retira las defunciones por edad y los emigrantes mayores. Aplicada del mismo modo desde cada uno de los años 2021 a 2024, sobrestima la población observada de 60 y más en un 0.1–1.0%, siempre en la misma dirección. Le damos un error del 1% y señalamos que un exceso de ancianos eleva $`E_t`$, de modo que es más probable que el exceso de 2026 esté subestimado que sobrestimado. Propagamos cinco fuentes de incertidumbre sobre $`N=2\times10^5`$ extracciones: ruido del 2% sobre la tabla de 2019; un error del 1.5% sobre el conteo de 60 y más desde 2021, porque los cuadros son observados pero proceden del registro cuya fiabilidad está en cuestión; un error del 2% sobre la población total; la distribución a priori de $`D_{\mathrm{fac}}`$ del escenario central para defunciones no registradas; y una mezcla 50/50 entre las trayectorias poblacionales oficial y del escenario central. Los parámetros sistemáticos se extraen una sola vez y se reutilizan en cada año, de modo que las ventanas acumuladas propagan error correlacionado y no independiente. La identidad anterior se cumple exactamente en cada extracción (residuo máximo $`<10^{-10}`$) porque la referencia $`E_{\mathrm{ref}}`$ usa las mismas tasas perturbadas que el año objetivo. Dado que $`D_{\mathrm{fac}}`$ es compartido con el escenario central, la estimación de exceso y el escenario de recuento no son independientes. Debe declararse una elección más: $`D_{\mathrm{fac}}`$ eleva los años objetivo pero no el ancla de 2019, de modo que entra como un *deterioro de la completitud del registro desde 2019* y no como un nivel constante. Esa es la lectura que pretendemos —un canal de ancianos fallecidos en el domicilio inducido por la crisis, inexistente en 2019, genera exceso real— pero eleva el resultado. Aplicar $`D_{\mathrm{fac}}`$ también a 2019 da 28 700 para 2025, alrededor de un 11% menos. **Contrafactual.** Mantener constantes las tasas de 2019 es un supuesto, y la mortalidad cubana ajustada por edad ya subía antes de la crisis. Medimos esa alza como la razón entre defunciones registradas y esperadas en cada año de 2006–2019, con las tasas de 2017–2019 y los mismos seis grupos de edad, y la ajustamos de tres maneras: sobre 2006–2019; sobre 2006–2019 con un salto de nivel en 2013, donde los cuadros de población tienen una ruptura; y sobre 2013–2019. La *estimación combinada* da la mitad del peso a las tasas de 2019 constantes y la otra mitad a una tendencia que continúa, con los tres ajustes en partes iguales y cada uno con su propio error de estimación. Esos pesos son un juicio nuestro, por lo que reportamos también el resultado bajo cada contrafactual por separado.

**Otras series oficiales.** El registro de defunciones pertenece al mismo Estado cuyas cifras de población tuvieron que corregirse. Por eso buscamos series oficiales que otras oficinas recogen con otros fines: nuevas pensiones de sobrevivientes (viudas, huérfanos y padres), pensiones que terminaron (pensionados del año anterior más altas menos pensionados del año), matrimonios, consumo eléctrico residencial, ingresos hospitalarios y residentes en hogares de ancianos (ONEI 2026, 2025a; Ministerio de Salud Pública 2026). Usamos una serie para comprobar las defunciones solo si supera dos pruebas que podría no superar. Primero, hasta 2019 su razón con las defunciones registradas debe mantenerse cerca de su propia tendencia recta (desviación estándar del 5% o menos), con una correlación de al menos 0.7. Segundo, debe mostrar la ola pandémica de 2021, que el propio registro recogió, con entre la mitad y el doble del tamaño registrado. Estos límites son elecciones de trabajo, no un estándar publicado. Como comparación adicional ajustamos una tendencia lineal con efectos de mes a las defunciones mensuales hasta 2019, el enfoque de Karlinsky and Kobak (2021). Otras tres series ponen a prueba la población y no las defunciones: el padrón electoral, la matrícula escolar de 6 a 11 años y las cuentas residenciales de electricidad. No encontramos ningún conteo oficial de viviendas vacías, enterramientos, cremaciones ni ataúdes.

Los niveles de población publicados se agrupan por contenido informativo (Figura <a href="#fig:tri" data-reference-type="ref" data-reference="fig:tri">8</a>). Los techos que no depuran emigrantes incluyen *World Population Prospects* de la ONU, el denominador del MINSAP y el padrón electoral (solo cotas superiores blandas). El recuento oficial revisado de la ONEI es 9.43 M a fin de 2025. Las construcciones independientes o que corrigen por salida incluyen viviendas$`\times`$ocupación ($`\sim`$<!-- -->8.7 M; escalar de ocupación frágil) y Albizu-Campos 2023/2024 (8.0–8.6 M; métodos que comparten con este trabajo los supuestos de crítica migratoria). El escenario central (8.86 M) es el estimando del estudio y *no* es validación externa de sí mismo. Las fuentes que corrigen por salida están cerca de 8.0–8.7 millones, de modo que el escenario central queda por encima de todas ellas y por debajo de la cifra oficial.

El piso de destinos bajo concepto de asentamiento (Cuadro <a href="#tab:bridge" data-reference-type="ref" data-reference="tab:bridge">2</a>) comprende Estados Unidos $`\sim`$<!-- -->800 000 (estatus administrativos / flujo CBP, *no* el stock de la ACS), total no estadounidense $`\sim`$<!-- -->250 000 (España $`\sim`$<!-- -->135 000 + Uruguay $`\sim`$<!-- -->35 000 + resto $`\sim`$<!-- -->80 000), y un piso de $`\sim`$<!-- -->1.05 millones (Pérez-Riverol 2026d). Pew Research Center (2023) se cita solo como contexto basado en la ACS sobre la población asentada de origen cubano; es un concepto distinto de los estatus administrativos anteriores y no es la fuente de los $`\sim`$<!-- -->800 000. El stock de nacidos en Cuba de la ACS creció solo $`\sim`$<!-- -->335 000 entre 2019 y 2024, un piso menor de cambio de stock que no debe igualarse en silencio con la cifra administrativa de 800 000. Los conteos de encuentros y las solicitudes de nacionalidad son conceptos distintos y nunca se suman al piso de asentados (U.S. Customs and Border Protection 2024).

| Concepto | Conteo aprox. | Papel |
|:---|---:|:---|
| Piso de destinos asentados (admin. EE.UU. + no EE.UU.) | 1.05 M | Cota inferior (concepto asentados) |
| Alza del stock ACS de nacidos en Cuba 2019–24 (no asentados) | $`\sim`$<!-- -->0.34 M | Piso de cambio de stock; no sumar |
| Brecha no cuantificada hacia $`R`$ de la ONEI | $`\to\sim`$<!-- -->1.3 M | Residual, no personas validadas |
| Neto $`R`$ ONEI consistente con la identidad (2022–25) | 1.27 M | Flujo oficial, serie corregida |
| Neto tipo Albizu-Campos | $`\sim`$<!-- -->1.8 M | Narrativa superior independiente |
| Media $`R\times M`$ del escenario central | $`\sim`$<!-- -->1.7 M | Motor de escenario impulsado por distribuciones a priori |
| Encuentros en EE.UU. 2022–2024 (no asentados) | $`\sim`$<!-- -->0.85 M | Eventos; no sumar al piso |
| Solicitudes de nacionalidad española | $`\sim`$<!-- -->0.30 M | Muchos solicitantes siguen en Cuba |

<a id="tab:bridge"></a>Puente desde el piso de destinos asentados hacia los motores migratorios de los escenarios. Ninguna fila tiene carácter de libro mayor. El piso es el más próximo a la evidencia, pero lo ensamblan los autores a partir de totales de destino aproximados (EE.UU. $`\sim`$<!-- -->800 000 por situación administrativa de asentamiento, España $`\sim`$<!-- -->135 000 del padrón, Uruguay $`\sim`$<!-- -->35 000 residencias, resto del mundo $`\sim`$<!-- -->80 000) y no se toma de un único cuadro publicado; las cifras están redondeadas y sus fechas de consulta constan en el repositorio. Las filas posteriores son residuales o distribuciones a priori.

Los datos de destino *no* identifican los $`\sim`$<!-- -->1.7 millones de emigración neta del escenario central; sostienen un piso grande y dejan la trayectoria de 1.05 a 1.7 como relleno blando de brecha más una distribución a priori migratoria. Si la emigración neta verdadera estuviera más cerca de 1.3 que de 1.7 millones, la población viva se situaría hacia $`\sim`$<!-- -->9.3 en lugar de $`\sim`$<!-- -->8.9 millones; la pérdida acumulada seguiría siendo grande y la emigración seguiría dominando la pérdida absoluta en todos los escenarios del Cuadro <a href="#tab:models" data-reference-type="ref" data-reference="tab:models">6</a>. Condicionada a las extracciones de fin de 2025, la continuación de escenario a fin de 2026 usa nacimientos centrados en 65 682 (ruido $`\mathcal{N}`$ del 3%), defunciones centradas en $`1.04\times 136\,214`$ multiplicadas por el mismo $`D_{\mathrm{fac}}`$, y una mezcla de tres regímenes de emigración neta con probabilidades $`(0.35,0.35,0.30)`$ sobre centros $`(150\,000,\;210\,000,\;300\,000)`$ más ruido del 15% en escala logarítmica. El alza del $`\sim`$<!-- -->4% en defunciones y los pesos de los regímenes son supuestos de escenario, no un pronóstico validado. Las trayectorias hacia $`\sim`$<!-- -->7.4 millones en 2030 de la Figura <a href="#fig:pop" data-reference-type="ref" data-reference="fig:pop">9</a> son **escenarios de tendencia ilustrativos** (visualmente, el tramo posterior a 2026); no son pronósticos probabilísticos.

# Resultados

<table id="tab:headline">
<caption>Cantidades principales por afirmación. Las bandas son predictivas a priori al 90% bajo las marginales indicadas, no error muestral. “Escenario” marca una cantidad que depende de un supuesto y no de una observación.</caption>
<thead>
<tr>
<th style="text-align: left;">Afirmación</th>
<th style="text-align: left;">Cantidad</th>
<th style="text-align: right;">Valor</th>
<th style="text-align: left;">Estatus</th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="4" style="text-align: left;"><em>Migración</em></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Piso de asentados, ensamblado por los autores</td>
<td style="text-align: right;">1.05 M</td>
<td style="text-align: left;">cota inferior</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Neto ONEI consistente con la identidad, 2022–25</td>
<td style="text-align: right;">1.27 M</td>
<td style="text-align: left;">oficial</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Motor migratorio del escenario central</td>
<td style="text-align: right;"><span class="math inline">∼</span>1.7 M</td>
<td style="text-align: left;">a priori</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Parte de la emigración en el flujo (central)</td>
<td style="text-align: right;"><span class="math inline">∼</span>90%</td>
<td style="text-align: left;">escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Migración neta ONEI, 2021 / 2022, corregida</td>
<td style="text-align: right;"><span class="math inline">−</span>227 675 / <span class="math inline">−</span>431 913</td>
<td style="text-align: left;">oficial</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">como se publicó primero</td>
<td style="text-align: right;"><span class="math inline">+</span>169 / <span class="math inline">+</span>991</td>
<td style="text-align: left;">superado</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Encuentros de cubanos en EE.UU., 2021 / 2022</td>
<td style="text-align: right;">54 818 / <span class="math inline">∼</span>313 500</td>
<td style="text-align: left;">compilado</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Fallos de consistencia de severidad alta</td>
<td style="text-align: right;">2 de 25</td>
<td style="text-align: left;">auditoría</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">basados solo en cuadros de la ONEI</td>
<td style="text-align: right;">0 de 25</td>
<td style="text-align: left;">auditoría</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Mortalidad respecto de la tabla de tasas por edad de 2019</em></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Defunciones registradas, 2025</td>
<td style="text-align: right;">136 214</td>
<td style="text-align: left;">oficial</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">con no registradas (<span class="math inline">×<em>D</em><sub>fac</sub></span>)</td>
<td style="text-align: right;">140 400</td>
<td style="text-align: left;">valor de escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Esperadas a tasas de 2019, estructura de 2025</td>
<td style="text-align: right;">108 400</td>
<td style="text-align: left;">derivado</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Exceso vs la tabla de 2019, 2025</td>
<td style="text-align: right;">32 200 [26 200–38 500]</td>
<td style="text-align: left;">valor de escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Exceso vs la tabla de 2019, 2022–2025</td>
<td style="text-align: right;">83 300 [60 700–107 000]</td>
<td style="text-align: left;">valor de escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">bajo otros contrafactuales por separado</td>
<td style="text-align: right;">63 700–101 900</td>
<td style="text-align: left;">sensibilidad</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">con el total de 2022 previo a la revisión</td>
<td style="text-align: right;"><span class="math inline">∼</span>92 200</td>
<td style="text-align: left;">sensibilidad</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Estimación combinada, 2021–2025</td>
<td style="text-align: right;">138 600 [104 000–172 000]</td>
<td style="text-align: left;">valor de escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Estimación combinada, 2022–2025</td>
<td style="text-align: right;">76 900 [48 300–103 600]</td>
<td style="text-align: left;">valor de escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Solo registradas, tasas constantes, 2021–2025</td>
<td style="text-align: right;">120 500</td>
<td style="text-align: left;">derivado</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Explicadas solo por el envejecimiento, 2025</td>
<td style="text-align: right;">17 600</td>
<td style="text-align: left;">derivado</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Efecto del tamaño poblacional, 2025</td>
<td style="text-align: right;"><span class="math inline">−</span>18 300</td>
<td style="text-align: left;">valor de escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Mortalidad estandarizada vs 2019, 2025</td>
<td style="text-align: right;">1.242</td>
<td style="text-align: left;">derivado</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Parte etaria de la tasa bruta, 2019 / 2025</td>
<td style="text-align: right;">44.9% / 53.4%</td>
<td style="text-align: left;">derivado</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Retiro del registro en 2022</td>
<td style="text-align: right;">8 951 (7.5% del total definitivo)</td>
<td style="text-align: left;">reportado</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Población proyectada</em></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Brecha vs oficial 2021, entre escenarios</td>
<td style="text-align: right;">1.59–2.25 M</td>
<td style="text-align: left;">rango de escenarios</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">caída ya publicada por la ONEI</td>
<td style="text-align: right;">1.45 M</td>
<td style="text-align: left;">oficial</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">corrección de este trabajo (central)</td>
<td style="text-align: right;">0.57 M</td>
<td style="text-align: left;">valor de escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Población viva fin-2025 (central)</td>
<td style="text-align: right;">8.86 M</td>
<td style="text-align: left;">escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Brecha, escenario central</td>
<td style="text-align: right;">2.02 M (18.6%)</td>
<td style="text-align: left;">escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">frente al stock de 2021 publicado primero</td>
<td style="text-align: right;">2.25 M (20.2%)</td>
<td style="text-align: left;">para comparar</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Cifra oficial ONEI fin-2025</td>
<td style="text-align: right;">9.43 M</td>
<td style="text-align: left;">oficial</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Pérdida de fin-2020 a fin-2025, oficial</td>
<td style="text-align: right;">1.75 M (15.6%)</td>
<td style="text-align: left;">oficial</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">entre escenarios</td>
<td style="text-align: right;">1.87–2.32 M (16.8–21.2%)</td>
<td style="text-align: left;">rango de escenarios</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">la más alta, si todo <span class="math inline"><em>U</em><sub>0</sub></span> salió durante 2021</td>
<td style="text-align: right;"><span class="math inline">∼</span>23%</td>
<td style="text-align: left;">cota</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Población viva fin-2026 (central)</td>
<td style="text-align: right;">8.57 M</td>
<td style="text-align: left;">escenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Parte de la emigración en la brecha (central)</td>
<td style="text-align: right;"><span class="math inline">∼</span>90%</td>
<td style="text-align: left;">escenario</td>
</tr>
</tbody>
</table>

## Migración

Entre el piso de asentados y los $`\sim`$<!-- -->1.3 millones de la ONEI queda un residual no cuantificado; los $`\sim`$<!-- -->1.7 millones del escenario central son una distribución a priori sobre $`R`$, no evidencia de los destinos. Si el neto verdadero está más cerca de 1.3 que de 1.7 millones, la población viva se sitúa hacia el extremo alto de nuestra banda ($`\sim`$<!-- -->9.3 en lugar de 8.9 M).

La ONEI publicó primero cifras que contradecían los registros de los países de destino, y después las corrigió (Figura <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>). Para 2021 y 2022 declaró primero *llegadas* netas de $`+`$<!-- -->169 y $`+`$<!-- -->991, mientras que solo Estados Unidos registró 54 818 y alrededor de 313 500 *encuentros* de cubanos en esos años naturales (U.S. Customs and Border Protection 2024). Los encuentros cuentan eventos y no personas únicas asentadas, y este trabajo nunca los suma al piso de asentados. La serie corregida da una emigración neta de 227 675 y 431 913 para esos mismos dos años (ONEI 2026). El éxodo faltaba en las primeras cifras publicadas.

Una revisión sistemática de la serie publicada (`scripts/consistency_model.py`) devuelve 25 pruebas, de las cuales 2 fallan con severidad alta, y ninguna descansa solo en los cuadros de la ONEI. La primera encuentra una dispersión del 7.5% entre tres totales de defunciones de 2022 (129 049, 120 098 y 120 108), pero la primera cifra procede de prensa; los dos totales oficiales difieren en diez defunciones. La segunda encuentra que la emigración neta de 2024 (251 221) queda por debajo de un piso multidestino de 400 000. Ensamblamos ese piso con totales de destino aproximados y no tenemos una única fuente publicada para él, de modo que es una pregunta sobre 2024 y no un error demostrado. En la serie corregida la identidad contable cierra dentro de 30 personas en todos los años. La serie publicada primero mostraba una caída de 1 033 543 personas solo en 2023 frente a un decrecimiento natural de 27 347, más del doble de cualquier salida anual documentada. Era un rezago contabilizado como flujo de un año, y la serie corregida lo reparte entre 2021 y 2023. La tasa bruta de mortalidad publicada para 2023, de 11.5 por mil, que no encajaba con la primera serie, encaja con la población media corregida dentro de 4 000 personas.

Otras tres series oficiales ponen a prueba la población corregida. Las dos primeras se comparan con la población de fin de año. El padrón electoral era el 95.0% de la población de 16 años y más en 2012–2013 y el 93.1% en 2017–2018; en 2022–2023 es el 93.7% de la población corregida, pero el 88.0% de la publicada primero. La matrícula de 6 a 11 años es el 98.4–99.7% de la población corregida de esa edad en los cursos de 2021 a 2024, frente al 96.6% y el 95.7% de la población publicada primero en los dos primeros. Las personas por cuenta residencial de electricidad bajaron de 2.77 en 2019 a 2.50 en 2024, lo que equivale a la población ausente de unas 150 000–390 000 viviendas. Es una señal de emigración, no un conteo de viviendas vacías. Las dos primeras comprobaciones favorecen la serie oficial corregida y las brechas menores de nuestro rango de escenarios: la emigración adicional del escenario central puede ser demasiado alta. No son una prueba, porque ambos registros son oficiales y pueden conservar a personas que ya se fueron.

La estandarización por causas solo es posible para 2021–2023, usando la propia información CIE-10 que Cuba envía a la OMS sobre la población por edad corregida de la ONEI, y la reportamos porque restringe la lectura anterior más de lo que la respalda. Las tasas brutas cubanas son alrededor del doble de sus valores estandarizados por edad, de modo que comparar tasas brutas cubanas con tasas regionales estandarizadas —habitual en el comentario público— sobrestima la posición de Cuba en torno al doble. Las tasas estandarizadas propias de Cuba para 2022 son 88.5 por 100 000 en cardiopatía isquémica y 51.2 en enfermedad cerebrovascular. Deliberadamente *no* formamos una razón frente a comparadores regionales: las cifras que suelen citarse (del orden de 105 y 34) no son reproducibles a partir de ninguna fuente que tengamos, y los ficheros brutos de la OMS no contienen ningún país latinoamericano con defunciones y población posteriores a 2020, de modo que la comparación no puede hacerse hoy en términos equiparables en ninguna dirección. Entre 2021 y 2022 *todas* las causas estandarizadas cayeron —todas las causas un 27%, respiratorias un 56%, circulatorias un 23%, cardiopatía isquémica un 25%, cerebrovasculares un 13%, diabetes un 35% y neoplasias un 5%— porque 2021 es un pico pandémico. En 2023 el conjunto de causas cayó un 1% más. Una ventana que empieza en un pico pandémico no informa sobre el deterioro de 2024–2025. Por eso no extraemos ninguna inferencia de los movimientos por causa en ninguna dirección. Un diagnóstico sí sobrevive, con un límite de alcance que importa: las causas mal definidas (R00–R99) se mantienen en 0.86–0.98% entre 2021 y 2023 (World Health Organization 2026), lo que es evidencia contra un deterioro de la certificación *en esos años*. No existen datos por causa para 2024–2025, donde se concentra el exceso, de modo que la deriva de codificación en justamente los años que gobiernan el titular queda sin comprobar. El trabajo por causas no puede extenderse más allá de 2023 porque la información de Cuba a la OMS se detiene ahí, razón por la cual ninguna causa entra en la estimación de exceso.

Alrededor del **77%** de los emigrantes tienen entre 15 y 59 años y la edad mediana de quien se va es de unos 30 años (Figura <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>); ambas son distribuciones a priori expertas sintetizadas de los informes de Albizu-Campos y no mediciones, igual que la proporción del 8% de mayores. Los cuadros corregidos de la ONEI permiten una comprobación. La población por edad, los nacimientos y las defunciones por edad entre mediados de 2020 y mediados de 2025 implican que el 10.9% de los emigrantes netos salió antes de los 15 años, el 78.7% entre los 15 y los 59 y el 10.4% con 60 o más, cerca del reparto 15/77/8 usado aquí. El cuadro de 2020 todavía cuenta a algunas personas que ya estaban fuera, porque la ONEI cambió su regla de residencia en 2021, así que parte de estas salidas puede ser anterior. Entre quienes permanecen, la proporción oficial de 60 años y más es del 26.7% a fin de 2025 (cuadro 3.12 de la ONEI; edad mediana $`\sim`$<!-- -->45). Sobre el stock menor del escenario central sería de alrededor del 28%. La salida vacía el centro de la pirámide y se lleva a quienes habrían tenido hijos (Coleman 2006; Lee and Mason 2014). El flujo es mayoritariamente femenino (Albizu-Campos Espiñeira 2025) y se concentra en edades laborales (Figura <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>). La intensidad de la salida varía entre provincias: la emigración neta de La Habana reportada por la ONEI es de alrededor de **$`-`$<!-- -->33 por 1 000** en 2025 (el orden relativo de las provincias es más fiable que los niveles si la contabilidad migratoria nacional está sesgada; mapa en el suplemento (en inglés)). La selectividad de la salida y el envejecimiento que produce son dos vistas del mismo proceso (Figura <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>).

<figure id="fig:mig" data-latex-placement="!htbp">
<img src="../../figures/f15_migracion_es.png" />
<figcaption>La afirmación migratoria, en tres paneles. Izquierda: composición por edades de los emigrantes frente a los residentes que permanecen; la salida es selectiva. Centro: emigración neta en la serie corregida de la ONEI frente a los cubanos que Estados Unidos registró llegando; la ONEI publicó primero <em>llegadas</em> netas para 2021 y 2022. Derecha: el puente desde un piso de asentados ensamblado por los autores hasta el motor migratorio del escenario central. La primera barra es la más próxima a la evidencia, pero no es un libro mayor publicado. El vaciamiento de las edades laborales del panel izquierdo es lo que impulsa el término de envejecimiento de la Figura <a href="#fig:attrib" data-reference-type="ref" data-reference="fig:attrib">5</a>.</figcaption>
</figure>

## Motor demográfico interno y exceso de mortalidad

Reducir la crisis solo a la emigración es incompleto: la emigración puede revertirse, pero los nacimientos que no ocurrieron y una población residual envejecida no. Una distinción útil es la de **pérdida realizada** (dominada por la salida) frente a **inercia futura** (donde el decrecimiento natural pesa cada vez más). En 2019 el saldo natural era todavía ligeramente positivo ($`+`$<!-- -->636); en 2025 las defunciones superaron a los nacimientos en **68 150** (68 064 nacimientos frente a 136 214 defunciones; Figura <a href="#fig:scissors" data-reference-type="ref" data-reference="fig:scissors">2</a>). Ese déficit de 2025 iguala el pico de COVID de 2021 sin pandemia: el decrecimiento natural es ya estructural. La tasa global de fecundidad cayó a 1.29 hijos por mujer en 2025, la más baja desde 1958 y muy por debajo del reemplazo (2.1) (Díaz-Briquets 2014; Bongaarts and Sobotka 2012; Lesthaeghe 2010). La emigración se lleva mujeres jóvenes (flujo mayoritariamente femenino) y quienes permanecen posponen nacimientos ante la escasez. Los nacimientos cayeron un 38% (de $`\sim`$<!-- -->110 000 en 2019 a 68 000 en 2025). Un cálculo aproximado que reparta la caída en “mitad menos mujeres / mitad menor fecundidad” es *solo ilustrativo*: los denominadores de la fecundidad de la ONEI pueden estar ellos mismos inflados por mujeres ausentes, lo que sobrestimaría la mitad atribuida a la tasa; aquí no se afirma una descomposición formal de exposición y tasas específicas de fecundidad por edad. La proporción oficial de 60 y más pasa del 20.4% (2019) al 26.7% (2025), y una proyección oficial anterior llega al 33% en 2035 (ONEI 2025b; Lee and Mason 2014). Bajo un stock menor y vaciado de jóvenes la proporción de ancianos sería mayor; cualquier cifra posterior en gráficos acompañantes es un **bosquejo ilustrativo**, no una estimación por componentes de cohorte. La edad mediana alcanzó los **45** años en 2025 según el reporte oficial (Figura <a href="#fig:aging" data-reference-type="ref" data-reference="fig:aging">3</a>).

<figure id="fig:internal" data-latex-placement="!htbp">
<figure id="fig:scissors">
<img src="../../figures/f2_tijera_es.png" />
<figcaption>Nacimientos frente a defunciones (“la tijera”): las defunciones duplican a los nacimientos en 2025.</figcaption>
</figure>
<figure id="fig:aging">
<img src="../../figures/f4_envejece_es.png" />
<figcaption>Envejecimiento acelerado a medida que se van los adultos en edad laboral (estructura oficial).</figcaption>
</figure>
<figcaption>Motor demográfico interno: decrecimiento natural y envejecimiento acelerado.</figcaption>
</figure>

La esperanza de vida al nacer oficial alcanzó su máximo en 2011–13 (78.5 años) y bajó a 77.7 en 2018–20; una estimación independiente de 2021 la sitúa cerca de 71 años (Albizu-Campos Espiñeira 2023). Esa cifra es la más baja de sus propias variantes para 2021 —también reporta 73.14 excluyendo defunciones por COVID-19, y 73.90 para mujeres—, por lo que debe leerse como el extremo inferior de su propio rango y no como un consenso. El valor de 73.7 para Cuba en 2021, ampliamente citado, procede de otra fuente, el Informe sobre Desarrollo Humano del PNUD, y no de este autor. La serie cubana de largo plazo se analiza en Brønnum-Hansen et al. (2023), que cubre 1955–2020 y no llega a 2021. Esa caída es grande frente a las pérdidas internacionales de la era COVID (Aburto et al. 2022; Msemburi et al. 2023); la esperanza de vida reexpresa la mortalidad en lugar de corroborar de forma independiente el escenario central (series en el suplemento (en inglés)). Las defunciones infantiles subieron de 461 (2018) a 754 (2021) y fueron 674 en 2025; la tasa alcanzó 9.9 por mil en 2025 ($`+`$<!-- -->98% desde 2019).

La descomposición de la mortalidad responde directamente a la pregunta envejecimiento frente a colapso (Figura <a href="#fig:attrib" data-reference-type="ref" data-reference="fig:attrib">5</a>). Cuba registró 136 214 defunciones en 2025 frente a 109 080 en 2019 —27 134 más, o unas 31 300 una vez añadidas las defunciones no registradas estimadas—. En el mismo tramo la población oficial cayó en 1.76 millones, y la del escenario central en 2.33 millones. Entretanto, la población de 60 años y más subió de 2.31 millones en 2019 a 2.51 millones en 2025, ambas observadas. Tres términos dan cuenta del aumento de las defunciones (las medianas no son aditivas, de modo que no suman exactamente). Una población menor debería haber reducido las defunciones anuales en unas **18 300**; el envejecimiento añadió unas **17 600**; y el residual de exceso respecto de la tabla de 2019 es de unas **32 200** al año (rango del 90%: 26 200–38 500), o $`\sim`$<!-- -->335 por cada 100 000 sobre la población oficial. Los efectos del envejecimiento y de la menor población casi se cancelan, de modo que el exceso es más o menos del tamaño del aumento observado. De los dos términos al alza, el envejecimiento es el 35% y el exceso el 65%. La estandarización directa da la misma imagen: la tasa estandarizada por edad subió de 536.2 a 661.3 por 100 000 entre 2019 y 2025 ($`+`$<!-- -->23%), alrededor de la mitad del 46% de alza de la tasa bruta.

El perfil temporal separa dos episodios distintos. El exceso respecto de la tabla de 2019 fue de unas 5 200 defunciones en 2020, alcanzó $`\sim`$<!-- -->62 400 en la ola de COVID-19 de 2021, retrocedió a $`\sim`$<!-- -->14 800 (2022) y $`\sim`$<!-- -->12 700 (2023), y luego subió a $`\sim`$<!-- -->23 600 (2024) y $`\sim`$<!-- -->32 200 (2025). El valle de 2022–2023 separa la ola pandémica del alza posterior, de modo que el aumento de 2024–2025 no es una continuación del pico de 2021; coincide con las crisis de apagones, combustible, medicamentos y arbovirosis, aunque el residual por sí solo no permite descartar la mortalidad pos-aguda por COVID-19 ni cambios de codificación como contribuyentes. Excluyendo 2021 por completo, el total de exceso de 2022–2025 es de $`\sim`$**83 300** (60 700–107 000); incluyéndolo, 2021–2025 da $`\sim`$<!-- -->145 700 (117 300–176 200). Una continuación de escenario para 2026 llega a $`\sim`$<!-- -->36 900 (30 600–43 600), pero esa cifra hereda la continuación supuesta de $`+`$<!-- -->4% en defunciones y no es una observación. Dentro de la simulación, la distribución a priori de las defunciones no registradas es la mayor fuente de amplitud (fijarla estrecha el rango de 2025 en un 23%), seguida del ruido de la tabla de 2019 (18%); cada uno de los demás términos explica un 7% o menos.

La elección del contrafactual importa tanto como cualquier elemento interno de la simulación (Cuadro <a href="#tab:cf" data-reference-type="ref" data-reference="tab:cf">4</a>). La mortalidad ajustada por edad subía antes de la crisis en los tres ajustes: un 0.73% al año en 2006–2019 (intervalo del 95%: 0.40 a 1.06), un 0.42% con un salto de nivel en 2013 ($`-`$<!-- -->0.24 a 1.08), y un 0.95% en 2013–2019 (0.12 a 1.79). El término de salto hace falta porque el conteo de la ONEI de personas de 85 y más cae en 9 168 entre 2012 y 2013 mientras los dos grupos de mayores más jóvenes suben, lo que no es una trayectoria demográfica posible. El alza es por tanto probable, pero su tamaño es incierto. Si hubiera continuado, parte del aumento posterior habría ocurrido sin la crisis; si la mortalidad hubiera mejorado un 0.5–1.0% al año, como referencia externa, el exceso sería mayor.

| Contrafactual | 2025 | 2022–2025 | 2021–2025 |
|:---|---:|---:|---:|
| Continúa la tendencia 2013–2019 ($`+`$<!-- -->0.95%/año) | 25 700 | 63 700 | 123 900 |
| Continúa la tendencia 2006–2019 ($`+`$<!-- -->0.73%/año) | 27 200 | 68 200 | 128 900 |
| Tendencia con salto en 2013 ($`+`$<!-- -->0.42%/año) | 29 300 | 74 400 | 135 800 |
| Tasas de 2019 constantes | 32 000 | 82 700 | 145 000 |
| Mejora del 0.5%/año | 35 200 | 92 400 | 155 800 |
| Mejora del 1.0%/año | 38 400 | 101 900 | 166 400 |
| Tasas de 2019 constantes, simulado | 32 200 | 83 300 | 145 700 |
| Continúa la tendencia, simulado | — | 69 400 | 130 300 |
| **Estimación combinada** | **30 100** | **76 900** | **138 600** |
| rango del 90% | 21 600–37 500 | 48 300–103 600 | 104 000–172 000 |

<a id="tab:cf"></a>Exceso de defunciones bajo distintos contrafactuales. Las filas por encima de la línea son valores puntuales en las medianas de los insumos. Las filas por debajo son medianas de la simulación, y la última es el rango del 90% de la estimación combinada. No es un intervalo de confianza.

La estimación combinada es nuestro enunciado único preferido, porque su rango incluye la elección entre un contrafactual constante y uno al alza: **138 600** defunciones de exceso en 2021–2025 (104 000–172 000), de las cuales 61 700 corresponden a 2021. Contando solo las defunciones registradas, con las tasas de 2019 constantes, el resultado es 120 500 para los mismos años. La elección del año de referencia importa menos: las tasas medias de 2017–2019 quedan a menos del 1% de las de 2019 entre los 65 y los 84 años y un 3% por encima a los 85 y más, de modo que 2019 fue un año comparativamente bueno y el ancla constante infla ligeramente el exceso.

<figure id="fig:attrib" data-latex-placement="!htbp">
<img src="../../figures/f14_atribuible_es.png" />
<figcaption>Por qué suben las defunciones mientras cae la población. Izquierda: cambio en las defunciones anuales frente a 2019, descompuesto en tamaño poblacional, envejecimiento y deterioro de tasas; el punto es el cambio neto observado incluidas las defunciones no registradas estimadas. Derecha: defunciones de exceso respecto de la tabla de 2019, mediana y rango de sensibilidad a los supuestos. 2026 es una continuación de escenario, no una observación. Las bandas son predictivas a priori bajo las marginales indicadas y comparten <span class="math inline"><em>D</em><sub>fac</sub></span> con el escenario central.</figcaption>
</figure>

## ¿Confirman otras series oficiales las defunciones?

De seis series candidatas, dos superan ambas pruebas, y las dos proceden del sistema de pensiones (Cuadro <a href="#tab:proxies" data-reference-type="ref" data-reference="tab:proxies">5</a>, Figura <a href="#fig:proxies" data-reference-type="ref" data-reference="fig:proxies">6</a>).

| Serie | Dispersión | Correlación | Ola de 2021 | Veredicto |
|:---|---:|---:|---:|:---|
| Nuevas pensiones de sobrevivientes | 2.1% | 0.86 | 0.64 | útil |
| Pensiones que terminaron | 3.3% | 0.91 | 0.70 | útil |
| Matrimonios | 6.2% | 0.15 | $`-`$<!-- -->0.50 | no: oficinas cerradas |
| Electricidad residencial | 2.6% | 0.90 | $`-`$<!-- -->0.11 | no: sigue los apagones |
| Ingresos hospitalarios | 5.2% | 0.78 | 1.37 | no: aislamiento en 2021 |
| Residentes en hogares de ancianos | 5.3% | 0.81 | $`-`$<!-- -->0.26 | no: sigue las plazas |

<a id="tab:proxies"></a>Seis series oficiales puestas a prueba para comprobar las defunciones registradas. *Dispersión* es la desviación estándar de la razón con las defunciones registradas alrededor de su propia tendencia hasta 2019 (límite 5%). *Correlación* es con las defunciones registradas anuales en los mismos años (al menos 0.7). *Ola de 2021* es el alza sobre 2017–2019 como fracción del alza de las defunciones registradas (0.5 a 2).

**2021–2022: sin indicios de defunciones ocultas.** Las pensiones de sobrevivientes implican un 0.8% más de defunciones que las registradas (rango del 90%: $`-`$<!-- -->3.7 a $`+`$<!-- -->5.6), y las pensiones que terminaron implican un 6.5% menos ($`-`$<!-- -->10.8 a $`-`$<!-- -->1.9). El valor más alto compatible con alguna de ellas es de alrededor del 6%, dentro del 0–9% que admitimos para las defunciones no registradas. El primer resultado depende de prolongar la lenta caída precrisis de las pensiones de sobrevivientes por defunción; con una razón constante, esas pensiones también quedan por debajo del registro.

**2023–2024: el alza no se confirma.** Las defunciones registradas quedaron un 10% y un 19% por encima del nivel de 2017–2019 en esos años. Las pensiones de sobrevivientes quedaron un 6.4% y un 12.5% por debajo del suyo, y las pensiones que terminaron alrededor de un 2% por encima. Esto no demuestra que el alza registrada sea errónea: una pensión que compra poco y los familiares que viven en el exterior reducen ambos el número de solicitudes. Pero ninguna serie independiente que hayamos encontrado la respalda, de modo que el exceso de 2023–2025 descansa solo en el registro de defunciones. Las series de pensiones terminan en 2024.

**Defunciones mensuales.** Una tendencia lineal con efectos de mes da 65 900 defunciones de exceso en 2021–2025 cuando se ajusta desde 2013, y 72 200 cuando se ajusta desde 2015 (Figura <a href="#fig:methods" data-reference-type="ref" data-reference="fig:methods">7</a>). Es una cota inferior: el método prolonga el alza precrisis de las defunciones como si nadie se hubiera ido, de modo que espera demasiadas defunciones.

<figure id="fig:proxies" data-latex-placement="!htbp">
<img src="../../figures/f16_proxies_es.png" />
<figcaption>Seis series oficiales frente a las defunciones registradas (gris), promedio 2017–2019 = 100. Las series en azul superan ambas pruebas; las naranjas fallan al menos una. Las dos series de pensiones siguen la ola de 2021 y después se separan de las defunciones registradas en 2023–2024.</figcaption>
</figure>

<figure id="fig:methods" data-latex-placement="!htbp">
<img src="../../figures/f17_excess_methods_es.png" style="width:85.0%" />
<figcaption>Exceso de defunciones en 2021–2025 según el método, en miles, con rangos del 90%. La estimación combinada promedia las tasas de 2019 constantes y la continuación de la tendencia precrisis.</figcaption>
</figure>

## Población proyectada

La participación electoral cayó abruptamente entre 2018 y 2023; ese patrón es compatible con ausencia física pero también con abstención, logística y factores políticos, y *no* se usa como recuento de personas.

<figure id="fig:tri" data-latex-placement="!htbp">
<img src="../../figures/f7_triangulacion_es.png" style="width:95.0%" />
<figcaption>Triangulación de los niveles de población a fin de 2025. El escenario central es el estimando del estudio (no un validador); Albizu y viviendas son anclas blandas y cargadas de supuestos, y quedan por debajo de él.</figcaption>
</figure>

El Cuadro <a href="#tab:models" data-reference-type="ref" data-reference="tab:models">6</a> resume los tres escenarios. El enunciado primario de incertidumbre es la envolvente entre escenarios: frente al stock oficial de fin de 2021 (10.89 millones), la brecha a fin de 2025 abarca **1.59–2.25 millones**, o **14.6–20.7%**. El escenario central sitúa la población viva en **8.86 millones** (brecha **2.02 millones**, **18.6%**) frente a 9.43 millones oficiales, con el piso en 9.30 millones y el caso superior en 8.64 millones. La emigración explica alrededor del **90%** de la brecha central, tanto dentro del flujo de 2022–2025 como una vez contado el rezago restante previo a 2021. Medida frente al stock de fin de 2021 que la ONEI publicó primero (11 113 215), la misma población es una brecha de 2.25 millones (20.2%). La continuación a fin de 2026 sitúa el escenario central cerca de **8.57 millones** (envolvente 8.33–9.00 millones). En términos sencillos, entre aproximadamente una de cada siete y una de cada cinco personas contadas oficialmente en 2021 no está, con el escenario central más cerca de una de cada cinco.

| Escenario | Brecha (M) | Brecha % | Pob. fin-2025 (M) | Pob. fin-2026 (M) |
|:---|---:|---:|---:|---:|
| *Nulo: ONEI al pie de la letra* | *1.45* | *13.3* | *9.43* | *9.14* |
| Conservador | 1.59 | 14.6 | 9.30 | 9.00 |
| **Central ajustado por crisis** | **2.02** | **18.6** | **8.86** | **8.57** |
| Superior de estrés | 2.25 | 20.7 | 8.64 | 8.33 |
| *Envolvente (excl. nulo)* | *1.59–2.25* | *14.6–20.7* | *8.64–9.30* | *8.33–9.00* |

<a id="tab:models"></a>Tres escenarios sobre una sola base: el stock oficial de fin de 2021 (10 885 341). Las estimaciones puntuales son de forma cerrada; las bandas del 90% dentro de cada escenario son rangos de sensibilidad a los supuestos. No son intervalos de confianza, no tienen propiedad de cobertura, y ningún parámetro de este trabajo se informa con una verosimilitud.

<figure id="fig:headline" data-latex-placement="!htbp">
<figure id="fig:pop">
<img src="../../figures/f1_poblacion_es.png" />
<figcaption>Población oficial frente a población viva por escenario, 2021–2030 (trayectoria ilustrativa del escenario central en rojo; el tramo posterior a 2026 es un escenario de tendencia no probabilístico).</figcaption>
</figure>
<figure id="fig:cascade">
<img src="../../figures/f3_cascada_es.png" />
<figcaption>Descomposición contable con medianas del escenario central (2021–2025); escenario ilustrativo, no una atribución identificada.</figcaption>
</figure>
<figcaption>Trayectoria poblacional principal y descomposición contable.</figcaption>
</figure>

En el plano regional, América Latina y el Caribe todavía crecen ($`\sim`$+$`0.7\%`$ anual; Cuadro <a href="#tab:region" data-reference-type="ref" data-reference="tab:region">8</a>, aproximaciones de WPP de la ONU y CEPAL). Cuba muestra una pérdida neta de población de alrededor de $`-`$<!-- -->3.2% anual en comparaciones sobre la trayectoria oficial reciente (9 748 007 a 9 434 593). Entre las contracciones en tiempos de paz impulsadas por la emigración, Venezuela es el par regional más cercano (Cuadro <a href="#tab:hist" data-reference-type="ref" data-reference="tab:hist">7</a>); los casos impulsados por desastres no se tratan como pares. Hacia **fin de 2026**, la continuación central implica una pérdida adicional de unas 300 000 personas: población viva cerca de **8.57 millones** (banda entre escenarios 8.33–9.00 M). Hacia fin de 2026 el escenario superior alcanza una brecha de 2.55 millones (23.4%) y el central de 2.32 millones (21.3%).

| Caso | Pérdida acum. | Anual aprox. | Motor dominante |
|:---|---:|---:|---:|
| Venezuela 2013–24 | $`\sim`$<!-- -->25% | 1–3% | emigración |
| Puerto Rico post-2017 (era María) | salida neta grande | — | emigración + desastre |
| Cuba 2021–25 (central) | $`\sim`$<!-- -->18.6% (base oficial) | $`\sim`$<!-- -->3.5–5% | emigración + interno |

<a id="tab:hist"></a>Cuba frente a contracciones seleccionadas impulsadas por la emigración en tiempos de paz. La fila de Cuba usa el escenario central sobre la base oficial de 2021 y por tanto incluye una pequeña corrección restante del padrón ($`U_0`$); no es equiparable con los comparadores. Los comparadores son aproximados y no están armonizados por ventana temporal. La fila de Puerto Rico está confundida por el desastre del huracán María.

| País / región | Crecimiento anual |
|:---|---:|
| Guatemala | $`+1.7\%`$ |
| Bolivia | $`+1.4\%`$ |
| República Dominicana | $`+1.0\%`$ |
| México | $`+0.8\%`$ |
| Colombia | $`+0.7\%`$ |
| *América Latina y el Caribe* | $`+0.7\%`$ |
| Brasil | $`+0.4\%`$ |
| Chile | $`+0.3\%`$ |
| Uruguay | $`+0.1\%`$ |
| Venezuela | $`\approx 0\%`$ (tras $`\sim`$<!-- -->25% de pérdida 2013–24) |
| Cuba | $`-3.2\%`$ |

<a id="tab:region"></a>Crecimiento poblacional anual: Cuba frente a la región (aproximado, redondeado). **La procedencia de las filas difiere y la comparación no es equivalente:** las filas de los pares son promedios plurianuales de la revisión 2024 de WPP de la ONU (United Nations, Department of Economic and Social Affairs, Population Division 2024), mientras que la de Cuba es un cambio de un solo año sobre la serie oficial revisada de la ONEI (9 748 007 a 9 434 593). El propio WPP sitúa a Cuba cerca de 10.9 M y no produciría esta fila. Léase la cifra de Cuba como el ritmo reciente de la propia trayectoria oficial, no como una tasa comparable con WPP.

# Discusión

## Migración

La emigración neta corregida de la ONEI supera las entradas registradas solo por Estados Unidos en todos los años de 2021 a 2024, y el saldo de 2025 admite 317 320 emigraciones externas brutas (neto $`-`$<!-- -->245 264). Solo 2024 queda todavía por debajo de nuestro piso multidestino aproximado. Por eso este trabajo trata el recuento oficial como un techo y lo contrasta con fuentes que corrigen por salida (Figura <a href="#fig:tri" data-reference-type="ref" data-reference="fig:tri">8</a>).

## Exceso de mortalidad respecto de la tabla de 2019

El único caso documentado de revisión a la baja del registro de defunciones es ilustrativo. Usamos la cifra publicada, pero el total previo a la revisión elevaría la mortalidad en exceso de 2022 de $`\sim`$<!-- -->14 800 a $`\sim`$<!-- -->23 800, y el total pospandémico 2022–2025 de $`\sim`$<!-- -->83 300 a $`\sim`$<!-- -->92 200. Este es el anclaje empírico de cuánta holgura tiene demostrablemente el registro: un primer total un 7.5% mayor que el definitivo en un solo año, apenas por debajo del tope del 9% sobre $`D_{\mathrm{fac}}`$, razón por la cual ese tope se mantiene en lugar de elevarse. La inferencia es más débil de lo que parece: una revisión *a la baja* muestra que el registro puede perder defunciones tras su publicación, lo que acota su volatilidad de revisión y no el número de defunciones que omite. Usar esa magnitud para topar un multiplicador de *sub*registro es una heurística, no una observación de subregistro. Corta en ambas direcciones: un registro que puede perder 8 951 defunciones sin explicación no es plenamente confiable, pero uno que publicó un alza del 54% en un solo año en 2021 (de 109 080 a 167 645) tampoco es uno que oculte a gran escala. Las series de pensiones coinciden con esa lectura para 2021–2022, donde dejan margen para que falte como mucho alrededor del 6% de las defunciones. La cifra previa a la revisión es un reporte de prensa (Barrenechea 2023), no una cifra que tengamos en un cuadro de la ONEI, y se clasifica en consecuencia.

Los dos motores se encuentran en la descomposición de la mortalidad. La emigración se lleva adultos en edad laboral, lo que eleva la proporción de ancianos, lo que a su vez eleva las defunciones incluso con un sistema de salud inalterado: eso es lo que mide el término de envejecimiento, unas 17 600 defunciones adicionales al año. Cuánto de ese envejecimiento es inducido por la migración *no* se identifica aquí: el término se calcula sobre la estructura por edades observada de la ONEI, y la transición de la fecundidad cubana ya generaba envejecimiento décadas antes de la crisis, de modo que debe leerse como envejecimiento por todas las causas combinadas, de las cuales la salida selectiva es una. Encima de él se sitúa un alza de las tasas por edad equivalente a $`\sim`$<!-- -->32 200 defunciones al año que el envejecimiento no explica, o $`\sim`$<!-- -->30 100 en la estimación combinada. Se concentra en 2024–2025 y sigue en ascenso en el escenario de 2026. La asimetría relevante para la política pública es que la emigración puede revertirse, mientras que ni esas muertes ni los nacimientos que no ocurrieron pueden hacerlo. Dos propiedades hacen que la estimación de exceso sea más robusta que los escenarios poblacionales junto a los que se presenta. Está menos expuesta a la disputa migratoria que una tasa bruta: $`E_t`$ se mueve solo 2 600 defunciones entre la población oficial y la del escenario central, un 8% del exceso de 2025. Y usa edades observadas en todos los años hasta 2025. *No* es insensible a la tendencia contrafactual, y por eso preferimos la estimación combinada. Sigue siendo condicional a que el registro de defunciones sea casi completo: un supuesto que el centinela de mortalidad infantil hace plausible para las muertes institucionales pero no demuestra, que las series de pensiones respaldan para 2021–2022 y dejan abierto para 2023–2025, y que la distribución a priori de $`D_{\mathrm{fac}}`$ pretende absorber más que resolver. Su debilidad principal es la opuesta a la de los modelos poblacionales: el mecanismo no está identificado. Los apagones, los fallos de ambulancias y de diálisis por falta de combustible, la escasez de medicamentos, la oncología demorada y las olas de arbovirosis de 2025–2026 son todas vías plausibles, y ninguna se estima aquí por separado; la estimación es una asociación con el período de crisis, no una atribución por causa de muerte. Los indicadores de inseguridad alimentaria y anemia del PMA, y la caída del PIB agrícola, se discuten solo como vías *contextuales* amplificadoras (World Food Programme 2024); no entran en $`D_{\mathrm{fac}}`$ ni en la descomposición (Karlinsky and Kobak 2021; Msemburi et al. 2023).

## Población proyectada

El escenario central se mantiene porque la comprobación de consistencia con la mortalidad infantil reduce la necesidad de multiplicadores grandes de defunciones ocultas y concentra la incertidumbre residual en la migración (García et al. 2019; Pérez-Riverol 2026b). No es una estimación puntual identificada: la pérdida absoluta sigue siendo $`\sim`$<!-- -->90% migratoria bajo las distribuciones a priori del escenario central, y $`U_0`$ junto con $`M>1`$ pueden describir el mismo defecto de padrón desactualizado. El padrón electoral y la matrícula escolar sugieren que su emigración adicional puede ser demasiado alta. La envolvente encabeza la lectura, pero no por ser más ancha: la banda del 90% del escenario central (8.48–9.23 M, 0.75 M de amplitud) es de hecho *más ancha* que la envolvente entre escenarios (0.66 M) y rebasa su extremo inferior, aunque su extremo superior queda dentro de la envolvente. Las dos miden cosas distintas —la banda es una dispersión predictiva a priori condicional a un conjunto de supuestos, la envolvente es el rango entre conjuntos de supuestos— y la envolvente encabeza porque lo que realmente determina la respuesta es el desacuerdo sobre los supuestos, no el muestreo dentro de ellos. El enunciado científico principal son los 0.57 millones en que el escenario central queda por debajo de la propia cifra de la ONEI para fin de 2025. La brecha de 2.02 millones (18.6%) frente a la base oficial de 2021 es la suma de esa corrección y los 1.45 millones que la ONEI ya ha publicado; ambas no deben citarse indistintamente. La salida es selectiva por edad y sexo; envejece la isla y deprime estructuralmente la fecundidad (Coleman 2006; Díaz-Briquets 2014; Lee and Mason 2014). El saldo natural, positivo en 2019, cayó a $`-`$<!-- -->68 150 en 2025.

Un censo en 2026 realizado con prácticas estándar sería informativo; la banda de escenario de trabajo a fin de 2026 es de 8.33–9.00 millones y no la trayectoria de 10.9 millones de *World Population Prospects* bajo supuestos de emigración neta todavía bajos (United Nations, Department of Economic and Social Affairs, Population Division 2024).

# Advertencias y limitaciones

**Limitaciones.** No hay censo desde 2012; la regla de $`\sim`$<!-- -->24 meses de la ONEI para contabilizar emigrantes rezaga las salidas recientes; los microdatos de destino son incompletos; los totales administrativos de “asentados” en Estados Unidos no son el stock de la ACS; los supuestos de ocupación de viviendas son frágiles; los bosquejos de envejecimiento no son proyecciones por componentes de cohorte; la esperanza de vida reexpresa la mortalidad; las trayectorias 2026–2030 son escenarios. $`U_0`$ y $`M`$ pueden describir el mismo rezago del padrón; los techos de encuentros en destino pueden inflar el número de personas únicas; los intervalos dentro de un escenario son condicionales a un conjunto de supuestos y no deben leerse como acotación de la incertidumbre estructural, que la recoge el rango entre escenarios. La descomposición de la mortalidad usa seis grupos de edad. Su población por edad es observada hasta 2025, pero es un cuadro de la propia ONEI y depende del registro corregido; solo 2026 se proyecta. El exceso respecto de la tabla de 2019 supone que la mortalidad cubana no habría mejorado ni empeorado después de 2019. La estimación combinada relaja ese supuesto, con pesos que son un juicio nuestro. Ambas comparten $`D_{\mathrm{fac}}`$ con el escenario central, por lo que no son independientes del escenario de recuento. El exceso respecto de la tabla de 2019 es una asociación con el período de crisis, no una atribución por causa de muerte. El alza de las defunciones de 2023–2025 descansa solo en el registro de defunciones: las dos series de pensiones que siguen a las defunciones no la muestran en 2023–2024 y aún no se han publicado para 2025. Todas las series usadas como comprobación son oficiales, de modo que ponen a prueba si las fuentes estatales concuerdan entre sí, no si son correctas. Los indicadores de inseguridad alimentaria son solo contextuales.

El tamaño de la tendencia precrisis de la mortalidad es incierto. Descansa en 14 valores anuales, y no se distingue estadísticamente de cero cuando se admite un salto de nivel en 2013. La elección del contrafactual es tan importante como cualquier incertidumbre interna de la simulación, y la estimación combinada es el único rango de este trabajo que la incluye.

**Estatus.** Este es un preprint y no ha sido revisado por pares. Los tres escenarios son narrativas a priori, no estimadores identificados de una población viva única, y las bandas reportadas son dispersiones predictivas a priori y no error muestral proveniente de los datos.

**Disponibilidad de datos y código.** Los cuadros de la ONEI y una hoja de afirmaciones legible por máquina están en el repositorio público <https://github.com/ypriverol/cubascience>, bajo `demographics/`. Acompañante interactivo: <https://ypriverol.github.io/cubascience/demographics/>. Los scripts Monte Carlo (`scripts/model_*.py`) y la descomposición de mortalidad (`scripts/attributable_mortality.py`) escriben resúmenes en `artifacts/`. PDF suplementario (solo en inglés): `manuscript/en/cuba-depopulation-2021-2026-supplement.pdf` (Pérez-Riverol 2026c). La literatura de terceros se cita, no se redistribuye.

**Conflictos de interés.** Ninguno declarado.

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-aburto2022" class="csl-entry">

Aburto, José Manuel, Jonas Schöley, Ilya Kashnitsky, et al. 2022. “Quantifying Impacts of the COVID-19 Pandemic Through Life-Expectancy Losses: A Population-Level Study of 29 Countries.” *International Journal of Epidemiology* 51 (1): 63–74. <https://doi.org/10.1093/ije/dyab207>.

</div>

<div id="ref-albizu2023le" class="csl-entry">

Albizu-Campos Espiñeira, Juan Carlos. 2023. *La Caída de La Esperanza de Vida Al Nacer En Cuba. De La Crisis Sanitaria a La Humanitaria*. Horizonte Cubano. Cuba Capacity Building Project, Columbia Law School. <https://horizontecubano.law.columbia.edu/news/la-caida-de-la-esperanza-de-vida-al-nacer-en-cuba-de-la-crisis-sanitaria-la-humanitaria>.

</div>

<div id="ref-albizu2024" class="csl-entry">

Albizu-Campos Espiñeira, Juan Carlos. 2024. *Cuba. Una rápida Mirada a La Emigración y La Población*. Horizonte Cubano. Cuba Capacity Building Project, Columbia Law School. <https://horizontecubano.law.columbia.edu/news/cuba-una-rapida-mirada-la-emigracion-y-la-poblacion>.

</div>

<div id="ref-albizu2025" class="csl-entry">

Albizu-Campos Espiñeira, Juan Carlos. 2025. *Cuba: Demographic or Systemic Crisis?* Horizonte Cubano. Cuba Capacity Building Project, Columbia Law School. <https://horizontecubano.law.columbia.edu/news/cuba-demographic-or-systemic-crisis>.

</div>

<div id="ref-press_register_2022" class="csl-entry">

Barrenechea, José Gabriel. 2023. *El Extraño Caso de Los 9 Mil Muertos Desaparecidos En Cuba*. Latinoamérica 21, published in El Universal. <https://www.eluniversal.com.mx/opinion/latinoamerica21/el-extrano-caso-de-los-9-mil-muertos-desaparecidos-en-cuba/>.

</div>

<div id="ref-berdine2018" class="csl-entry">

Berdine, Gilbert, Vincent Geloso, and Benjamin Powell. 2018. “Cuban Infant Mortality and Longevity: Health Care or Repression?” *Health Policy and Planning* 33 (6): 755–57. <https://doi.org/10.1093/heapol/czy033>.

</div>

<div id="ref-bongaarts2009" class="csl-entry">

Bongaarts, John, and Tomáš Sobotka. 2012. “A Demographic Explanation for the Recent Rise in European Fertility.” *Population and Development Review* 38 (1): 83–120. <https://doi.org/10.1111/j.1728-4457.2012.00473.x>.

</div>

<div id="ref-bronnum2023" class="csl-entry">

Brønnum-Hansen, Henrik, Juan Carlos Albizu-Campos Espiñeira, Camila Perera, and Ingelise Andersen. 2023. “Trends in Mortality Patterns in Two Countries with Different Welfare Models: Comparisons Between Cuba and Denmark 1955–2020.” *Journal of Population Research* 40 (2). <https://doi.org/10.1007/s12546-023-09296-w>.

</div>

<div id="ref-coleman2006" class="csl-entry">

Coleman, David. 2006. “Immigration and Ethnic Change in Low-Fertility Countries: A Third Demographic Transition.” *Population and Development Review* 32 (3): 401–46. <https://doi.org/10.1111/j.1728-4457.2006.00131.x>.

</div>

<div id="ref-diazbriquets2014" class="csl-entry">

Díaz-Briquets, Sergio. 2014. “Accounting for Recent Fertility Swings in Cuba.” *Population and Development Review* 40 (4): 677–93. <https://doi.org/10.1111/j.1728-4457.2014.00006.x>.

</div>

<div id="ref-diazbriquets1982" class="csl-entry">

Díaz-Briquets, Sergio, and Lisandro Pérez. 1982. “Fertility Decline in Cuba: A Socioeconomic Interpretation.” *Population and Development Review* 8 (3): 513–38. <https://doi.org/10.2307/1972378>.

</div>

<div id="ref-eclac2022" class="csl-entry">

Economic Commission for Latin America and the Caribbean (ECLAC). 2023. *Latin America and the Caribbean Demographic Observatory 2022*. United Nations ECLAC. <https://doi.org/10.18356/9789210055840>.

</div>

<div id="ref-pagegarcia2020" class="csl-entry">

García, Jenny, Gerardo Correa, and Brenda Rousset. 2019. “Trends in Infant Mortality in Venezuela Between 1985 and 2016: A Systematic Analysis of Demographic Data.” *The Lancet Global Health* 7 (3): e331–36. <https://doi.org/10.1016/S2214-109X(18)30479-0>.

</div>

<div id="ref-hollerbach1984" class="csl-entry">

Hollerbach, Paula E., Sergio Díaz-Briquets, and Kenneth Hill. 1984. “Fertility Determinants in Cuba.” *International Family Planning Perspectives* 10 (1): 12–20. <https://doi.org/10.2307/2948029>.

</div>

<div id="ref-karlinsky2021" class="csl-entry">

Karlinsky, Ariel, and Dmitry Kobak. 2021. “Tracking Excess Mortality Across Countries During the COVID-19 Pandemic with the World Mortality Dataset.” *eLife* 10: e69336. <https://doi.org/10.7554/eLife.69336>.

</div>

<div id="ref-kitagawa1955" class="csl-entry">

Kitagawa, Evelyn M. 1955. “Components of a Difference Between Two Rates.” *Journal of the American Statistical Association* 50 (272): 1168–94. <https://doi.org/10.1080/01621459.1955.10501299>.

</div>

<div id="ref-lee2014" class="csl-entry">

Lee, Ronald, and Andrew Mason. 2014. “Is Low Fertility Really a Problem? Population Aging, Dependency, and Consumption.” *Science* 346 (6206): 229–34. <https://doi.org/10.1126/science.1250542>.

</div>

<div id="ref-lesthaeghe2010" class="csl-entry">

Lesthaeghe, Ron. 2010. “The Unfolding Story of the Second Demographic Transition.” *Population and Development Review* 36 (2): 211–51. <https://doi.org/10.1111/j.1728-4457.2010.00328.x>.

</div>

<div id="ref-minsap_aes" class="csl-entry">

Ministerio de Salud Pública. 2026. *Anuario Estadístico de Salud 2025*. Dirección de Registros Médicos y Estadísticas de Salud.

</div>

<div id="ref-msemburi2023" class="csl-entry">

Msemburi, William, Ariel Karlinsky, Victoria Knutson, Serge Aleshin-Guendel, Somnath Chatterji, and Jon Wakefield. 2023. “The WHO Estimates of Excess Mortality Associated with the COVID-19 Pandemic.” *Nature* 613: 130–37. <https://doi.org/10.1038/s41586-022-05522-2>.

</div>

<div id="ref-onei_census" class="csl-entry">

ONEI. 2022. *Census Postponement and Demographic Programme Notes*.

</div>

<div id="ref-onei_revision" class="csl-entry">

ONEI. 2024. *Effective Population Revision Reported to the National Assembly*.

</div>

<div id="ref-onei_ad" class="csl-entry">

ONEI. 2025a. *Anuario Demográfico de Cuba 2024*. Oficina Nacional de Estadística e Información.

</div>

<div id="ref-onei_2025" class="csl-entry">

ONEI. 2025b. *Indicadores Demográficos 2025 and Anuario Demográfico Tables*. <a href="https://www.onei.gob.cu/poblacion-0" class="uri">Https://www.onei.gob.cu/poblacion-0</a>.

</div>

<div id="ref-onei_aec" class="csl-entry">

ONEI. 2026. *Anuario Estadístico de Cuba 2025*. Oficina Nacional de Estadística e Información.

</div>

<div id="ref-repo" class="csl-entry">

Pérez-Riverol, Yasset. 2026a. *CubaScience Demographics Companion Repository*. <a href="https://github.com/ypriverol/cubascience" class="uri">Https://github.com/ypriverol/cubascience</a>.

</div>

<div id="ref-modeld" class="csl-entry">

Pérez-Riverol, Yasset. 2026b. *Model d Sentinel-Anchored Monte Carlo Implementation*. File `demographics/scripts/model_from_2021.py` in.

</div>

<div id="ref-modele_supp" class="csl-entry">

Pérez-Riverol, Yasset. 2026c. *Model e Vital Reconstruction (HSDS) — Supplementary Materials*. File `demographics/manuscript/en/cuba-depopulation-2021-2026-supplement.pdf` in.

</div>

<div id="ref-destinations" class="csl-entry">

Pérez-Riverol, Yasset. 2026d. *Settled Destinations Ledger (Aggregated Public Statistics)*. File `demographics/data/destinations_settled.csv` in.

</div>

<div id="ref-pew_cuban" class="csl-entry">

Pew Research Center. 2023. *Facts on Hispanics of Cuban Origin in the United States, 2021*. Pew Research Center, Race and Ethnicity fact sheet. <https://www.pewresearch.org/race-and-ethnicity/fact-sheet/u-s-hispanics-facts-on-cuban-origin-latinos/>.

</div>

<div id="ref-preston2001" class="csl-entry">

Preston, Samuel H., Patrick Heuveline, and Michel Guillot. 2001. *Demography: Measuring and Modeling Population Processes*. Blackwell.

</div>

<div id="ref-un_wpp" class="csl-entry">

United Nations, Department of Economic and Social Affairs, Population Division. 2024. *World Population Prospects 2024*. <a href="https://population.un.org/wpp/" class="uri">Https://population.un.org/wpp/</a>.

</div>

<div id="ref-cbp_encounters" class="csl-entry">

U.S. Customs and Border Protection. 2024. *Nationwide Encounters*. CBP Enforcement Statistics; Cuba obtained as a citizenship filter. <https://www.cbp.gov/newsroom/stats/nationwide-encounters>.

</div>

<div id="ref-wfp_cuba" class="csl-entry">

World Food Programme. 2024. *Cuba Country Brief / Food-Security Assessments*.

</div>

<div id="ref-who_mortality_db" class="csl-entry">

World Health Organization. 2026. *WHO Mortality Database: Cuba, ICD-10 Detailed Tabulation*. WHO Department of Data and Analytics. <https://platform.who.int/mortality>.

</div>

</div>
