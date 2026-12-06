[![HACS Default](https://img.shields.io/badge/HACS-Default-orange.svg)](https://github.com/hacs/integration)
![Installation Count](https://img.shields.io/badge/dynamic/json?color=41BDF5&logo=home-assistant&label=integration%20usage&suffix=%20installs&cacheSeconds=15600&url=https://analytics.home-assistant.io/custom_integrations.json&query=$.zte_ng_router.total)

[English](README.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Español**

# ZTE NG Router – Integración personalizada para Home Assistant

[![Sponsor en GitHub](https://img.shields.io/badge/%E2%9D%A4%20Sponsor%20en%20GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Ebenhoeh80)
[![Donar con PayPal](https://img.shields.io/badge/%E2%9D%A4%20Donar-PayPal-00457C.svg?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/pool/9p84qTHCFr?sr=wccr)
[![Invítame a un café](https://img.shields.io/badge/%E2%98%95%20Inv%C3%ADtame%20a%20un%20caf%C3%A9-FFDD00.svg?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/daneben)

Esta integración está pensada para **las plataformas de routers ZTE NG recientes** que comparten una estructura común de firmware y de API.


### Modelos compatibles
- **ZTE G5TC** – 5G FWA / CPE de interior  
- **ZTE G5TS** – 5G CPE de interior (Wi-Fi 6)  
- **ZTE G5C**  
- **ZTE G5 Max**  
- **ZTE G5 Ultra**

<img width="241" height="340" alt="image" src="https://github.com/user-attachments/assets/5c20d64b-420c-4eb6-9755-0bcd7ee9628e" />
<img width="232" height="317" alt="image" src="https://github.com/user-attachments/assets/f106729c-4dea-4360-8d36-cc292df123d0" />

> ⚠️ El soporte depende de la **versión del firmware y de las personalizaciones del operador**. Tenga en cuenta que, mientras la integración está en funcionamiento, se cerrará la sesión de la WebUI en cada sondeo, ya que estos dispositivos solo permiten un inicio de sesión a la vez.

Si tiene algún problema con esta integración, considere informarlo mediante un issue.

## Instalación

Haga clic aquí para abrir HACS directamente en Home Assistant e instalar esta integración personalizada.

[![HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Ebenhoeh80&repository=ha-zte-ng-router&category=integration)

## Funciones

La disponibilidad de las funciones depende del modelo de router y del firmware.

- Estado de la conexión y tiempo de actividad  
- Tecnología de acceso (4G / 5G / NR)  
- Mediciones de señal de radio (RSRP, RSRQ, SINR, PCI, bandas)  
- Información de WAN / IP externa  
- Contadores de tráfico y velocidad actual  
- Descarga y subida diarias, y contadores acumulados de errores y pérdidas de paquetes
- Ajustes de límite mensual de solo lectura, umbral de aviso, estado de superación y programa de reinicio del tráfico
- Uso de RAM que coincide con el porcentaje de la WebUI del router (memoria disponible, redondeada al entero)
- Estado de actualización del firmware, versión anunciada y progreso de la descarga
- Comprobación manual del firmware y un botón independiente para iniciar la actualización
- Latitud y longitud GNSS con estado de fijación, origen y hora de fijación original del router
- Rastreadores opcionales de clientes WLAN/LAN con MAC/IP/nombre de host e historial de presencia
- Lectura de la bandeja de entrada de SMS (número, no leídos, capacidad de almacenamiento y marca de tiempo del último mensaje)
- Evento `zte_ng_router_sms_received` para los SMS entrantes (véase [SMS recibidos](#sms-recibidos))
- Redacción y envío de SMS (mediante un campo de texto y un botón de Home Assistant)  
- Información del dispositivo (modelo, firmware, IMEI/ICCID cuando esté disponible)  
- Diagnósticos descargables con los ajustes seleccionados, el método de inicio de sesión, el estado del sondeo y la identidad del firmware; sin URL del router ni datos sin procesar
- Controles opcionales (por ejemplo, reinicio, datos móviles activados/desactivados)

Si falta una función, abra un issue para informarlo.

### Nombres de entidades

Los nombres de las entidades usan el sistema de traducción estándar de Home Assistant, con traducciones al inglés y al alemán. Home Assistant añade automáticamente el nombre del dispositivo. Se conservan los ID de entidad existentes, los unique ID, los nombres personalizados y las opciones de activación o desactivación. Los nombres de host de los clientes de red no se traducen.

### Grupos de sondeo

- **Rápido** (5 segundos por defecto): velocidades de descarga y subida, marca de tiempo de conexión, uso de CPU/RAM, descarga y subida diarias, errores y pérdidas de paquetes.
- **Lento/completo** (60 segundos por defecto): otros sensores, incluido el tráfico mensual, los ajustes y el estado de los límites de datos, el programa de reinicio, el estado y el progreso del firmware, y el GNSS.

Ambos intervalos son configurables. El tráfico diario y los contadores de paquetes ya llegan en la solicitud de tráfico rápida; RAM añade `meminfo` a la solicitud de CPU existente. Por eso, estos sensores no añaden solicitudes HTTP al ciclo de sondeo rápido. Las acciones manuales sobre el firmware solicitan una actualización completa sin incorporar de forma permanente los metadatos del firmware al sondeo rápido.

### Seguimiento de clientes de red

1. En el diálogo **Configurar** de la integración, active **Track network clients (Wi-Fi and LAN)**.
2. Tras el descubrimiento, abra **Ajustes > Dispositivos y servicios > Entidades**, filtre por esta integración e incluya las entidades desactivadas. Active los rastreadores que quiera.
3. Añada esas entidades `device_tracker` a un panel, a una automatización o a una persona en **Ajustes > Personas**. Los rastreadores nuevos están desactivados por defecto; sus elecciones posteriores de activación o desactivación se conservan.

El seguimiento está desactivado por defecto y no añade solicitudes mientras lo esté. Cuando está activado, las listas de clientes se leen durante el sondeo lento/completo, no durante el rápido. Se admiten routers UBUS que exponen `router_wireless_access_list` y `router_lan_access_list`; no se supone ninguna API de clientes GoForm. Se siguen los clientes WLAN activos y los clientes LAN cableados, no las listas sin conexión ni las concesiones DHCP. La cobertura de redes de invitados, mesh y switches depende de lo que informe el router. La llamada LAN comparte el lote de clientes con las páginas WLAN y con la comprobación final de recuentos, por lo que no añade otra solicitud HTTP a ese ciclo de sondeo lento.

Cada rastreador se identifica por la entrada del router y la MAC normalizada, así que los cambios de IP o de nombre de host no crean entidades duplicadas. Expone nombre de host, IPv4, IPv6 (si se proporciona), `interface_type` sin procesar y `last_seen` en UTC. No se inventa ninguna asignación de banda o SSID. `connection_type` es `wifi`, `lan` o `wifi+lan` si una MAC aparece en ambas listas; `connection_types` muestra estos valores también como lista. La misma MAC conserva un único rastreador al cambiar de tipo de conexión. Las MAC cableadas e inalámbricas por separado siguen siendo rastreadores distintos, porque no se puede inferir su identidad física. Las IP de los rastreadores desconectados son los últimos valores conocidos. Las MAC, IP y nombres de host de la lista de clientes no se vuelcan en los registros de sondeo sin procesar.

`home` significa «visto en la WLAN o la LAN de este router», no una prueba de que una persona esté físicamente en casa. Un regreso se informa en el siguiente sondeo correcto. La ausencia solo se informa tras el **Client absence grace period** (180 segundos por defecto, configurable entre 0 y 3600), empezando por la primera instantánea completa en la que falta ese cliente. Con el intervalo lento por defecto, la detección de una salida tarda, por tanto, unos 3–4 minutos. Todas las páginas y los recuentos finales de dispositivos deben coincidir antes de confirmar una ausencia. Si falla una lista de clientes, las detecciones de la otra siguen siendo utilizables, pero los clientes que faltan pasan a no disponibles en lugar de informarse como ausentes. Si cambian los recuentos o falla la lectura de ambas listas, todos los rastreadores pasan a no disponibles; los demás sensores siguen funcionando. Las pausas del sondeo congelan el último estado y reinician el periodo de gracia de ausencia. Los reinicios restauran las identidades de los rastreadores existentes y los metadatos `last_seen` de los rastreadores activados, pero no restauran un estado de presencia supuesto. Los clientes sin conexión pueden seguir como desconocidos tras un reinicio hasta que se confirme el periodo de gracia.

Los teléfonos que usan direcciones MAC privadas rotativas pueden aparecer como clientes nuevos. Se trata de un seguimiento de solo lectura: nunca bloquea, desconecta ni modifica ningún cliente ni router.

### Firmware y GNSS

Los metadatos del firmware y el GNSS se leen durante el sondeo completo normal, no durante el rápido. Leer el estado del firmware no busca actualizaciones ni inicia descargas. Use **Check Firmware Update** para pedir al router que busque; los sondeos posteriores muestran el resultado. **Start Firmware Update** solo está disponible cuando el estado informado ofrece una actualización o hay un paquete descargado listo. Antes de aprobar la descarga o iniciar la instalación, se vuelve a comprobar ese estado. Según el firmware, aprobar una descarga también puede iniciar la instalación y reiniciar el router, interrumpiendo el acceso a Internet. Esta integración no inicia ninguna actualización del firmware de forma automática. Estos controles usan los métodos UBUS definidos por la WebUI del router; no se suponen API no compatibles. La instalación no se ha probado en vivo para no interrumpir la conexión.

Las coordenadas GNSS pueden ser una posición guardada en lugar de una fijación actual. Compruebe **GNSS Fix** y el atributo `fix_time` antes de considerarlas actuales. Las coordenadas no se incluyen en los registros de depuración sin procesar del sondeo. El tráfico diario usa el límite de día del router, no un reinicio a medianoche calculado por Home Assistant. Los fallos opcionales al leer el firmware o el GNSS no impiden que se actualicen los demás sensores.

### Límites de datos

El sondeo completo normal también lee `get_wwandst_monthlimit` y `get_wwandst_clearday` dentro del lote mensual existente. Los sensores muestran si el límite está activado, su tipo y su valor configurado, el porcentaje de aviso, el estado de superación, el reinicio automático del contador y el día de reinicio mensual (1–31). Los límites desactivados conservan sus valores configurados. Los campos que faltan o no son compatibles aparecen como desconocidos, no se suponen en cero ni desactivados. Estos sensores nunca cambian ningún ajuste.

**Data Limit Value** conserva el valor entero del router sin estadísticas ni conversión supuesta a bytes o GB. Su atributo `value_unit` es `s` para un límite de tiempo de conexión (tal como lo define el servicio de la WebUI) y `router_native` para un límite de volumen; la unidad del volumen no está verificada. El día de reinicio es un número de día del mes, no una marca de tiempo.

## Autenticación

La integración verifica el inicio de sesión en el router durante la configuración. Cuando el router confirma que ha rechazado la contraseña guardada, Home Assistant le pide la nueva contraseña y el sondeo se pausa. Los errores de conexión o las respuestas de inicio de sesión ambiguas no activan una reautenticación.

## Requisitos

- Conectividad de red local entre Home Assistant y la IP del router

## HTTP y HTTPS

Use la URL del router con el protocolo que admita su firmware. HTTP sigue funcionando sin un interruptor de consentimiento adicional. HTTPS ya está soportado, y **Verify TLS certificate** conserva su comportamiento anterior.

Para un certificado HTTPS autofirmado, puede introducir de forma opcional su **huella SHA-256** en la configuración o en las opciones de la integración. Verifique esa huella mediante una fuente de confianza e independiente antes de introducirla. El campo acepta 64 caracteres hexadecimales, con dos puntos opcionales y sin distinguir mayúsculas de minúsculas.

Una huella tiene prioridad sobre **Verify TLS certificate** y comprueba el certificado exacto del servidor en lugar de su cadena de CA. Se aplica al control de inicio de sesión, a la reautenticación, a UBUS y a GoForm. Las conexiones fijadas no siguen redirecciones; use la URL HTTPS directa del router. Un cambio de certificado se rechaza hasta que verifique y actualice la huella. No se realiza ningún reintento inseguro ni se degrada a HTTP.

Deje la huella vacía para usar el ajuste de verificación existente; al vaciarla se restablece ese ajuste. HTTP no tiene certificado, así que elimine cualquier huella al cambiar a HTTP. Las entradas existentes no necesitan migración ni cambios.

## SMS recibidos

Por defecto, el sensor `Latest SMS` muestra la marca de tiempo del mensaje más reciente y los metadatos de la bandeja de entrada, sin números de remitente ni texto del mensaje. Las automatizaciones existentes que usan `latest_number`, `latest_text`, `recent_messages` o el estado anterior del sensor pueden seguir funcionando: active **Restore the SMS preview in the Latest SMS sensor** en las opciones de la integración para recuperar el comportamiento anterior.

Los mensajes entrantes nuevos activan `zte_ng_router_sms_received`. El evento contiene `entry_id`, `name`, `id` y `date`. La primera lectura correcta de la bandeja tras el inicio o la recarga establece la base sin disparar eventos. Para incluir `number` y `text`, active **Include sender and text in received SMS events**. Esta opción es independiente de la vista previa del sensor:

```yaml
triggers:
  - trigger: event
    event_type: zte_ng_router_sms_received
actions:
  - action: notify.notify
    data:
      message: "SMS from {{ trigger.event.data.number }}: {{ trigger.event.data.text }}"
```

El contenido que haya decidido exponer puede ser visible para otros usuarios de Home Assistant y guardarse en el recorder. Para excluir de la base de datos los contenidos de eventos futuros, añada `zte_ng_router_sms_received` a [los tipos de evento excluidos del recorder](https://www.home-assistant.io/integrations/recorder/#event_types). Desactivar cualquiera de las dos opciones no borra los datos ya registrados.

## Cifrado de SMS

Algunos firmwares, entre ellos el G51F / MC7510 indicado en [el issue #8](https://github.com/rosenrot00/ha-zte-ng-router/issues/8), requieren cifrado AES-GCM para los destinatarios y el cuerpo de los SMS. La integración usa automáticamente los identificadores de firmware y de modelo del sondeo normal y el formato de SMS que devuelve realmente el router. Los campos AES-GCM solo se reconocen tras un descifrado autenticado correcto; los routers existentes con campos en texto plano, como el G5TC, mantienen su tratamiento. La pista de modelo G51F / MC7510 se basa en el informe del issue y no se ha probado en vivo en un G51F.

No hace falta seleccionar manualmente el modelo del router ni el cifrado. Las instalaciones existentes siguen funcionando sin reconfigurar; las selecciones de modelo guardadas previamente se ignoran. Si ni los metadatos ni los mensajes de la bandeja permiten identificar el formato de SMS (por ejemplo, un modelo desconocido con la bandeja vacía), el envío se bloquea con un mensaje de error explicativo en lugar de adivinar o enviar un SMS de prueba. Las lecturas de SMS siguen agrupadas. Los envíos fallidos no se reintentan con otro modo de cifrado.

---

## ❤️ Apoya este proyecto

<div align="center">

**Este fork se mantiene en mi tiempo libre; la integración original es de [rosenrot00](https://github.com/rosenrot00/ha-zte-ng-router). Cualquier aportación voluntaria cubre el tiempo y el hardware de pruebas.**

El patrocinio es voluntario y no compra soporte, funciones ni tiempos de respuesta. Cada aportación, por pequeña que sea, ayuda. ¡Gracias! 🙏

</div>

[![Sponsor en GitHub](https://img.shields.io/badge/%E2%9D%A4%20Sponsor%20en%20GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Ebenhoeh80)
[![Donar con PayPal](https://img.shields.io/badge/%E2%9D%A4%20Donar-PayPal-00457C.svg?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/pool/9p84qTHCFr?sr=wccr)
[![Invítame a un café](https://img.shields.io/badge/%E2%98%95%20Inv%C3%ADtame%20a%20un%20caf%C3%A9-FFDD00.svg?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/daneben)
