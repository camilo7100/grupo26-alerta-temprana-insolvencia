# Cómo trabajar con el repositorio

## Una sola vez
1. Aceptar la invitación de GitHub (llega al correo o aparece en https://github.com/notifications).
2. Instalar Git (https://git-scm.com) o GitHub Desktop (https://desktop.github.com), que no requiere comandos.
3. Clonar el repositorio en la carpeta del curso:
   ```bash
   git clone https://github.com/camilo7100/grupo26-alerta-temprana-insolvencia.git "Proyecto Grupo 26"
   ```
   En GitHub Desktop: *File → Clone repository* y elegir `grupo26-alerta-temprana-insolvencia`.
4. Para que los avisos lleguen, dejar el repositorio en **Watch → All Activity** (botón arriba a la derecha en GitHub) y
   revisar que las notificaciones por correo estén activas (*Settings → Notifications*).

## Cada vez que se trabaja
```bash
git pull
```
Hacer los cambios. Agregar una entrada arriba en `CAMBIOS.md` y, si cambió el estado, corregir `README.md` o
`docs/proyecto.md`. Después:
```bash
git add -A
git commit -m "Agrega la AMEF de la Guía 3" -m "Por qué: ... Qué contiene: ..."
git push
```
- **Si `git push` falla porque alguien subió antes:** correr `git pull` y luego `git push` otra vez.
- **Si hay conflicto:** Git marca el archivo; se elige qué texto queda, se guarda y se hace `git add` y `git commit`.

## Qué se sube y qué no
- **Sí:** contexto, decisiones, código, instructivos y entregas finales en PDF.
- **No:** archivos de datos (se bajan con `datos/LEEME_DATOS.md`), Word o Excel editables (van en Drive), archivos
  temporales, datos personales, contraseñas o claves. El `.gitignore` ya los excluye.
