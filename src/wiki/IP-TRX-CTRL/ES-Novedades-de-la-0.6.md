# Novedades de la 0.6 (0.6.0 – 0.6.5)

Las 0.6.x son **pre-releases**: se descargan de la [página de versiones](https://github.com/ic8tem/IP-TRX-CTRL/releases), pero la actualización automática no las instala hasta que pasan a versión normal. El protocolo sigue siendo el 3: funcionan con las 0.3.x, 0.4.x y 0.5.x.

## Idiomas (0.6.0, 0.6.1)

La interfaz está en **38 idiomas**, esloveno incluido; se elige en Ajustes. Gracias a KR4RLU Robert por la revisión del inglés.

## Concursos desde el cliente con N1MM+ (0.6.0)

- **CAT Kenwood para los programas de log.** El cliente muestra una radio Kenwood (TS-2000, TS-480 o TS-590SG) en un puerto virtual (com0com en Windows, «virtual» en Linux y Mac).
  - Frecuencia, modo, split, PTT y CW van a la radio remota.
  - El cambio de VFO se rechaza mientras se transmite.
- **WinKeyer emulado.** El CW de N1MM+, DXLog o Win-Test sale de la radio remota.
- S55OO Goran lo ha probado: funciona.

## Banda ancha opcional, QSO en QLog (0.6.0)

- Con un enlace estable llega también el panadapter; con una línea inestable solo quedan los comandos y el audio en los auriculares.
- Cada QSO puede ir directamente a `qlog.db`.

## Acoplador de antena y filtro (0.6.3, 0.6.4)

- **ATU**, **TUNE** (con las mismas reglas que el PTT) y **FIL** (filtro de 50 Hz a 9 kHz).
- Desde la 0.6.4 la sintonía no bloquea la transmisión remota ni dispara la protección de ROE.
- Probado con un IC-7600.

## Rotores de antena de la estación remota (0.6.5)

IP-TRX-CTRL habla con el programa del rotor en el PC de la radio (**YA-ROT**, PstRotator, Node-RED…), que conserva los sectores prohibidos y la parada de seguridad.

**En el servidor**, hasta 4 rotores, uno por línea, con el formato `nombre; tipo; host:puerto; desplazamiento; color`:
- `rotctld`: YA-ROT servidor (4533, 4534, 4535, 4536) o rotctld de Hamlib;
- `pst`: UDP compatible con PstRotator.

**En el cliente:**
- **Pestaña «Rotores»**, con «Girar» y «STOP» para cada rotor y «Girar todos».
- **Emulación PstRotator** (UDP 12000/12001) y **N1MM** (UDP 12040), para que N1MM+, YA-CONTEST o Win-Test giren la antena remota.

Agradecimientos: IV3FSG Elvira, KR4RLU Robert, S55OO Goran.
