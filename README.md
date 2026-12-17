\# LAMZU Battery Tray (Windows)



Utilidad ligera para la bandeja del sistema de Windows que muestra en tiempo real el nivel de batería y estado de carga del receptor inalámbrico \*\*LAMZU Pro 1K Receiver\*\* (`0x3554:0xF50D`).



> Inspirado en el plugin de comunidad \[lamzu-mouse-battery](https://noctalia.dev/plugins/community/lamzu-mouse-battery) para Noctalia (Linux).



\## Características

\- Indicador numérico dinámico en la bandeja del sistema:

&#x20; - \*\*Verde:\*\* 21% – 100%

&#x20; - \*\*Amarillo:\*\* 11% – 20%

&#x20; - \*\*Rojo:\*\* 0% – 10%

&#x20; - \*\*Gris (`?`):\*\* Mouse suspendido o desconectado

\- Actualización automática cada 60 segundos o manual desde el menú contextual (\*Actualizar ahora\*).

\- Sin necesidad de tener instalado el software oficial del mouse.



\## Compatibilidad probada

\- \*\*LAMZU Pro 1K Receiver\*\* (`VID: 0x3554`, `PID: 0xF50D`, interfaz `usage\_page=0xFF02`, `usage=0x02`).

\- Windows 10 / 11.



\## Uso rápido (Ejecutable)

1\. Descarga `LamzuBattery.exe` desde la sección \[Releases](../../releases).

2\. Ejecútalo (el ícono aparecerá junto al reloj).

3\. \*(Opcional)\* Para que inicie con Windows, presiona `Win + R`, escribe `shell:startup` y coloca ahí un acceso directo al `.exe`.



\## Ejecutar desde el código fuente

\- Clona el repositorio: `git clone \[https://github.com/TU\_USUARIO/lamzu-battery-windows.git](https://github.com/TU\_USUARIO/lamzu-battery-windows.git)`

\- Entra a la carpeta: `cd lamzu-battery-windows`

\- Instala dependencias: `pip install -r requirements.txt`

\- Ejecuta el script: `python lamzu\_tray.py` (o `pythonw lamzu\_tray.py` para ocultarlo sin consola).



\## Compilar el `.exe`

`pyinstaller --onefile --noconsole --name LamzuBattery --hidden-import=pystray.\_win32 lamzu\_tray.py`



\## Licencia

MIT License

