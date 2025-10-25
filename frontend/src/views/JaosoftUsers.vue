<template>
  <div class="jaosoft-users">
    <div class="users-header">
      <h1>👥 Gestión de Usuarios - JaoSoft Agency v3.0</h1>
      <p class="subtitle">Sistema profesional de administración de usuarios</p>
      <div class="header-actions">
        <button @click="showCreateUserModal = true" class="create-user-btn">
          ➕ Crear Usuario
        </button>
        <button @click="loadUsers" class="refresh-btn">🔄 Actualizar</button>
      </div>
    </div>

    <div class="users-stats">
      <div class="stat-card">
        <div class="stat-icon">👥</div>
        <div class="stat-info">
          <h3>{{ users.length }}</h3>
          <p>Total de Usuarios</p>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <h3>{{ activeUsersCount }}</h3>
          <p>Usuarios Activos</p>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon">🛡️</div>
        <div class="stat-info">
          <h3>{{ adminUsersCount }}</h3>
          <p>Administradores</p>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon">👨‍💻</div>
        <div class="stat-info">
          <h3>{{ developerUsersCount }}</h3>
          <p>Desarrolladores</p>
        </div>
      </div>
    </div>

    <div class="users-content">
      <!-- Filtros y Búsqueda -->
      <div class="users-filters">
        <div class="search-box">
          <input
            v-model="searchQuery"
            placeholder="Buscar usuarios por nombre o email..."
            class="search-input"
          />
          <button class="search-btn">🔍</button>
        </div>

        <div class="filter-controls">
          <select v-model="roleFilter" class="filter-select">
            <option value="">Todos los roles</option>
            <option value="admin">Administrador</option>
            <option value="developer">Desarrollador</option>
            <option value="user">Usuario</option>
          </select>

          <select v-model="statusFilter" class="filter-select">
            <option value="">Todos los estados</option>
            <option value="active">Activo</option>
            <option value="inactive">Inactivo</option>
          </select>

          <button @click="clearFilters" class="clear-filters-btn">
            🗑️ Limpiar Filtros
          </button>
        </div>
      </div>

      <!-- Tabla de Usuarios -->
      <div class="users-table-container">
        <table class="users-table">
          <thead>
            <tr>
              <th>Usuario</th>
              <th>Email</th>
              <th>Rol</th>
              <th>Estado</th>
              <th>Último Acceso</th>
              <th>Creado</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="user in filteredUsers" :key="user.id" class="user-row">
              <td class="user-cell">
                <div class="user-info-cell">
                  <div class="user-avatar-small">
                    {{ user.username.charAt(0).toUpperCase() }}
                  </div>
                  <div class="user-details">
                    <strong>{{ user.username }}</strong>
                    <small>ID: {{ user.id.substring(0, 8) }}...</small>
                  </div>
                </div>
              </td>
              <td>{{ user.email }}</td>
              <td>
                <span :class="['role-badge', user.role]">
                  {{ getRoleName(user.role) }}
                </span>
              </td>
              <td>
                <span
                  :class="[
                    'status-badge',
                    user.is_active ? 'active' : 'inactive',
                  ]"
                >
                  {{ user.is_active ? "Activo" : "Inactivo" }}
                </span>
              </td>
              <td>
                <span v-if="user.last_login" class="last-login">
                  {{ formatDate(user.last_login) }}
                </span>
                <span v-else class="no-login">Nunca</span>
              </td>
              <td>{{ formatDate(user.created_at) }}</td>
              <td class="actions-cell">
                <div class="action-buttons">
                  <button @click="editUser(user)" class="btn btn-edit">
                    ✏️ Editar
                  </button>
                  <button
                    @click="toggleUserStatus(user)"
                    class="btn"
                    :class="user.is_active ? 'btn-deactivate' : 'btn-activate'"
                  >
                    {{ user.is_active ? "❌ Desactivar" : "✅ Activar" }}
                  </button>
                  <button
                    @click="resetUserPassword(user)"
                    class="btn btn-reset"
                  >
                    🔑 Reset Password
                  </button>
                  <button @click="deleteUser(user)" class="btn btn-delete">
                    🗑️ Eliminar
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>

        <div v-if="filteredUsers.length === 0" class="no-users-found">
          <div class="no-data-icon">👤</div>
          <h3>No se encontraron usuarios</h3>
          <p>{{ getNoDataMessage() }}</p>
          <button @click="showCreateUserModal = true" class="create-first-btn">
            ➕ Crear Primer Usuario
          </button>
        </div>
      </div>
    </div>

    <!-- Modal de Crear Usuario -->
    <div
      v-if="showCreateUserModal"
      class="modal-overlay"
      @click="closeCreateUserModal"
    >
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>➕ Crear Nuevo Usuario</h3>
          <button @click="closeCreateUserModal" class="close-btn">✕</button>
        </div>

        <div class="modal-body">
          <form @submit.prevent="createUser" class="user-form">
            <div class="form-group">
              <label for="username">Nombre de Usuario:</label>
              <input
                id="username"
                v-model="newUser.username"
                type="text"
                required
                class="form-input"
                placeholder="Ingrese nombre de usuario"
              />
            </div>

            <div class="form-group">
              <label for="email">Email:</label>
              <input
                id="email"
                v-model="newUser.email"
                type="email"
                required
                class="form-input"
                placeholder="usuario@ejemplo.com"
              />
            </div>

            <div class="form-group">
              <label for="password">Contraseña:</label>
              <input
                id="password"
                v-model="newUser.password"
                type="password"
                required
                class="form-input"
                placeholder="Mínimo 8 caracteres"
              />
            </div>

            <div class="form-group">
              <label for="role">Rol:</label>
              <select id="role" v-model="newUser.role" class="form-select">
                <option value="user">Usuario</option>
                <option value="developer">Desarrollador</option>
                <option value="admin">Administrador</option>
              </select>
            </div>

            <div class="form-group">
              <label for="metadata">Metadatos (JSON):</label>
              <textarea
                id="metadata"
                v-model="newUser.metadata"
                class="form-textarea"
                placeholder='{"departamento": "IT", "ubicacion": "Oficina"}'
                rows="3"
              ></textarea>
            </div>

            <div class="form-actions">
              <button
                type="button"
                @click="closeCreateUserModal"
                class="btn btn-cancel"
              >
                Cancelar
              </button>
              <button
                type="submit"
                class="btn btn-create"
                :disabled="isCreatingUser"
              >
                {{ isCreatingUser ? "Creando..." : "Crear Usuario" }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- Modal de Editar Usuario -->
    <div
      v-if="showEditUserModal"
      class="modal-overlay"
      @click="closeEditUserModal"
    >
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>✏️ Editar Usuario: {{ editingUser?.username }}</h3>
          <button @click="closeEditUserModal" class="close-btn">✕</button>
        </div>

        <div class="modal-body">
          <form @submit.prevent="updateUser" class="user-form">
            <div class="form-group">
              <label for="edit-username">Nombre de Usuario:</label>
              <input
                id="edit-username"
                v-model="editingUser.username"
                type="text"
                required
                class="form-input"
              />
            </div>

            <div class="form-group">
              <label for="edit-email">Email:</label>
              <input
                id="edit-email"
                v-model="editingUser.email"
                type="email"
                required
                class="form-input"
              />
            </div>

            <div class="form-group">
              <label for="edit-role">Rol:</label>
              <select
                id="edit-role"
                v-model="editingUser.role"
                class="form-select"
              >
                <option value="user">Usuario</option>
                <option value="developer">Desarrollador</option>
                <option value="admin">Administrador</option>
              </select>
            </div>

            <div class="form-group">
              <label class="checkbox-label">
                <input type="checkbox" v-model="editingUser.is_active" />
                Usuario Activo
              </label>
            </div>

            <div class="form-actions">
              <button
                type="button"
                @click="closeEditUserModal"
                class="btn btn-cancel"
              >
                Cancelar
              </button>
              <button
                type="submit"
                class="btn btn-update"
                :disabled="isUpdatingUser"
              >
                {{ isUpdatingUser ? "Actualizando..." : "Actualizar Usuario" }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import { apiService } from "../services/api.js";

const users = ref([]);
const searchQuery = ref("");
const roleFilter = ref("");
const statusFilter = ref("");
const showCreateUserModal = ref(false);
const showEditUserModal = ref(false);
const isCreatingUser = ref(false);
const isUpdatingUser = ref(false);

const newUser = ref({
  username: "",
  email: "",
  password: "",
  role: "user",
  metadata: {},
});

const editingUser = ref(null);

// Estadísticas calculadas
const activeUsersCount = computed(
  () => users.value.filter((u) => u.is_active).length
);
const adminUsersCount = computed(
  () => users.value.filter((u) => u.role === "admin").length
);
const developerUsersCount = computed(
  () => users.value.filter((u) => u.role === "developer").length
);

// Usuarios filtrados
const filteredUsers = computed(() => {
  let filtered = users.value;

  // Filtro de búsqueda
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase();
    filtered = filtered.filter(
      (user) =>
        user.username.toLowerCase().includes(query) ||
        user.email.toLowerCase().includes(query)
    );
  }

  // Filtro de rol
  if (roleFilter.value) {
    filtered = filtered.filter((user) => user.role === roleFilter.value);
  }

  // Filtro de estado
  if (statusFilter.value) {
    const isActive = statusFilter.value === "active";
    filtered = filtered.filter((user) => user.is_active === isActive);
  }

  return filtered;
});

// Funciones
const loadUsers = async () => {
  try {
    const data = await apiService.getUsers();
    users.value = data.users || [];
  } catch (error) {
    console.error("Error cargando usuarios:", error);
    // Fallback a datos simulados
    users.value = [
      {
        id: "1",
        username: "admin",
        email: "admin@jaosoft.com",
        role: "admin",
        is_active: true,
        created_at: new Date().toISOString(),
      },
      {
        id: "2",
        username: "developer",
        email: "dev@jaosoft.com",
        role: "developer",
        is_active: true,
        created_at: new Date().toISOString(),
      },
      {
        id: "3",
        username: "user",
        email: "user@jaosoft.com",
        role: "user",
        is_active: true,
        created_at: new Date().toISOString(),
      },
    ];
  }
};

const createUser = async () => {
  try {
    isCreatingUser.value = true;

    // Parsear metadata JSON
    let metadata = {};
    try {
      if (typeof newUser.value.metadata === "string") {
        metadata = JSON.parse(newUser.value.metadata || "{}");
      } else {
        metadata = newUser.value.metadata || {};
      }
    } catch (e) {
      alert("Error en formato JSON de metadata");
      return;
    }

    const userData = {
      username: newUser.value.username,
      email: newUser.value.email,
      password: newUser.value.password,
      role: newUser.value.role,
      metadata: metadata,
    };

    const result = await apiService.createUser(userData);

    alert("Usuario creado exitosamente");
    closeCreateUserModal();
    await loadUsers();
  } catch (error) {
    console.error("Error creando usuario:", error);
    alert(`Error creando usuario: ${error.message}`);
  } finally {
    isCreatingUser.value = false;
  }
};

const editUser = (user) => {
  editingUser.value = { ...user };
  showEditUserModal.value = true;
};

const updateUser = async () => {
  try {
    isUpdatingUser.value = true;

    const userData = {
      username: editingUser.value.username,
      email: editingUser.value.email,
      role: editingUser.value.role,
      is_active: editingUser.value.is_active,
    };

    const result = await apiService.updateUser(editingUser.value.id, userData);

    alert("Usuario actualizado exitosamente");
    closeEditUserModal();
    await loadUsers();
  } catch (error) {
    console.error("Error actualizando usuario:", error);
    alert(`Error actualizando usuario: ${error.message}`);
  } finally {
    isUpdatingUser.value = false;
  }
};

const toggleUserStatus = async (user) => {
  try {
    let result;
    if (user.is_active) {
      // Desactivar usuario
      result = await apiService.deleteUser(user.id);
    } else {
      // Activar usuario
      result = await apiService.activateUser(user.id);
    }

    alert(
      `Usuario ${user.is_active ? "desactivado" : "activado"} exitosamente`
    );
    await loadUsers();
  } catch (error) {
    console.error("Error cambiando estado de usuario:", error);
    alert(`Error cambiando estado de usuario: ${error.message}`);
  }
};

const resetUserPassword = (user) => {
  const newPassword = prompt(`Ingrese nueva contraseña para ${user.username}:`);
  if (newPassword && newPassword.length >= 8) {
    alert(`Función de reset password por implementar para: ${user.username}`);
  } else {
    alert("La contraseña debe tener al menos 8 caracteres");
  }
};

const deleteUser = (user) => {
  if (confirm(`¿Está seguro de desactivar al usuario ${user.username}?`)) {
    toggleUserStatus(user);
  }
};

const clearFilters = () => {
  searchQuery.value = "";
  roleFilter.value = "";
  statusFilter.value = "";
};

const getRoleName = (role) => {
  const roleNames = {
    admin: "Administrador",
    developer: "Desarrollador",
    user: "Usuario",
  };
  return roleNames[role] || role;
};

const getNoDataMessage = () => {
  if (searchQuery.value || roleFilter.value || statusFilter.value) {
    return "No se encontraron usuarios con los filtros aplicados";
  }
  return "Aún no hay usuarios en el sistema";
};

const formatDate = (dateString) => {
  if (!dateString) return "N/A";
  return new Date(dateString).toLocaleDateString("es-ES", {
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
};

const closeCreateUserModal = () => {
  showCreateUserModal.value = false;
  newUser.value = {
    username: "",
    email: "",
    password: "",
    role: "user",
    metadata: "{}",
  };
};

const closeEditUserModal = () => {
  showEditUserModal.value = false;
  editingUser.value = null;
};

// Lifecycle
onMounted(() => {
  loadUsers();
});
</script>

<style scoped>
.jaosoft-users {
  padding: 20px;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  min-height: 100vh;
  color: #e0e0e0;
}

.users-header {
  text-align: center;
  margin-bottom: 30px;
}

.users-header h1 {
  font-size: 2.5rem;
  margin-bottom: 10px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
}

.subtitle {
  font-size: 1.2rem;
  opacity: 0.9;
  margin-bottom: 20px;
}

.header-actions {
  display: flex;
  justify-content: center;
  gap: 15px;
  margin-top: 20px;
}

.create-user-btn {
  background: linear-gradient(45deg, #4caf50, #45a049);
  border: none;
  color: white;
  padding: 12px 24px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  transition: transform 0.2s;
}

.create-user-btn:hover {
  transform: translateY(-2px);
}

.refresh-btn {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  padding: 12px 24px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  transition: background 0.3s;
}

.refresh-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.users-stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  display: flex;
  align-items: center;
  gap: 15px;
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: translateY(-2px);
}

.stat-icon {
  font-size: 2.5rem;
}

.stat-info h3 {
  font-size: 2rem;
  margin: 0;
  font-weight: bold;
}

.stat-info p {
  margin: 0;
  opacity: 0.8;
  font-size: 0.9rem;
}

.users-filters {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 15px;
  padding: 20px;
  margin-bottom: 20px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.search-box {
  display: flex;
  gap: 10px;
  margin-bottom: 15px;
}

.search-input {
  flex: 1;
  padding: 12px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  font-size: 1rem;
}

.search-input::placeholder {
  color: rgba(255, 255, 255, 0.6);
}

.search-btn {
  background: rgba(255, 255, 255, 0.2);
  border: none;
  color: white;
  padding: 12px 15px;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.3s;
}

.search-btn:hover {
  background: rgba(255, 255, 255, 0.3);
}

.filter-controls {
  display: flex;
  gap: 15px;
  align-items: center;
  flex-wrap: wrap;
}

.filter-select {
  padding: 8px 12px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  font-size: 0.9rem;
}

.clear-filters-btn {
  background: rgba(255, 152, 0, 0.2);
  border: 1px solid rgba(255, 152, 0, 0.3);
  color: #ff9800;
  padding: 8px 15px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: background 0.3s;
}

.clear-filters-btn:hover {
  background: rgba(255, 152, 0, 0.3);
}

.users-table-container {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 15px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.users-table {
  width: 100%;
  border-collapse: collapse;
}

.users-table th {
  background: rgba(255, 255, 255, 0.1);
  padding: 15px;
  text-align: left;
  font-weight: 600;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.users-table td {
  padding: 15px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.user-row:hover {
  background: rgba(255, 255, 255, 0.05);
}

.user-cell {
  display: flex;
  align-items: center;
}

.user-info-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-avatar-small {
  width: 35px;
  height: 35px;
  border-radius: 50%;
  background: linear-gradient(45deg, #667eea, #764ba2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 1rem;
  color: white;
}

.user-details {
  display: flex;
  flex-direction: column;
}

.user-details small {
  opacity: 0.6;
  font-size: 0.8rem;
}

.role-badge {
  padding: 4px 12px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 500;
}

.role-badge.admin {
  background: rgba(244, 67, 54, 0.2);
  color: #f44336;
}

.role-badge.developer {
  background: rgba(255, 152, 0, 0.2);
  color: #ff9800;
}

.role-badge.user {
  background: rgba(76, 175, 80, 0.2);
  color: #4caf50;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 500;
}

.status-badge.active {
  background: rgba(76, 175, 80, 0.2);
  color: #4caf50;
}

.status-badge.inactive {
  background: rgba(244, 67, 54, 0.2);
  color: #f44336;
}

.last-login {
  font-family: monospace;
  font-size: 0.9rem;
}

.no-login {
  color: rgba(255, 255, 255, 0.5);
  font-style: italic;
}

.actions-cell {
  min-width: 200px;
}

.action-buttons {
  display: flex;
  gap: 5px;
  flex-wrap: wrap;
}

.btn {
  padding: 6px 10px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.8rem;
  transition: all 0.3s;
}

.btn-edit {
  background: rgba(33, 150, 243, 0.2);
  color: #2196f3;
}

.btn-deactivate {
  background: rgba(244, 67, 54, 0.2);
  color: #f44336;
}

.btn-activate {
  background: rgba(76, 175, 80, 0.2);
  color: #4caf50;
}

.btn-reset {
  background: rgba(255, 193, 7, 0.2);
  color: #ffc107;
}

.btn-delete {
  background: rgba(156, 39, 176, 0.2);
  color: #9c27b0;
}

.btn:hover {
  transform: translateY(-1px);
}

.no-users-found {
  text-align: center;
  padding: 60px 20px;
  color: rgba(255, 255, 255, 0.7);
}

.no-data-icon {
  font-size: 4rem;
  margin-bottom: 20px;
  opacity: 0.5;
}

.create-first-btn {
  background: linear-gradient(45deg, #667eea, #764ba2);
  border: none;
  color: white;
  padding: 12px 24px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  margin-top: 20px;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
  border-radius: 15px;
  width: 90%;
  max-width: 500px;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
}

.modal-header h3 {
  margin: 0;
  color: white;
}

.close-btn {
  background: none;
  border: none;
  color: white;
  font-size: 1.5rem;
  cursor: pointer;
  padding: 5px;
}

.modal-body {
  padding: 20px;
}

.user-form {
  display: grid;
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.form-group label {
  font-weight: 500;
  color: #e0e0e0;
}

.form-input,
.form-select,
.form-textarea {
  padding: 12px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  font-size: 1rem;
}

.form-input::placeholder {
  color: rgba(255, 255, 255, 0.6);
}

.form-textarea {
  resize: vertical;
  min-height: 80px;
  font-family: monospace;
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.checkbox-label input[type="checkbox"] {
  width: 16px;
  height: 16px;
}

.form-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
  margin-top: 20px;
}

.btn-cancel {
  background: rgba(255, 255, 255, 0.1);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.btn-create {
  background: linear-gradient(45deg, #4caf50, #45a049);
  color: white;
}

.btn-update {
  background: linear-gradient(45deg, #2196f3, #1976d2);
  color: white;
}

.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .users-table-container {
    overflow-x: auto;
  }

  .users-table {
    min-width: 600px;
  }

  .header-actions {
    flex-direction: column;
    align-items: center;
  }

  .filter-controls {
    flex-direction: column;
    align-items: stretch;
  }

  .action-buttons {
    flex-direction: column;
  }

  .btn {
    font-size: 0.7rem;
    padding: 4px 8px;
  }
}
</style>
