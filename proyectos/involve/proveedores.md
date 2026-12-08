---
catalogo: proveedores
producto: Involve
version: 3
fecha: 2026-12-08
responsable: Jannette Albino
confirma: Tech Lead de la plataforma (Eliu)
---

# Catálogo de proveedores de Involve

Lista de los servicios de terceros que Involve ya usa. La leen el redactor y el revisor de specs para que **elegir un proveedor no se le pregunte a negocio**.

**No es una lista cerrada.** Aplica a cualquier servicio de terceros que use una spec (correo, pagos, mensajería, infraestructura, IA, analítica, acceso, firma, mapas, video o lo que venga), esté o no en este catálogo. Lo que no está aquí no se le pregunta al PO: es un pendiente técnico, y cuando el área técnica lo confirma se agrega con su `PRV-xx`.

## Para qué sirve

- Elegir proveedor, reutilizar lo que ya opera, sandbox, llaves por ambiente y cuentas son **decisiones técnicas**. No van al PO.
- Negocio sí decide **qué hace el producto** con ese servicio: cuándo se manda un aviso, qué dice, a quién le llega, cuánto se cobra, qué se factura. Eso sigue en la spec y se pregunta al PO.
- Una spec que usa una capacidad del catálogo la cita por ID (`PRV-01`) en «Otros sistemas» del flujo. Con eso basta: no repite proveedor, sandbox ni llaves.

## Catálogo

| ID | Capacidad | Proveedor | Estado | Lo que ya está resuelto (no se pregunta al PO) | Lo que sí decide negocio (va en la spec) |
|---|---|---|---|---|---|
| PRV-01 | Correo transaccional | SendGrid | En operación | Envío, dominio remitente, llaves por ambiente | Qué evento dispara cada correo, a quién, qué dice y si la persona puede dejar de recibirlo |
| PRV-02 | Facturación electrónica (CFDI) | FacturAPI | En operación; llave de prod pendiente de despliegue | Timbrado, cancelación del CFDI, llaves por ambiente | Qué se factura y cuándo, qué datos fiscales se piden y en qué momento, qué pasa con la factura si hay reembolso |
| PRV-03 | Pagos | Stripe | En operación; llave de prod pendiente | Procesador, webhooks, llaves por ambiente | Precio, impuestos, cuándo se cobra, reintentos que ve la persona, reembolsos y cancelaciones |
| PRV-04 | SMS | Twilio | Por confirmar si opera; el paquete 1.3.0 no menciona SMS (QA 7-dic, BLQ-03) | Envío, número remitente, llaves por ambiente | Qué evento dispara el SMS, a quién, qué dice y por qué canal le llega a la persona (SMS, WhatsApp o correo) |
| PRV-05 | WhatsApp | Meta WhatsApp Business (WABA «Involve RH Candidatos») | En operación; un solo WABA para dev, stage y prod | Cuenta, número, envío, alta de plantillas ante Meta | Qué mensajes se mandan, su texto, su disparador, si la persona lo acepta (consentimiento) y si la mensajería entra a la 1.0 o a R2 |
| PRV-06 | Infraestructura, base de datos y archivos | AWS (RDS, S3, Amplify) | En operación; región de la 1.0 por confirmar con Legal (OPS-01) | Servidores, almacenamiento, despliegue, cifrado y respaldos | Cuánto tiempo se guarda cada dato y qué se borra (retención), qué archivos sube la persona y de qué tamaño |
| PRV-07 | Acceso con cuenta de Google | Google (SSO del IAM) | En operación en prod | App OAuth, llaves, configuración del IAM | Qué métodos de acceso ofrece cada pantalla y a qué rol |

Fuente del estado: anexo de QA `../../lineamientos/03-qa-registro-dependencias.md` («Terceros por ambiente», 4-dic) y el reporte de QA «Pendientes de involve 1.3.0» (7-dic, SCRUM-4952). El estado por ambiente lo mantiene QA en ese registro, no en la spec.

## Sin proveedor en el catálogo

Si una spec necesita alguno de estos, es un **pendiente técnico**, no una pregunta al PO:

| Capacidad | Situación | Dónde se sigue |
|---|---|---|
| Modelo de IA (extracción de CV, match, agente) | Sin decidir | Registro QA: BLQ-02 |
| Voz (R2) | Sin proveedor; bajó a R2 en la 1.3.0 | QA 7-dic: BLQ-01 |
| Monitoreo y alertas de prod | Sin herramienta ni umbrales | QA 7-dic: RSG-02 (DP-84) |
| Respaldo si falla el correo | Sin definir | QA 7-dic: DEP-08 (DP-85) |

