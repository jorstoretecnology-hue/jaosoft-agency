<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Header -->
    <div class="bg-white shadow-sm border-b">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <div>
            <h1 class="text-3xl font-bold text-gray-900">
              Configuración del Sistema
            </h1>
            <p class="mt-1 text-sm text-gray-500">
              Administra el ecosistema JaoSoft Agency
            </p>
          </div>
          <div class="flex items-center space-x-3">
            <div class="flex items-center text-sm text-gray-500">
              <div class="w-2 h-2 bg-green-400 rounded-full mr-2"></div>
              Sistema activo
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Navigation Tabs -->
    <div class="bg-white border-b">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <nav class="flex space-x-8">
          <button
            v-for="tab in tabs"
            :key="tab.id"
            @click="activeTab = tab.id"
            :class="[
              'py-4 px-1 border-b-2 font-medium text-sm transition-colors',
              activeTab === tab.id
                ? 'border-blue-500 text-blue-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300',
            ]"
          >
            <component :is="tab.icon" class="w-5 h-5 mr-2 inline-block" />
            {{ tab.name }}
          </button>
        </nav>
      </div>
    </div>

    <!-- Content -->
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <!-- Environment Tab -->
      <div v-if="activeTab === 'environment'" class="space-y-6">
        <div class="bg-white shadow rounded-lg">
          <div class="px-6 py-4 border-b border-gray-200">
            <h3 class="text-lg font-medium text-gray-900">
              Variables de Entorno
            </h3>
            <p class="mt-1 text-sm text-gray-500">
              Configuración de variables de entorno del sistema
            </p>
          </div>
          <div class="p-6">
            <div class="grid grid-cols-1 gap-6 sm:grid-cols-2">
              <div>
                <label class="block text-sm font-medium text-gray-700"
                  >SUPABASE_URL</label
                >
                <input
                  type="text"
                  class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  :value="envVars.SUPABASE_URL"
                  readonly
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700"
                  >SUPABASE_ANON_KEY</label
                >
                <input
                  type="password"
                  class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  :value="envVars.SUPABASE_ANON_KEY"
                  readonly
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700"
                  >API_PORT</label
                >
                <input
                  type="text"
                  class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  :value="envVars.API_PORT"
                  readonly
                />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700"
                  >FRONTEND_PORT</label
                >
                <input
                  type="text"
                  class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
                  :value="envVars.FRONTEND_PORT"
                  readonly
                />
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Agents Tab -->
      <div v-if="activeTab === 'agents'" class="space-y-6">
        <div class="bg-white shadow rounded-lg">
          <div class="px-6 py-4 border-b border-gray-200">
            <h3 class="text-lg font-medium text-gray-900">
              Gestión de Agentes
            </h3>
            <p class="mt-1 text-sm text-gray-500">
              Control y monitoreo de agentes del sistema
            </p>
          </div>
          <div class="p-6">
            <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
              <div
                v-for="agent in agents"
                :key="agent.id"
                class="border rounded-lg p-4"
              >
                <div class="flex items-center justify-between">
                  <div>
                    <h4 class="font-medium text-gray-900">{{ agent.name }}</h4>
                    <p class="text-sm text-gray-500">{{ agent.role }}</p>
                  </div>
                  <div class="flex items-center">
                    <div
                      :class="[
                        'w-3 h-3 rounded-full mr-2',
                        agent.status === 'active'
                          ? 'bg-green-400'
                          : 'bg-red-400',
                      ]"
                    ></div>
                    <span class="text-sm capitalize">{{ agent.status }}</span>
                  </div>
                </div>
                <div class="mt-3 flex space-x-2">
                  <button class="text-blue-600 hover:text-blue-500 text-sm">
                    Reiniciar
                  </button>
                  <button class="text-gray-600 hover:text-gray-500 text-sm">
                    Logs
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Database Tab -->
      <div v-if="activeTab === 'database'" class="space-y-6">
        <div class="bg-white shadow rounded-lg">
          <div class="px-6 py-4 border-b border-gray-200">
            <h3 class="text-lg font-medium text-gray-900">Base de Datos</h3>
            <p class="mt-1 text-sm text-gray-500">
              Información y estadísticas de la base de datos
            </p>
          </div>
          <div class="p-6">
            <div class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
              <div class="bg-gray-50 rounded-lg p-4">
                <div class="text-2xl font-bold text-gray-900">
                  {{ dbStats.projects }}
                </div>
                <div class="text-sm text-gray-500">Proyectos</div>
              </div>
              <div class="bg-gray-50 rounded-lg p-4">
                <div class="text-2xl font-bold text-gray-900">
                  {{ dbStats.metrics }}
                </div>
                <div class="text-sm text-gray-500">Métricas</div>
              </div>
              <div class="bg-gray-50 rounded-lg p-4">
                <div class="text-2xl font-bold text-gray-900">
                  {{ dbStats.logs }}
                </div>
                <div class="text-sm text-gray-500">Logs</div>
              </div>
              <div class="bg-gray-50 rounded-lg p-4">
                <div class="text-2xl font-bold text-gray-900">
                  {{ dbStats.users }}
                </div>
                <div class="text-sm text-gray-500">Usuarios</div>
              </div>
            </div>
            <div class="mt-6 flex space-x-3">
              <button
                class="bg-red-600 text-white px-4 py-2 rounded-md hover:bg-red-700"
              >
                Limpiar Logs
              </button>
              <button
                class="bg-gray-600 text-white px-4 py-2 rounded-md hover:bg-gray-700"
              >
                Backup
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Users Tab -->
      <div v-if="activeTab === 'users'" class="space-y-6">
        <!-- Stats Cards -->
        <div class="grid grid-cols-1 gap-6 sm:grid-cols-3">
          <div class="bg-white shadow rounded-lg p-6">
            <div class="flex items-center">
              <div class="p-2 bg-blue-500 rounded-lg">
                <svg
                  class="w-6 h-6 text-white"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197m13.5-9a2.5 2.5 0 11-5 0 2.5 2.5 0 015 0z"
                  ></path>
                </svg>
              </div>
              <div class="ml-4">
                <div class="text-2xl font-bold text-gray-900">
                  {{ userStats.total }}
                </div>
                <div class="text-sm text-gray-500">Total Usuarios</div>
              </div>
            </div>
          </div>
          <div class="bg-white shadow rounded-lg p-6">
            <div class="flex items-center">
              <div class="p-2 bg-green-500 rounded-lg">
                <svg
                  class="w-6 h-6 text-white"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
                  ></path>
                </svg>
              </div>
              <div class="ml-4">
                <div class="text-2xl font-bold text-gray-900">
                  {{ userStats.active }}
                </div>
                <div class="text-sm text-gray-500">Activos</div>
              </div>
            </div>
          </div>
          <div class="bg-white shadow rounded-lg p-6">
            <div class="flex items-center">
              <div class="p-2 bg-yellow-500 rounded-lg">
                <svg
                  class="w-6 h-6 text-white"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"
                  ></path>
                </svg>
              </div>
              <div class="ml-4">
                <div class="text-2xl font-bold text-gray-900">
                  {{ userStats.admins }}
                </div>
                <div class="text-sm text-gray-500">Administradores</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Users Table -->
        <div class="bg-white shadow rounded-lg">
          <div
            class="px-6 py-4 border-b border-gray-200 flex justify-between items-center"
          >
            <div>
              <h3 class="text-lg font-medium text-gray-900">
                Gestión de Usuarios
              </h3>
              <p class="mt-1 text-sm text-gray-500">
                Administra usuarios y sus permisos
              </p>
            </div>
            <button
              @click="openUserModal()"
              class="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 flex items-center"
            >
              <svg
                class="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M12 6v6m0 0v6m0-6h6m-6 0H6"
                ></path>
              </svg>
              Nuevo Usuario
            </button>
          </div>

          <!-- Filters -->
          <div class="px-6 py-3 border-b border-gray-200">
            <div class="flex space-x-4">
              <select
                v-model="userFilters.role"
                class="border-gray-300 rounded-md text-sm"
              >
                <option value="">Todos los roles</option>
                <option value="admin">Administrador</option>
                <option value="developer">Desarrollador</option>
                <option value="user">Usuario</option>
              </select>
              <select
                v-model="userFilters.status"
                class="border-gray-300 rounded-md text-sm"
              >
                <option value="">Todos los estados</option>
                <option value="true">Activo</option>
                <option value="false">Inactivo</option>
              </select>
            </div>
          </div>

          <!-- Table -->
          <div class="overflow-x-auto">
            <table class="min-w-full divide-y divide-gray-200">
              <thead class="bg-gray-50">
                <tr>
                  <th
                    class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                  >
                    Usuario
                  </th>
                  <th
                    class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                  >
                    Rol
                  </th>
                  <th
                    class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                  >
                    Estado
                  </th>
                  <th
                    class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                  >
                    Creado
                  </th>
                  <th
                    class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                  >
                    Acciones
                  </th>
                </tr>
              </thead>
              <tbody class="bg-white divide-y divide-gray-200">
                <tr v-for="user in filteredUsers" :key="user.id">
                  <td class="px-6 py-4 whitespace-nowrap">
                    <div class="flex items-center">
                      <div class="flex-shrink-0 h-10 w-10">
                        <div
                          class="h-10 w-10 rounded-full bg-gray-300 flex items-center justify-center"
                        >
                          <span class="text-sm font-medium text-gray-700">
                            {{ user.nombre.charAt(0).toUpperCase() }}
                          </span>
                        </div>
                      </div>
                      <div class="ml-4">
                        <div class="text-sm font-medium text-gray-900">
                          {{ user.nombre }}
                        </div>
                        <div class="text-sm text-gray-500">
                          {{ user.email }}
                        </div>
                      </div>
                    </div>
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap">
                    <span
                      :class="[
                        'inline-flex px-2 py-1 text-xs font-semibold rounded-full',
                        user.rol === 'admin'
                          ? 'bg-red-100 text-red-800'
                          : user.rol === 'developer'
                          ? 'bg-blue-100 text-blue-800'
                          : 'bg-gray-100 text-gray-800',
                      ]"
                    >
                      {{ getRoleName(user.rol) }}
                    </span>
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap">
                    <span
                      :class="[
                        'inline-flex px-2 py-1 text-xs font-semibold rounded-full',
                        user.activo
                          ? 'bg-green-100 text-green-800'
                          : 'bg-red-100 text-red-800',
                      ]"
                    >
                      {{ user.activo ? "Activo" : "Inactivo" }}
                    </span>
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {{ formatDate(user.fecha_creacion) }}
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <button
                      @click="editUser(user)"
                      class="text-blue-600 hover:text-blue-900 mr-3"
                    >
                      Editar
                    </button>
                    <button
                      @click="deleteUser(user)"
                      class="text-red-600 hover:text-red-900"
                    >
                      Eliminar
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- Backups Tab -->
      <div v-if="activeTab === 'backups'" class="space-y-6">
        <div class="bg-white shadow rounded-lg">
          <div class="px-6 py-4 border-b border-gray-200">
            <h3 class="text-lg font-medium text-gray-900">
              Backups del Sistema
            </h3>
            <p class="mt-1 text-sm text-gray-500">
              Gestión de copias de seguridad
            </p>
          </div>
          <div class="p-6">
            <div class="text-center py-12">
              <svg
                class="mx-auto h-12 w-12 text-gray-400"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                ></path>
              </svg>
              <h3 class="mt-2 text-sm font-medium text-gray-900">
                No hay backups
              </h3>
              <p class="mt-1 text-sm text-gray-500">
                Los backups se generarán automáticamente.
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- Integrations Tab -->
      <div v-if="activeTab === 'integrations'" class="space-y-6">
        <div class="bg-white shadow rounded-lg">
          <div class="px-6 py-4 border-b border-gray-200">
            <h3 class="text-lg font-medium text-gray-900">Integraciones</h3>
            <p class="mt-1 text-sm text-gray-500">
              Servicios externos conectados
            </p>
          </div>
          <div class="p-6">
            <div class="text-center py-12">
              <svg
                class="mx-auto h-12 w-12 text-gray-400"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"
                ></path>
              </svg>
              <h3 class="mt-2 text-sm font-medium text-gray-900">
                Sin integraciones
              </h3>
              <p class="mt-1 text-sm text-gray-500">
                Las integraciones se configurarán próximamente.
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- History Tab -->
      <div v-if="activeTab === 'history'" class="space-y-6">
        <div class="bg-white shadow rounded-lg">
          <div class="px-6 py-4 border-b border-gray-200">
            <h3 class="text-lg font-medium text-gray-900">
              Historial de Cambios
            </h3>
            <p class="mt-1 text-sm text-gray-500">
              Registro de actividades del sistema
            </p>
          </div>
          <div class="p-6">
            <div class="text-center py-12">
              <svg
                class="mx-auto h-12 w-12 text-gray-400"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4"
                ></path>
              </svg>
              <h3 class="mt-2 text-sm font-medium text-gray-900">
                Historial vacío
              </h3>
              <p class="mt-1 text-sm text-gray-500">
                El historial se generará automáticamente.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- User Modal -->
    <div
      v-if="showUserModal"
      class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50"
    >
      <div
        class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white"
      >
        <div class="mt-3">
          <h3 class="text-lg font-medium text-gray-900 mb-4">
            {{ editingUser ? "Editar Usuario" : "Nuevo Usuario" }}
          </h3>
          <form @submit.prevent="saveUser" class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700"
                >Nombre</label
              >
              <input
                v-model="userForm.nombre"
                type="text"
                required
                class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700"
                >Email</label
              >
              <input
                v-model="userForm.email"
                type="email"
                required
                class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700"
                >Contraseña</label
              >
              <input
                v-model="userForm.password"
                type="password"
                :required="!editingUser"
                class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Rol</label>
              <select
                v-model="userForm.rol"
                required
                class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500"
              >
                <option value="admin">Administrador</option>
                <option value="developer">Desarrollador</option>
                <option value="user">Usuario</option>
              </select>
            </div>
            <div class="flex items-center">
              <input
                v-model="userForm.activo"
                type="checkbox"
                class="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
              />
              <label class="ml-2 block text-sm text-gray-900">
                Usuario activo
              </label>
            </div>
            <div class="flex justify-end space-x-3 pt-4">
              <button
                type="button"
                @click="closeUserModal"
                class="bg-gray-300 text-gray-700 px-4 py-2 rounded-md hover:bg-gray-400"
              >
                Cancelar
              </button>
              <button
                type="submit"
                class="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700"
              >
                {{ editingUser ? "Actualizar" : "Crear" }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from "vue";
import axios from "axios";

export default {
  name: "JaosoftConfig",
  setup() {
    const activeTab = ref("environment");
    const showUserModal = ref(false);
    const editingUser = ref(null);
    const users = ref([]);
    const userStats = ref({
      total: 0,
      active: 0,
      admins: 0,
    });

    const tabs = [
      { id: "environment", name: "Entorno", icon: "CogIcon" },
      { id: "agents", name: "Agentes", icon: "CpuChipIcon" },
      { id: "database", name: "Base de datos", icon: "ServerIcon" },
      { id: "backups", name: "Backups", icon: "ArchiveBoxIcon" },
      { id: "users", name: "Usuarios", icon: "UsersIcon" },
      { id: "integrations", name: "Integraciones", icon: "LinkIcon" },
      { id: "history", name: "Historial", icon: "ClockIcon" },
    ];

    const envVars = ref({
      SUPABASE_URL: "http://127.0.0.1:54321",
      SUPABASE_ANON_KEY: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      API_PORT: "8000",
      FRONTEND_PORT: "5174",
    });

    const agents = ref([
      {
        id: 1,
        name: "RecommendationAgent",
        role: "Sistema de recomendaciones",
        status: "active",
      },
      {
        id: 2,
        name: "CompatibilityAgent",
        role: "Verificación de compatibilidad",
        status: "active",
      },
      {
        id: 3,
        name: "ApiStatusAgent",
        role: "Monitoreo de API",
        status: "active",
      },
    ]);

    const dbStats = ref({
      projects: 0,
      metrics: 0,
      logs: 0,
      users: 0,
    });

    const userFilters = ref({
      role: "",
      status: "",
    });

    const userForm = ref({
      nombre: "",
      email: "",
      password: "",
      rol: "user",
      activo: true,
    });

    const filteredUsers = computed(() => {
      return users.value.filter((user) => {
        if (userFilters.value.role && user.rol !== userFilters.value.role)
          return false;
        if (
          userFilters.value.status !== "" &&
          user.activo.toString() !== userFilters.value.status
        )
          return false;
        return true;
      });
    });

    const getRoleName = (role) => {
      const roles = {
        admin: "Administrador",
        developer: "Desarrollador",
        user: "Usuario",
      };
      return roles[role] || role;
    };

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString("es-ES");
    };

    const fetchUsers = async () => {
      try {
        const response = await axios.get("http://localhost:8000/jaosoft/users");
        users.value = response.data;
        updateUserStats();
      } catch (error) {
        console.error("Error fetching users:", error);
        // Fallback to mock data
        users.value = [
          {
            id: 1,
            nombre: "Admin User",
            email: "admin@jaosoft.com",
            rol: "admin",
            activo: true,
            fecha_creacion: new Date().toISOString(),
          },
          {
            id: 2,
            nombre: "Developer User",
            email: "dev@jaosoft.com",
            rol: "developer",
            activo: true,
            fecha_creacion: new Date().toISOString(),
          },
        ];
        updateUserStats();
      }
    };

    const updateUserStats = () => {
      userStats.value.total = users.value.length;
      userStats.value.active = users.value.filter((u) => u.activo).length;
      userStats.value.admins = users.value.filter(
        (u) => u.rol === "admin"
      ).length;
    };

    const openUserModal = (user = null) => {
      editingUser.value = user;
      if (user) {
        userForm.value = { ...user };
      } else {
        userForm.value = {
          nombre: "",
          email: "",
          password: "",
          rol: "user",
          activo: true,
        };
      }
      showUserModal.value = true;
    };

    const closeUserModal = () => {
      showUserModal.value = false;
      editingUser.value = null;
      userForm.value = {
        nombre: "",
        email: "",
        password: "",
        rol: "user",
        activo: true,
      };
    };

    const saveUser = async () => {
      try {
        if (editingUser.value) {
          await axios.put(
            `http://localhost:8000/jaosoft/users/${editingUser.value.id}`,
            userForm.value
          );
        } else {
          await axios.post(
            "http://localhost:8000/jaosoft/users",
            userForm.value
          );
        }
        await fetchUsers();
        closeUserModal();
      } catch (error) {
        console.error("Error saving user:", error);
        alert("Error al guardar usuario");
      }
    };

    const editUser = (user) => {
      openUserModal(user);
    };

    const deleteUser = async (user) => {
      if (confirm(`¿Estás seguro de eliminar al usuario ${user.nombre}?`)) {
        try {
          await axios.delete(`http://localhost:8000/jaosoft/users/${user.id}`);
          await fetchUsers();
        } catch (error) {
          console.error("Error deleting user:", error);
          alert("Error al eliminar usuario");
        }
      }
    };

    onMounted(() => {
      fetchUsers();
    });

    return {
      activeTab,
      tabs,
      showUserModal,
      editingUser,
      users,
      userStats,
      envVars,
      agents,
      dbStats,
      userFilters,
      userForm,
      filteredUsers,
      getRoleName,
      formatDate,
      openUserModal,
      closeUserModal,
      saveUser,
      editUser,
      deleteUser,
    };
  },
};
</script>

<style scoped>
/* Additional styles if needed */
</style>
