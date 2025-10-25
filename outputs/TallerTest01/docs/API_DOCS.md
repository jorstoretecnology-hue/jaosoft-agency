# API Documentation: TallerTest01

## 🌐 Base URL
```
https://your-project.supabase.co
```

## 🔑 Autenticación
Todos los endpoints requieren autenticación JWT en el header:
```
Authorization: Bearer <jwt_token>
```

## 📊 Endpoints Principales

### 👤 Usuarios
#### GET /users
Obtiene lista de usuarios
```json
{
  "users": [
    {
      "id": "uuid",
      "email": "user@example.com",
      "name": "Usuario",
      "role": "admin",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### POST /users
Crea un nuevo usuario
```json
{
  "email": "user@example.com",
  "password": "secure_password",
  "name": "Usuario",
  "role": "user"
}
```

### 📝 Datos Principales
#### GET /tallertest01
Obtiene los datos principales del sistema
```json
{
  "data": [
    {
      "id": "uuid",
      "title": "Título",
      "description": "Descripción",
      "status": "active",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ],
  "total": 100,
  "page": 1,
  "limit": 20
}
```

#### POST /tallertest01
Crea un nuevo registro
```json
{
  "title": "Nuevo título",
  "description": "Nueva descripción",
  "status": "active"
}
```

#### PUT /tallertest01/:id
Actualiza un registro existente
```json
{
  "title": "Título actualizado",
  "description": "Descripción actualizada"
}
```

#### DELETE /tallertest01/:id
Elimina un registro

### 📊 Reportes
#### GET /reports/summary
Obtiene resumen general
```json
{
  "total_users": 150,
  "active_sessions": 25,
  "total_data": 1000,
  "growth_rate": 15.5
}
```

#### GET /reports/export
Exporta datos en formato CSV
```
Content-Type: text/csv
Content-Disposition: attachment; filename="report.csv"
```

## 🚨 Códigos de Error
- `400` - Bad Request: Datos inválidos
- `401` - Unauthorized: Token inválido o expirado
- `403` - Forbidden: Sin permisos para la acción
- `404` - Not Found: Recurso no encontrado
- `500` - Internal Server Error: Error del servidor

## 📝 Rate Limiting
- 100 requests por minuto por IP
- 1000 requests por hora por usuario autenticado