Ya no aplican con la 1.3.0 (QA 7-dic): antirrobot (BLQ-09 cerrado: el código de 6 dígitos comprueba a la persona) y proveedor de video (DEP-16 cerrado: la entrevista guarda el enlace que pega quien agenda).

## Vistos en la documentación, por confirmar

Aparecen en la fuente de verdad o en el registro de QA, pero nadie del área técnica ha confirmado si operan ni para qué. Mientras tanto, una spec que los use genera un pendiente técnico, no una pregunta al PO.

| Capacidad | Proveedor mencionado | Dónde aparece | Qué falta confirmar |
|---|---|---|---|
| IA (interpretación psicométrica, FullCV) | OpenAI | `00a-ANEXO-PRODUCTO`, KB-221caa11 y KB-640111eb | Si sigue en uso; el registro de QA dice que el proveedor de IA de la 1.0 está sin decidir (BLQ-02) |
| Correo de marketing (y transaccional, según el anexo) | Mailchimp | `00a-ANEXO-PRODUCTO`, KB-221caa11 | Choca con SendGrid (PRV-01) para el transaccional |
| Correo de marketing | Brevo | `00a-ANEXO-PRODUCTO`, línea 4876 | Si opera y para qué |
| Prospección comercial | Apollo | `00a-ANEXO-PRODUCTO`, línea 4876; `00b-ANEXO-NEGOCIO` | Si toca alguna spec de producto o solo a Comercial |
| Analítica web y campañas | Google Analytics / Google Ads, Meta Ads | `00a-ANEXO-PRODUCTO`, KB-221caa11 | Qué eventos de producto se mandan |
| Analítica avanzada y modelos | Dataiku | Registro QA: BLQ-04 (CT-12), BLQ-08 | Conexión, región y dueño (R3) |
| Acceso con LinkedIn y Microsoft | LinkedIn, Microsoft | QA 7-dic: BLQ-05 cerrado (ya están en 6.8 de la 1.3.0) | En prod LinkedIn está apagado y Microsoft no tiene adaptador: es trabajo técnico, no pregunta al PO |

## Lo que no cambia con este catálogo

- **Legal** sigue decidiendo qué datos personales salen a cada tercero, el aviso de privacidad y los contratos de encargado. Si una spec manda datos nuevos a un proveedor, eso sí es pregunta, dirigida a Legal por medio del PO.
- **QA** sigue revisando que cada tercero tenga sandbox y llave por ambiente. Lo revisa en su registro, no en la spec.

## Por confirmar con el área técnica

- **Choca con el paquete 1.3.0.** El paquete deja la elección de proveedores como decisiones de Dirección General «con Doble Cinco y TAMA Ops»: DP-85 (correo, pagos y facturación) y DP-43 (WhatsApp). Es BLQ-01 del reporte de QA del 7-dic; antes era CERT-DIR-09. Este catálogo propone separarlas:
  - **Técnico:** qué proveedor, si se reutiliza la cuenta que ya opera, sandbox y llaves (la parte de proveedor de BLQ-01 y BLQ-03, y FUE-04 completo).
  - **Negocio (PO):** si la mensajería entra a la 1.0 o a R2 (6.8 y 2.2 se contradicen) y por qué canal le llega el código a la persona (SMS o WhatsApp).
  Mientras Dirección no lo acepte, el revisor marca la parte de proveedor como pendiente técnico, no como pregunta al PO.
- La 1.3.0 deja la plataforma 0.1 «solo como referencia» (6.17:35). Este catálogo habla de cuentas y servicios de terceros, no de reutilizar código de la 0.1.
- El anexo de producto dice que Twilio también manda WhatsApp (`../../fuente-de-verdad/involve/00a-ANEXO-PRODUCTO-INVOLVE.md`, línea 4619). El registro de QA dice que WhatsApp va por el WABA de Meta. Falta confirmar cuál opera.

## Cómo se cambia

Agregar, quitar o cambiar un proveedor lo hace el área técnica con una ADR. Se sube `version` y se anota abajo. Una spec firmada con una versión anterior no pierde la firma por esto, a menos que el cambio toque un flujo de esa spec.

| Versión | Fecha | Cambio | Quién |
|---|---|---|---|
| 1 | 2026-12-08 | Alta con los cinco proveedores en operación | Jannette Albino |
| 2 | 2026-12-08 | Se aclara que no es lista cerrada; se suman AWS y Google (PRV-06, PRV-07) y los proveedores vistos en la documentación, por confirmar | Jannette Albino |
| 3 | 2026-12-08 | Se alinea con el reporte de QA del 7-dic (1.3.0): DP-85 y DP-43 en lugar de CERT-DIR-09; salen antirrobot y video; se separa proveedor (técnico) de canal y alcance (PO) | Jannette Albino |
