# Blog de insurancesoldelcaribe.com

Los artículos de `blog/articulos/` se publican solos: el workflow **Publicar blog y sitio** los suma al sitio
(repo privado `soldc-website`) y despliega en Netlify. Dos artículos al día: uno en la mañana y otro con
`hora: tarde` (aparece desde las 3 pm de Miami).

## Formato de un artículo

Archivo: `blog/articulos/AAAA-MM-DD-slug-en-minusculas-sin-acentos.md` (el slug lleva la palabra clave, 3 a 6 palabras).

```
---
titulo: ¿Cuánto cuesta Obamacare en Florida en 2027?
fecha: 2026-12-08
hora: tarde
categoria: salud
palabra_clave: cuánto cuesta obamacare en florida
descripcion: Una o dos frases, máximo 155 caracteres, con la palabra clave y la respuesta corta.
fuentes: HealthCare.gov: Nombre de la página | https://www.cuidadodesalud.gov/es/... ; KFF | https://www.kff.org/...
faq: ¿Pregunta que la gente busca? | Respuesta completa en 1-3 frases.
faq: ¿Otra pregunta? | Otra respuesta.
---
Primer párrafo: la respuesta directa a la pregunta, en 40-60 palabras.

## Subtítulo en forma de pregunta

Texto. Listas con "- " o numeradas con "1. ". **Negrita** con dos asteriscos. Enlace interno: [fechas de inscripción](/blog/fecha-limite-obamacare-2027/).
Enlace al formulario: [cotiza gratis](/#cotizacion). Enlace externo: [HealthCare.gov](https://www.cuidadodesalud.gov/es/).
```

Solo se permite ese formato (nada de HTML, tablas ni imágenes). `hora` se omite en el artículo de la mañana.
Categorías: `salud`, `vida`, `casa`, `auto`, `inundaciones`.

## Reglas de contenido (SEO y verdad)

1. **Una pregunta real por artículo.** La palabra clave va en el título (máximo 60 caracteres), en el nombre del
   archivo, en la descripción y en el primer párrafo, escrita de forma natural.
2. **Responder primero.** El primer párrafo contesta la pregunta sin rodeos (así Google lo muestra arriba).
3. **Subtítulos como preguntas** que la gente escribe en Google. 600 a 900 palabras. Frases cortas, español
   sencillo de Miami (tú), sin jerga; si se usa un término en inglés (deductible, copay) se explica.
4. **Ángulo local:** Florida y Miami siempre que aplique (Florida usa HealthCare.gov; no expandió Medicaid;
   reglas de PIP; deducible de huracán, etc.).
5. **3 a 5 preguntas frecuentes** en `faq:`, distintas de los subtítulos, con respuestas completas.
6. **2 enlaces internos** a otros artículos ya publicados (ver `hechos.yaml`) y uno a `/#cotizacion` dentro del texto.
7. **Solo datos verificados en fuentes oficiales o de referencia** y citadas en `fuentes` (2 a 4):
   cuidadodesalud.gov / healthcare.gov, cms.gov, medicare.gov, irs.gov, ssa.gov, uscis.gov, kff.org,
   floir.com, flhsmv.gov, myfloridacfo.com, citizensfla.com, floodsmart.gov, fema.gov, iii.org, naic.org.
   Si un dato no se puede comprobar, no va. Si el tema entero no se puede comprobar, se cambia de tema.
8. **Sin precios inventados.** Cifras solo si vienen de la fuente y con el año. Nada de "desde $0" ni promesas
   ("te aprobamos", "el más barato"). No dar consejo médico, legal ni de impuestos: explicar y remitir.
9. **Fechas con cuidado.** Inscripción abierta 2027: 1 nov 2026 – 15 ene 2027; hasta el 15 dic para empezar
   el 1 ene; del 16 dic al 15 ene empieza el 1 feb. No hablar de la fecha límite del 15 dic después de ese día.
10. **No nombrar ni comparar aseguradoras** por nombre, ni hablar mal de ninguna. Sin datos de clientes.
11. El botón de cotizar, el WhatsApp, las fuentes y el aviso legal los pone el generador: no repetirlos al final.
