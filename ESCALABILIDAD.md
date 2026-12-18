# ESCALABILIDAD · de un curso a una red de academias

**Plataforma privada de formación no formal para certificados profesionales**
Base técnica: [Winopo](https://github.com/systemavworks/winopo) · Nicho de entrada: SSCE0110 (Grado C)

| Dato | Valor |
|---|---|
| Documento | Investigación de mercado, límites legales y plan de escalabilidad |
| Fecha | 10-dic-2026 |
| Autor | Aj Fonts · Andalucía |
| Estado | Borrador de trabajo · v1.0 |
| Naturaleza | Investigación y diseño. **No es asesoramiento jurídico.** |
| Alcance | Producto, técnica, economía y cumplimiento. De 1 curso a N academias. |
| Repos relacionados | `systemavworks/winopo` (chasis), `SSCE0110` (material y normativa del nicho) |

> **Cómo se lee.** Cada afirmación lleva su estado: **verificado** (fuente primaria consultada hoy),
> **estimación** (número propio, con el supuesto escrito) o **pendiente** (no se pudo confirmar y bloquea
> una decisión). Si algo no lleva marca, es estimación.

---

## 1. Veredicto

1. **El negocio no es el certificado.** El título oficial solo lo expide la Administración a través de
   centros inscritos. Una plataforma privada no autorizada puede enseñar, evaluar y acreditar *su propio*
   aprovechamiento; no puede emitir el documento oficial ni llamarlo así.
2. **Eso no es un problema legal, es una categoría de producto.** La LO 3/2022 define el *aprendizaje no
   formal* como «el proceso de formación estructurado que no conduce a una titulación, acreditación o
   certificación oficial» (art. 2.2, **verificado**). Esa es la etiqueta, y es una etiqueta noble.
3. **Kodree demuestra el modelo.** Vende cursos no oficiales con certificado propio a 8,25 $/mes y no
   engaña a nadie porque nunca dice «acreditado». El encuadre honesto *es* el producto.
4. **El cuello de botella no es el servidor: es la corrección.** El coste variable real de este negocio
   son las horas de tutoría por alumno. Todo el diseño de escala gira alrededor de eso.
5. **El techo no es técnico, es de rotulación.** Un solo tenant que escriba «certificado de profesionalidad»
   en su landing contamina la marca de toda la red. El control tiene que estar en el código, no en un PDF
   de buenas intenciones.

**Tesis en una frase:** se escala de un curso a una red de academias cuando el producto deja de vender
contenido (que es gratis y público) y empieza a vender **práctica corregida con evidencia trazable**.

---

## 2. Qué se escala (y qué no)

Cinco ejes. Cada uno con su métrica, su techo y su palanca. Confundirlos es lo que hace fracasar estos
proyectos: se invierte en el eje técnico —barato y divertido— cuando el que duele es el de corrección.

| Eje | Métrica | Techo si no se toca | Palanca |
|---|---|---|---|
| **Contenido** | cursos publicados / mes | 1 curso cada 6-10 semanas (tu tiempo) | Programa oficial del BOE + fábrica con IA + revisión humana |
| **Alumnos** | alumnos activos | ~2.000 por nodo (técnico) · ~60 por formador (corrección) | Cola, R2 sin egreso, rúbricas y corrección asistida |
| **Tenants** | academias activas | 0 (no existe el modo) | Multi-tenant de Winopo + onboarding de 1 día |
| **Ingresos** | € / mes y margen bruto | 1 producto, 1 precio | Suscripción + pago único + licencia B2B |
| **Cumplimiento** | reclamaciones de rotulación | 1 (mata la marca) | Linter de reclamos + sello + contrato de tenant |

### 2.1 La escalera

```
  FASE 0                FASE 1                FASE 2                FASE 3
  1 curso           10-20 cursos           N academias          red + itinerarios
  1 marca           catálogo propio        multi-tenant          + centros inscritos
  ────────►         ────────►              ────────►             ────────►
  valida            fábrica de             el producto           el sector
  la cuota          contenido              es el software        usa tu estándar
```

Cada flecha es una **puerta** con un número (ver §14). No se pasa por intuición.

---

## 3. El límite duro: lo que no puede crecer

Este es el único apartado que no admite interpretación. Base verificada hoy:

- **LO 3/2022, art. 2.1** — aprendizaje formal: «el proceso de formación estructurado conducente a una
  titulación, acreditación o certificación oficial».
- **LO 3/2022, art. 2.2** — aprendizaje no formal: «el proceso de formación estructurado que **no** conduce
  a una titulación, acreditación o certificación oficial». *(texto literal, verificado)*
- **RD 34/2008** (el que regulaba los certificados de profesionalidad): **derogado** con efectos
  23/07/2023, salvo el anexo IV; ese anexo IV se deroga el 04/03/2025 por el RD 86/2025. *(verificado en
  la nota de vigencia del BOE)*
- Sistema vigente: **LO 3/2022 + RD 659/2023**, con **grados A, B, C, D y E** (art. 4 RD 659/2023,
  **verificado** por índice). Los antiguos «certificados de profesionalidad» son hoy **certificados
  profesionales de Grado C**.
- **Registros**: la ley crea el Registro Estatal de Formación Profesional (arts. 14-15), el Registro Estatal
  de Acreditaciones de Competencias (arts. 16-18) y el **Registro General de Centros de Formación
  Profesional** (arts. 19-21, **verificado** por índice). Sin inscripción no hay oferta oficial.
- **RD 86/2025**: evaluación y acreditación de **competencias básicas** por experiencia laboral y vías no
  formales (**verificado**). Es la puerta del PEAC, y no expide títulos de Grado C.

### 3.1 Tabla de rotulación

Regla operativa: **describe lo que haces, nunca lo que hace la Administración.**

| Reclamo en la web | ¿Viable? | Condición |
|---|---|---|
| «Curso **SSCE0110** · Docencia de la FPE» | ✅ Sí | Uso descriptivo del código oficial |
| «Formación alineada con el **programa oficial** (RD 1697/2011, anexo IV)» | ✅ Sí | El texto legal no está protegido (art. 13 TRLPI) |
| «**Diploma de aprovechamiento** verificable con QR» | ✅ Sí | Emitido por tu marca, sin símbolos oficiales |
| «Te preparamos para el **procedimiento de acreditación de competencias**» | ✅ Sí | Describiendo el trámite real |
| «**Certificado de profesionalidad** SSCE0110» / «Título oficial» | ❌ **No** | Solo lo expide la Administración vía centro inscrito |
| «**Homologado** / acreditado por la Junta / baremable» | ❌ **No** | Publicidad engañosa + denominación pública |
| Logos del SEPE, Junta de Andalucía, UE o FSE | ❌ **No** | Uso indebido de imagen institucional |
| «**Bonificable por Fundae**» | ⚠️ Solo con estructura | Requiere entidad inscrita en el Registro Estatal de Entidades de Formación y curso dentro del sistema (*formación en el trabajo*, art. 33 Ley 3/2023 — **verificado** en SEPE) |

**Qué se arriesga al cruzar la línea** (estimación jurídica, a confirmar): publicidad engañosa (Ley
34/1988), actos de engaño y competencia desleal (arts. 5 y 7 Ley 3/1991), información precontractual y
prácticas desleales (TRLGDCU). En el extremo —cobrar por un título oficial que no puedes entregar— estafa
(art. 248 CP). El escenario realista no es penal: es **denuncia de un centro inscrito a Consumo →
expediente → retirada de la web en plena campaña**.

> **Pendiente y bloqueante.** Si el régimen sancionador de la LO 3/2022 (Título VI, arts. 90 y ss.) alcanza
> a una plataforma no inscrita que use la denominación, o si el encaje es solo consumo/publicidad. Una
> consulta de una hora lo resuelve y condiciona el copy de toda la web.

---

## 4. El modelo que se copia (y el que no)

Datos de kodree.com leídos hoy (**verificado**):

| Dimensión | Kodree | Tu nicho |
|---|---|---|
| Qué vende | Habilidades tech | El papel que hace falta para trabajar |
| Precio | 98,99 $/año · 39,99 $/mes · 199,99 $ lifetime | 249 € curso · 390 € ruta · 990 €/año academia |
| Certificado | Propio, al 100% + proyectos | Propio **+ dossier de evidencias** para el PEAC |
| Método | «80% práctica», 1.500+ tareas | Igual, pero con **rúbrica explícita** |
| Soporte | AI Buddy + comunidad | Tutor humano + IA de primer pase |
| Extra | «Crea un curso en segundos» con IA | Fábrica de contenido desde el anexo oficial |

**Se copia:** el encuadre honesto del certificado, la suscripción barata, el «aprende haciendo», la IA como
tutor y como fábrica, el reembolso sin fricción.
**No se copia:** su cliente no necesita el papel. El tuyo sí. Eso cambia el producto entero: hay que
**llevar al alumno hasta el título oficial por una vía legal** (PEAC, centro inscrito asociado, o el propio
alumno presentándose por su cuenta). Sin ese puente vendes un curso bonito; con él, vendes un itinerario.

---

## 5. El nicho y la ventana temporal

No es un mercado cualquiera: es **la puerta de entrada del sector**. Y hay una ventana de 2-3 años que no
se va a repetir.

### 5.1 Por qué SSCE0110 primero

- **Nivel 3, 380 h**: 340 h formativas + 40 h de prácticas (MP0353), sobre RD 1697/2011 anexo IV
  actualizado por RD 625/2013. Desglose verificado en este mismo repo:
  `MF1442_3` 60 h · `MF1443_3` 90 h · `MF1444_3` 100 h · `MF1445_3` 60 h · `MF1446_3` 30 h.
- **Es requisito para impartir otros certificados.** Quien lo saca, en la mayoría de los casos quiere ser
  formador → **cliente recurrente** con LTV alto y con una necesidad evidente: el siguiente certificado.
- **Demanda estructural, no de moda.** Cada convocatoria de formación subvencionada exige docentes
  acreditados. La demanda no depende del ciclo económico; depende de las convocatorias, que son anuales.

### 5.2 La ventana: dos códigos conviviendo

| Código | Situación | Búsqueda | Competencia |
|---|---|---|---|
| `SSCE0110` | Histórico, derogado el 04/03/2025 (RD 34/2008 anexo IV) | Alta y decreciente | Alta |
| `SSC_C_017_5B` | Nuevo, Grado C (tu README cita RD 86/2026 — **pendiente de verificar**) | Baja y creciente | **Casi nula** |

**Estrategia:** una página por código, canónicas separadas, aviso de vigencia en la del código antiguo y
redirección suave («este certificado se corresponde hoy con…»). Quien posicione el código nuevo primero se
queda la década. Es el mismo patrón que ya aplicas en el portfolio: contenido versionado, nunca sobrescrito.

⚠️ **Riesgo documental.** En tu `README.md` el código nuevo aparece asociado al **RD 86/2026**, pero el
**RD 86/2025** que sí se pudo verificar trata de competencias básicas. Antes de publicar nada: confirmar la
norma exacta y la fecha de efectos. Un código mal citado en una landing de formación es exactamente el tipo
de detalle que un competidor usa en una denuncia.

---

## 6. Escalabilidad del contenido: la fábrica

El contenido es gratis (está en el BOE) y a la vez es caro (hay que convertirlo en práctica). Ese es el
negocio de la fábrica.

### 6.1 La materia prima es libre

El programa formativo publicado en el BOE **no está protegido** por propiedad intelectual: el art. 13
TRLPI excluye las disposiciones legales y reglamentarias. Puedes tomar los resultados de aprendizaje, los
criterios de evaluación y los contenidos del anexo IV y construir encima sin licencia. Lo que **no** puedes
copiar es el manual comercial del centro, el de la editorial ni el material de otro formador. Esa frontera
ya está resuelta en este repo (`.gitignore` + material propio).

### 6.2 El pipeline de un curso (de anexo a curso publicado)

```
ANEXO BOE ──► parser ──► RA / CE / contenidos ──► guion de práctica
                                    │
                                    ├──► banco de ítems (clave fija, revisada a mano)
                                    ├──► tareas con rúbrica (3-5 criterios, 4 niveles)
                                    ├──► entregables tipo (portfolio, programación didáctica)
                                    └──► texto de lección (IA + revisión humana)
                                                    │
                                            PUBLICAR (versionado por RD)
```

**Regla dura (heredada de Winopo):** la IA **nunca** fija la clave de un test ni la nota. Propone; un humano
aprueba. Se guarda quién aprobó y cuándo en `audit_log`. Sin eso, el producto no es defendible ante un
alumno que recurre.

### 6.3 Coste por curso

| Concepto | Manual | Con fábrica | Supuesto |
|---|---|---|---|
| Extracción del programa | 6-10 h | 1 h | Parser + revisión |
| Banco de ítems (150-200) | 25-40 h | 6-8 h | IA propone, humano valida |
| Tareas + rúbricas (12-20) | 20-30 h | 8-10 h | Rúbrica reutilizable entre cursos |
| Vídeo (opcional) | 40-60 h de material | igual | **Se puede no grabar** en F0-F1 |
| Coste externo | 1.500-4.000 € | 0 € | Si lo produces tú |

**Decisión recomendada:** **no grabar vídeo en F0 ni F1**. Texto + práctica + rúbrica es 10× más rápido,
10× más barato y —esto es lo importante— **se puede evaluar**. Kodree ya demuestra que el vídeo no es el
producto; el ejercicio sí.

---

## 7. Escalabilidad de la corrección: el cuello de botella real

Aquí se decide si el negocio tiene margen del 20% o del 85%.

### 7.1 Los números

| Modo de corrección | Horas / alumno | Coste a 20 €/h | Margen sobre 249 € |
|---|---|---|---|
| Todo a mano, sin rúbrica | 6-8 h | 120-160 € | 89-129 € |
| Rúbrica explícita + plantillas | 3-4 h | 60-80 € | 169-189 € |
| IA de primer pase + muestreo humano | 1-1,5 h | 20-30 € | **219-229 €** |
| Entre iguales + auditoría por muestreo | 0,5-1 h | 10-20 € | 229-239 € |

*(estimaciones propias; supuesto: 5 módulos con 2-3 entregables evaluables cada uno)*

**Conclusión:** el margen no lo decide el hosting. Lo decide **cuántas rúbricas reutilizables** tengas
escritas antes del primer alumno.

### 7.2 Las cinco palancas, en orden de retorno

1. **Rúbrica estructurada** (criterios + niveles + descriptores). Convierte «corregir» en «marcar casillas y
   escribir dos frases». Es lo primero que hay que escribir, antes de la lección 1.
2. **IA como primer pase**, con salida siempre revisable: propone nivel por criterio y **cita el fragmento**
   del entregable que lo justifica. El humano acepta o corrige. Queda registro de ambos.
3. **Muestreo**: si IA y rúbrica coinciden y el alumno no recurre, no se revisa a mano. Se audita un 10%
   aleatorio por cohorte.
4. **Corrección entre iguales** en los entregables de menor peso (foros, análisis de caso), con rúbrica
   idéntica y auditoría del tutor sobre una muestra.
5. **Cohortes**: agrupar por convocatoria multiplica la eficiencia del tutor (una sesión para 30 en vez de
   30 correos). Convierte coste variable en coste fijo.

### 7.3 Capacidad por formador

| Modelo | Alumnos simultáneos por formador |
|---|---|
| Manual, sin rúbrica | 15-20 |
| Rúbrica + plantillas | 40-50 |
| Rúbrica + IA primer pase + cohortes | 100-150 |
| + entre iguales y auditoría por muestreo | 250-400 |

Ese salto —**de 20 a 300 por formador**— *es* la escalabilidad del negocio. Todo lo demás es fontanería.

---

## 8. Escalabilidad técnica: de Winopo a la plataforma

El chasis existe, pero su valor **no son las tablas**: son cuatro decisiones de diseño ya probadas. Conviene
decirlo con precisión, porque es fácil sobrevalorar lo que hay.

**Lo que Winopo tiene implementado hoy** (verificado leyendo `migrations/` el 10-dic-2026): `0001_base`
(extensiones y la función `winopo_tenant()`), `0002_identidad` (`tenant`, `app_user`, `membership`, `sesion`)
y `0003_audit_log`. Son **cuatro tablas y una función**. Las migraciones `0004`–`0017` son **números
reservados**: su cabecera declara qué tablas crearán (`archivo`, `temario`, `tema_version`, `pregunta`,
`test`, `job`, `supuesto`, `correccion`, `video`, `consent`, `billing`, `especialidad_tarifa`,
`bolsa_ensayo`, `liquidacion_evaluador`) pero **no hay DDL todavía**. La fase F1 no ha empezado.

Conclusión honesta: **no heredas un esquema, heredas el diseño del esquema y la disciplina de trabajo**. Eso
sigue siendo lo caro de acertar, pero cambia el plan: hay que **escribir migraciones**, no solo renombrar
dominio.

### 8.1 Qué se hereda (diseño, no código)

| Pieza | Dónde está | Uso aquí |
|---|---|---|
| Postgres 16 + **RLS forzada** con `winopo_tenant()` | `0001`, `0002` | Aislamiento por escuela. Sin contexto de tenant, cero filas |
| Políticas de arranque `membership_propia` y `sesion_por_token` | `0002` | Login y validación de cookie antes de conocer el tenant |
| `sesion.token_hash` (SHA-256) | `0002` | Igual: el token en claro solo vive en la cookie |
| Tres ámbitos: `tenant` / `plataforma` / `admin` | `docs/alcance-v0.md` §3 | El catálogo de certificados y `credencial` van a `plataforma` |
| `audit_log` append-only **por trigger** | `0003` | Trazabilidad de evaluación, corrección y rotulación |
| `membership` como tabla de roles | `0002` | Cambiar el `CHECK`: `alumno`, `docente`, `tutor`, `admin` |
| Un binario, dos perfiles (`api` / `worker`) | `ARCHITECTURE.md` | PDF y emisión de credenciales en el worker |
| Convenio de migraciones: `NNNN_`, sin huecos, RLS en la misma migración, una aplicada no se edita | `migrations/README.md` | Se copia tal cual; los stubs `0004`–`0017` ya reservan un número por fase |
| `app_user` con `anonimizado_en` | `0002` | Supresión sin romper el histórico de actas y credenciales |

**Qué NO se hereda:** nada de temario, entregas, corrección, cobro, archivos ni consentimiento. Existen como
número reservado y una línea de comentario. El trabajo real de F1–F3 de este producto es ese, escrito desde
cero con las convenciones de arriba.

### 8.2 Qué hay que añadir

Primero, **ocupar los números reservados** que ya encajan (no son tablas nuevas, son fases que Winopo aún no
ha escrito y aquí sí hacen falta desde el día uno):

| Necesidad | Número reservado | Decisión |
|---|---|---|
| Material didáctico versionado | `0005_temario`, `0006_tema_version` | Reutilizar el diseño tal cual |
| Autoevaluación | `0007_pregunta`, `0008_test` | Reutilizar; la clave la fija la rúbrica, nunca la IA |
| Entregables y evidencias | `0004_archivo` (key R2, `sha256`, mime, bytes) | Reutilizar: el hash por entregable ya está previsto |
| Corrección con criterios | `0011_correccion` (`entrega`, `correccion`, `correccion_item`) | Reutilizar y añadir la rúbrica versionada |
| Cobro B2C y B2B | `0014_billing` (`compra`, `factura`, `cupon`, `stripe_event`) | Reutilizar: `factura` sirve igual para el alumno y para la escuela |
| Cola de trabajo | `0009_job` | Reutilizar para PDF, credenciales y correo |
| RGPD | `0013_consent` | Reutilizar y añadir los datos legales del tenant |

Y después, lo que **no existe en Winopo** y hay que diseñar (9 tablas, con su ámbito declarado):

```
-- ámbito plataforma: catálogo normativo, cross-tenant y de solo lectura
certificado(codigo, nombre, nivel, rd, boe_url, vigente_desde, vigente_hasta)
modulo_formativo(certificado_id, codigo, horas, orden)
criterio_evaluacion(modulo_id, codigo, texto)          -- extraído del anexo del RD

-- ámbito tenant: RLS forzada, todo lleva tenant_id
curso(id, tenant_id, certificado_id, modalidad, precio, estado, temario_version_id)
matricula(id, tenant_id, curso_id, user_id, compra_id, estado, iniciada_en, titulada_en)
rubrica(id, tenant_id, curso_id, version, publicada_en)
rubrica_criterio(id, rubrica_id, codigo, texto, peso, niveles_json)
tenant_legal(tenant_id, razon_social, cif, n_inscripcion, centro_inscrito, textos_json)

-- ámbito plataforma: única excepción pública
credencial(id, tenant_id, curso_id, user_id, hash, url_publica, estado, emitida_en, revocada_en)
```

`tenant_legal.centro_inscrito` nace **`false`** y el binario no ofrece emisión oficial mientras lo sea. No es
una columna informativa: es la puerta del modelo C.

`credencial` es la **única excepción pública** del sistema: endpoint de verificación que devuelve solo
`hash + curso + fecha + estado` (nunca nombre, email ni DNI), con rate limit. Es el mismo patrón que Winopo
ya tiene decidido para el perfil opt-in del preparador: la excepción vive en `plataforma` y **no relaja la RLS
de `tenant`**.

**Dónde viven estas tablas.** No se añaden al repositorio de Winopo: producto distinto, base distinta y
despliegue distinto, que es la misma regla que Winopo aplicó frente a Billka. Se copia el esqueleto
`0001`–`0003` y se sigue desde `0004`. Lo que **sí** se comparte es la convención: un número por fase,
reservado antes de empezar, para que el orden no se rompa (D11).

### 8.3 Umbrales y qué hacer en cada uno

*(estimaciones sobre un VPS 8 GB / 4 vCPU, Postgres en el mismo nodo, worker separado)*

| Alumnos activos | Cuello | Acción | Coste/mes |
|---|---|---|---|
| 0-500 | Ninguno | Nada | 30-50 € |
| 500-2.000 | PDF (WeasyPrint: 0,3-2 s y 100-300 MB por proceso) | Limitar concurrencia a 1-2 por vCPU, cola con prioridad | 50-80 € |
| 2.000-10.000 | Conexiones y escrituras de intentos | PgBouncer, réplica de lectura, índices por `tenant_id` | 150-250 € |
| 10.000+ | Vídeo y picos de convocatoria | R2/CDN, caché de catálogo, worker en nodo aparte | 300-600 € |
| 50.000+ | Alcance multi-región | Solo si hay clientes fuera de España | 800 €+ |

**Datos para desdramatizar:** 1 M de respuestas ocupa 200-400 MB; un test de 30 preguntas es **una**
petición; 1.000 alumnos examinándose 10 minutos son ~2 req/s. El sistema no se rompe por alumnos: se rompe
por **PDF y vídeo**, que son trabajos de cola, no de request.

**La ventaja de R2:** egreso a 0 €. 45 h de vídeo a 1 Mbps ≈ 20 GB por curso; servidas desde S3 con 100.000
reproducciones costarían más que todo el resto de la infraestructura. Con R2, no.

### 8.4 Lo que **no** se hace

- **Microservicios.** Un binario y un worker. Esta escala no los justifica.
- **Redis.** La cola en Postgres aguanta miles de trabajos/hora (decisión ya escrita en Winopo, migración
  `0009_job` reservada).
- **Kubernetes.** Un VPS y un `systemd` bien hecho llegan a 10.000 alumnos.
- **WebSockets para el progreso.** Guardar al enviar, no en tiempo real.

---

## 9. Escalabilidad comercial: de marca a red

### 9.1 Los cuatro modelos (y el orden correcto)

| # | Modelo | Legalidad | Margen | Cuándo |
|---|---|---|---|---|
| **A** | Formación no formal + diploma propio (Kodree puro) | ✅ Total | Alto | **Ahora** |
| **B** | Preparación del dossier de evidencias para el PEAC | ✅ Total | Medio-alto | Con 20 alumnos |
| **C** | **White-label para centros *inscritos***: ellos expiden el oficial, tú pones la herramienta | ✅ Total (ellos son los autorizados) | **El mejor: recurrente** | Mes 6-12 |
| **D** | B2B bonificado (Fundae) | ⚠️ Requiere entidad inscrita o socio | Alto pero burocrático | Año 2 |

**A da caja y marca. C da escala y convierte el producto en infraestructura del sector.** No compiten: **C es
A con el tenant ocupado por una academia en vez de por ti**. Es el modelo para el que Winopo ya tiene escrito
el esqueleto (F0 en verde, identidad y RLS probadas): aquí solo cambia el rol que ocupa el tenant.

### 9.2 Por qué el tenant es el producto

- **Coste marginal ≈ 0.** Un tenant más son filas, no servidores.
- **Ingreso recurrente** y predecible: 990 €/año por academia (hasta 100 alumnos).
- **El riesgo legal lo asume quien puede asumirlo**: el centro inscrito emite el título; tú emites la
  herramienta. El contrato dice exactamente eso.
- **Efecto red sin marketplace**: no cobras comisión (evitas problemas de intermediación y de consumo), pero
  cada academia trae su alumnado, su contenido y su marca.
- **Barrera de salida alta:** actas, histórico de evaluaciones y credenciales emitidas viven en tu sistema.

### 9.3 Economía del tenant

| Concepto | Valor |
|---|---|
| Precio | 990 €/año (≤100 alumnos) · 2.490 €/año (≤500) |
| Coste de servir | 8-20 €/año (almacenamiento + PDFs) |
| Onboarding | 4-8 h la primera vez, 1 h las siguientes |
| Churn esperado | 10-15% anual (si el producto se usa de verdad) |
| LTV a 3 años | 2.400-3.000 € menos soporte |

Con **10 tenants** el negocio cubre su infraestructura y su contenido para todo el año. Con **50**, financia
un equipo.

### 9.4 El embudo que sí escala

| Canal | CAC estimado | Comentario |
|---|---|---|
| SEO por código de certificado (2 códigos × 20 certificados) | 0-20 € | **El activo principal.** Página estática por curso |
| Contenido de utilidad (guías del PEAC, plantillas de programación didáctica) | 0-15 € | Enlazable, citable, sin caducidad |
| Comunidad de formadores | 10-30 € | Convierte alumnos en tenants |
| Ads | 60-150 € | Solo para validar mensaje, nunca como canal base |
| Partnerships con centros inscritos | 0 € | Venta de tú a tú; 2-3 llamadas por cierre |

---

## 10. Escalabilidad del cumplimiento

Un incumplimiento no escala: se multiplica. Con 1 marca controlas el copy; con 30 tenants y 200 alumnos no.

### 10.1 Lo que hay que meter en el código (no en un manual)

| Control | Dónde vive | Qué hace |
|---|---|---|
| **Linter de reclamos** | CMS, al publicar | Bloquea «certificado de profesionalidad», «oficial», «homologado», «Junta», «SEPE», «baremable», «subvencionado» en campos públicos. **Fail-closed.** |
| **Sello obligatorio** | Ficha, carrito, diploma, email | «Formación no formal. No conduce a certificación oficial.» Junto al CTA, no en el footer en gris |
| **Modo centro inscrito** | Feature flag | Desactivado por defecto; solo con CIF + nº de inscripción verificados **a mano**. Hasta entonces, el botón de emisión oficial **no existe en el binario** |
| **Registro de aprobaciones** | `audit_log` | Quién aprobó cada ítem, cada rúbrica y cada corrección |
| **Verificación pública** | Endpoint | Solo `hash + curso + fecha + estado`. Sin datos personales. Rate limit |

### 10.2 RGPD a escala multi-tenant

| Rol | Quién | Obligación |
|---|---|---|
| **Responsable** | La escuela (tenant) respecto de su alumnado | Informar, base jurídica, derechos |
| **Encargado** | Tú, respecto de los datos que gestionas para ella | **Contrato del art. 28 RGPD** — un modelo, firmado N veces. **Esto es lo que hace escalable el cumplimiento** |
| **Responsable** | Tú, respecto de tu propio alumnado (modelo A) | RAT, política de privacidad, cookies |

Puntos finos que solo aparecen al crecer:

- **Evidencias de vídeo (microclase)**: dato personal, potencialmente de terceros (compañeros de clase).
  Base jurídica, finalidad, plazo de conservación y borrado. **EIPD** si se analiza el vídeo automáticamente.
- **Credencial verificable pública**: nombre + curso visibles. Consentimiento explícito y opción de mostrar
  solo iniciales.
- **Encargados y transferencias**: Stripe, Cloudflare, hosting. Elegir región UE donde se pueda y
  documentarlo (R2 tiene jurisdicción UE).
- **Retención**: actas y evaluaciones se conservan años (defensa ante reclamación); los vídeos, no.

### 10.3 Consumo

- **Desistimiento 14 días**: el contenido digital pierde la excepción si se ejecuta con consentimiento
  expreso y renuncia documentada (art. 103.m TRLGDCU). Si no, asume devoluciones.
- **Información precontractual** (art. 97 TRLGDCU): duración, precio total, requisitos técnicos, naturaleza
  **no oficial** de la formación. Debe estar antes del pago.
- **Accesibilidad**: WCAG 2.2 AA. La normativa europea de accesibilidad (EAA, exigible desde 2025) exceptúa
  a las microempresas en servicios, pero **esa exención se pierde al crecer** y no cubre la contratación
  pública. Diseñar accesible desde el inicio sale gratis; retrofitear, no. *(transposición española:
  **pendiente de verificar**)*
- **IA**: transparencia sobre contenido generado y sobre el tutor automático (art. 50 del Reglamento europeo
  de IA). Nunca presentar la corrección de IA como evaluación humana.

### 10.4 Contrato de tenant: las cinco cláusulas que importan

1. **Quién es responsable del tratamiento** y quién encargado (con DPA anexo).
2. **Prohibición de rotular** como oficial lo que no lo es; el tenant responde de su copy y de su publicidad.
3. **Propiedad del contenido**: suyo el que sube, tuyo el que generas; licencia de uso para operar.
4. **Credenciales y actas**: portabilidad al salir (CSV/PDF), en 30 días; borrado a los 90.
5. **Suspensión inmediata** por reclamación fundada de rotulación. Sin preaviso.

---

## 11. Escalabilidad económica

### 11.1 Escenarios (modelo, no promesa)

*Supuestos: 249 € por curso, 390 € por ruta (el 30% de alumnos la elige), 990 € por tenant, coste variable
de corrección 35 €/alumno en el escenario base (rúbrica + IA). Ingreso medio por alumno: 291 €. No se
descuentan la comisión de Stripe (~1,8%) ni impuestos.*

| | 100 alumnos | 1.000 alumnos | 10.000 alumnos |
|---|---|---|---|
| Ingreso cursos/rutas | 29.100 € | 291.300 € | 2.913.000 € |
| Ingreso tenants (10% del alumnado) | 0 € | 9.900 € | 99.000 € |
| **Ingreso total** | **29.100 €** | **301.200 €** | **3.012.000 €** |
| Corrección | 3.500 € | 35.000 € | 350.000 € |
| Infraestructura | 960 € | 2.400 € | 12.000 € |
| Contenido (amortizado) | 4.000 € | 4.000 € | 12.000 € |
| Equipo | 0 € | 0 € | 120.000 € |
| **Margen bruto** | **~20.600 €** | **~259.800 €** | **~2.518.000 €** |

Lectura: con **100 alumnos** ya se paga todo y sobra para el año siguiente. Con **1.000** el negocio es
serio y el fundador vive de él. Los 10.000 no son un objetivo: son la consecuencia de tener tenants.

### 11.2 Puntos de equilibrio

| Concepto | Break-even | Cálculo |
|---|---|---|
| Infraestructura | **1 alumno/mes** | 80 € ÷ 249 € |
| Contenido de un curso | **8-16 alumnos** | 2.000-4.000 € ÷ 249 € |
| Sueldo de una persona | **~140 alumnos/año o 30 tenants** | 30.000 € ÷ 210 € de margen · 30 × 990 € |
| Rentabilidad real del proyecto | **~40 alumnos + 3 tenants** | Cubre costes, tiempo y contenido nuevo |

### 11.3 Dónde está el apalancamiento

| Palanca | Efecto |
|---|---|
| Sustituir corrección manual por rúbrica + IA | ×3 en margen por alumno |
| Añadir tenants | Ingreso recurrente con coste marginal ~0 |
| Reutilizar rúbricas entre certificados | Coste de curso nuevo baja 40-50% |
| SEO por código | CAC → 0 y no caduca |
| Suscripción de repaso (9 €/mes) | Ingreso residual de alumnos ya formados |

### 11.4 Dónde **no** está

- **En grabar más vídeo**: sube el coste y no sube el precio.
- **En más funcionalidades**: los alumnos pagan por ser corregidos, no por un panel bonito.
- **En Ads**: con 60-150 € de CAC y 249 € de precio, el margen se lo come la publicidad.

---

## 12. Escalabilidad del equipo y del soporte

### 12.1 Qué absorbe una sola persona

| Función | Hasta | Después |
|---|---|---|
| Soporte por email | 300 alumnos | Base de conocimiento + respuestas guardadas |
| Corrección | 40-50 alumnos simultáneos | Tutor a tiempo parcial |
| Contenido nuevo | 1 curso / 6 semanas | Fábrica + revisor freelance |
| Facturación y cobros | Automático | Igual |
| Cumplimiento | Revisión anual | Consulta legal puntual |

### 12.2 Cuándo contratar (en orden)

1. **Tutor** (freelance, por cohorte) — cuando la corrección pase de 15 h/semana.
2. **Revisor de contenido** (freelance) — cuando haya más de 3 cursos en producción a la vez.
3. **Persona de soporte y éxito de tenant** — a partir de 8-10 tenants.
4. **Desarrollo** — solo si el roadmap técnico se bloquea más de 6 semanas seguidas.

### 12.3 Soporte que no escala (y hay que matar pronto)

- WhatsApp personal como canal principal.
- Contestar dudas de contenido que ya están en la FAQ → convertirlas en lección.
- Llamadas de 40 minutos con alumnos que no han abierto el curso → onboarding asíncrono grabado.

---

## 13. Riesgos que solo aparecen al crecer

| Riesgo | Cuándo aparece | Señal temprana | Mitigación |
|---|---|---|---|
| **Un tenant rotula mal** | 2º tenant | Alguien publica «oficial» en su landing | Linter + cláusula + auditoría mensual del copy de tenants |
| **Contenido desactualizado** | Cambio de BOE | Un alumno cita un módulo que ya no existe | Contenido versionado por RD + fecha de revisión visible |
| **Competencia de un tenant** | 10 tenants | Una academia copia tu método y se va | El valor está en el histórico y las actas, no en el temario |
| **Dependencia de una persona** | Baja | Te pones enfermo y se para la corrección | Segundo corrector formado desde el alumno 100 |
| **Fraude de credenciales** | 1.000 credenciales | Alguien presume de un diploma que no es suyo | URL verificable + hash + estado; el papel no se puede falsificar |
| **Impagos B2B** | 5 tenants | Factura a 60 días | Cobro anual por adelantado o trimestral con Stripe |
| **Saturación de convocatoria** | 1.000 alumnos | Todo el mundo entra la misma semana | Cola con prioridad, ventanas de apertura escalonadas |
| **Reclamación por no oficialidad** | 1 alumno enfadado | «Yo pensaba que era el título» | Sello visible + email de bienvenida que lo repite + FAQ |

El último es el importante: **el riesgo no es que la ley te pille, es que un alumno se sienta engañado**. Se
resuelve con claridad, no con letra pequeña.

---

## 14. Puertas de fase (gates)

No se pasa a la fase siguiente por entusiasmo. Se pasa por número.

| Puerta | Métrica | Umbral | Si no se alcanza |
|---|---|---|---|
| **G0 → G1** | Alumnos de pago | **≥ 20** | Revisar mensaje y precio; no construir catálogo |
| | Curso completo | 1 | — |
| | Reclamaciones de rotulación | **0** | Bloqueante absoluto |
| **G1 → G2** | Alumnos acumulados | **≥ 60** | El problema es distribución, no producto |
| | Finalización | **≥ 35%** | Revisar exigencia y acompañamiento |
| | Tiempo de corrección | **≤ 45 min/alumno** | Reescribir rúbricas antes de escalar |
| | NPS | **≥ 40** | No escalar un producto que no gusta |
| **G2 → G3** | Tenants de pago | **≥ 1** | Sin demanda B2B, seguir en D2C |
| | Margen bruto | **≥ 85%** | Revisar corrección e infraestructura |
| | Disponibilidad | **≥ 99,5%** | Cola y límites de PDF |
| **G3 → G4** | Tenants | **≥ 5** | El onboarding no está resuelto |
| | Certificados publicados | **≥ 3** | La fábrica no funciona |
| | Acuerdo con centro inscrito | **1** | Sin puente al título oficial, el techo es bajo |

**Regla:** si una puerta no se abre en 90 días, se **mata la hipótesis**, no se pospone. Es la misma
disciplina que ya aplicas en el portfolio: criterios verificables, sin autoengaño.

---

## 15. Roadmap con criterios de aceptación

| Fase | Alcance | Criterio de aceptación |
|---|---|---|
| **F0** (3 sem) | Landing estática SEO (2 páginas: código viejo y nuevo) + 1 curso (`MF1442_3`) + registro + Stripe + progreso + **diploma verificable** | Un alumno paga, avanza y verifica su diploma por URL pública |
| **F1** (4 sem) | Rúbricas, entregables, evidencias en R2, informe PDF con WeasyPrint | Un tutor corrige con rúbrica versionada y queda en `audit_log` |
| **F2** (4 sem) | Modo academia (tenant) + B2B + actas | Una academia gestiona un grupo de 20 sin ver datos de otra |
| **F3** (3 sem) | Tutor IA + generador de ítems desde el anexo, con revisión humana | **0 ítems** publicados sin aprobación humana (test automatizado) |
| **F4** (6 sem) | 10-15 certificados del sector servicios/administración + itinerarios | Catálogo con páginas estáticas, precios y canónicas |
| **F5** | Dossier PEAC + acuerdo con centro inscrito | 1 centro inscrito como tenant emitiendo títulos oficiales |

**Lo que se descarta explícitamente del roadmap:** app móvil nativa, marketplace con comisión, vídeo propio
en F0-F2, gamificación, foros moderados 24/7, integración con Moodle.

---

## 16. Decisiones abiertas

| # | Decisión | Opciones | Recomendación |
|---|---|---|---|
| **D1** | Marca | Propia / «en colaboración con [centro]» | Propia en F0; colaboración en F3 |
| **D2** | Orden comercial | D2C primero / B2B primero | **D2C**: valida producto; C es el negocio |
| **D3** | Formato | Vídeo / texto + práctica | **Texto + práctica**: 10× más barato y evaluable |
| **D4** | Precio | Suscripción / pago único | **Pago único** con acceso largo + repaso mensual barato |
| **D5** | Nombre | `aulacert` · `rubricafp` · `modulofp` · `acreditapro` · `evidentia` · `cualifica` | **Nada antes de OEPM clase 41.** Nunca «certificado de profesionalidad» en la marca |
| **D6** | Responsable del tratamiento | Tú / el tenant | Definirlo **antes** del primer tenant (DPA del art. 28) |
| **D7** | Nombre del «no oficial» en la UI | Diploma / credencial / constancia | **Credencial** + sello; «certificado» es ambiguo aquí |
| **D8** | Credencial | Open Badges 3.0 / PDF + hash | **PDF + hash + URL** en F0; OB3 si entra un tenant grande |
| **D9** | Tenant | Por escuela / por formador | **Por escuela** (el formador autónomo cabe como escuela de 1) |
| **D10** | Código nuevo | Publicar ya / esperar verificación | **Esperar**: un código mal citado es un pasivo |
| **D11** | Dónde viven las migraciones nuevas | Fork del esqueleto F0 / segunda vertical dentro del repo de Winopo | **Fork**: producto, base y despliegue propios — la misma regla que Winopo aplicó frente a Billka. Se copian `0001`–`0003` y se sigue desde `0004` |

---

## 17. Fuentes y estado de verificación

### Verificado hoy (10-dic-2026)

| Fuente | Qué se tomó |
|---|---|
| kodree.com (home y precios) | Precios, certificado propio, método, «crea un curso en segundos» |
| `winopo/migrations/0001`–`0017` (leídas hoy) | F0 real: `tenant`, `app_user`, `membership`, `sesion`, `audit_log`, `winopo_tenant()`. `0004`–`0017` son números reservados sin DDL |
| `github.com/systemavworks/winopo` (`README`, `ARCHITECTURE.md`, `docs/decisiones.md` D1–D24, `docs/alcance-v0.md`) | Diseño: RLS forzada, tres ámbitos, `token_hash`, cola en Postgres, Stripe dos circuitos, R2, WeasyPrint |
| `SSCE0110/README.md` (local) | 380 h, 6 módulos, RD 1697/2011, RD 625/2013, CEFI Almonte |
| **BOE-A-2022-5139** (LO 3/2022) | Índice; art. 2 literal (formal / no formal); art. 168 sobre oferta |
| **BOE-A-2023-16889** (RD 659/2023) | Índice; art. 4 (grados A-E); anexos XII, XV (especificaciones de acreditaciones), XVIII (modelo de acreditación) |
| **BOE-A-2008-1628** (RD 34/2008) | Nota de derogación (23/07/2023; anexo IV el 04/03/2025) |
| **BOE-A-2025-2575** (RD 86/2025) | Competencias básicas por experiencia laboral y vías no formales |
| SEPE / Fundae | Formación en el trabajo (art. 33 Ley 3/2023); Registro Estatal de Entidades de Formación; Catálogo de Especialidades |

### Pendiente de verificar (bloqueó decisiones)

| Tema | Por qué importa | Cómo resolverlo |
|---|---|---|
| Inscripción de entidades en **Andalucía** | Determina si algún día se ofrece el título en nombre propio | Portal de la Consejería (hoy 404) o llamada al registro |
| **`SSC_C_017_5B` / RD 86/2026** | Nombre y SEO del curso estrella | Confirmar norma en BOE antes de publicar |
| **Régimen sancionador** aplicable a plataformas no inscritas | Condiciona el copy de toda la web | Consulta legal (1 h) |
| **OEPM clase 41** | Nombre de marca | Búsqueda en OEPM/localtrademarks |
| **Precios de competidores directos** | Fijar los 249/390 € | Manual, con navegador; los buscadores estaban bloqueados |
| **Transposición española de la EAA** | Accesibilidad exigible y sus exenciones | BOE |

### Advertencia

Este documento es **investigación y diseño de producto**. No es asesoramiento jurídico ni fiscal. Las
estimaciones económicas son un modelo con supuestos explícitos, no una previsión. Las afirmaciones marcadas
como *pendiente* no deben usarse en material público hasta confirmarse.

---

*Documento vivo. Se actualiza cuando cambia la norma, no cuando cambia la opinión.*
