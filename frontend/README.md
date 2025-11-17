# JaoSoft Frontend (Vue 3 + Vite)

## Scripts locales

- `npm install`: instala dependencias del frontend.
- `npm run dev`: arranca el entorno de desarrollo en `http://localhost:5173`.
- `npm run build`: genera la salida optimizada en `dist/`.
- `npm run preview`: sirve la build previa para pruebas finales.

## Variables de entorno

El servicio API ahora toma la URL base desde `VITE_API_BASE_URL`.

```bash
# .env
VITE_API_BASE_URL=http://localhost:8000
```

En producción (Vercel) se define la misma clave en la pestaña **Environment Variables**.

## Despliegue en Vercel

1. Asegúrate de haber hecho push del repositorio.
2. En el dashboard de Vercel, crea un nuevo proyecto y selecciona este repo.
3. Vercel detectará el `vercel.json` en la raíz y ejecutará automáticamente:
   - `cd frontend && npm install`
   - `cd frontend && npm run build`
   - servirá `frontend/dist` como salida estática.
4. Configura la variable `VITE_API_BASE_URL` en Vercel apuntando al backend que quieras usar (no puede ser `localhost` si el frontend está en producción).

La regla de rewrites incluida en `vercel.json` asegura que todas las rutas del router de Vue redirijan a `index.html`, evitando errores 404 al refrescar.
