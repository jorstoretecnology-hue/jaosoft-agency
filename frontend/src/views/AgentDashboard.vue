<template>
  <div class="min-h-screen p-8 bg-gray-50">
    <!-- Protección visual basada en roles -->
    <template v-if="hasPermission('admin')">
      <h1 class="text-4xl font-extrabold text-gray-900 mb-8 text-center">
        Panel de Monitoreo de Agentes
      </h1>

      <!-- Sección de Agentes del Frontend -->
      <div class="bg-white rounded-2xl shadow-lg p-6 mb-8">
        <h2 class="text-2xl font-bold text-gray-800 mb-4">
          Agentes del Frontend
        </h2>
        <div class="overflow-x-auto">
          <table class="min-w-full bg-white">
            <thead>
              <tr>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  ID
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Nombre
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Rol
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Estado
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Última Acción
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Acciones
                </th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="agent in frontendAgents" :key="agent.id">
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  {{ agent.id }}
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  {{ agent.name }}
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  {{ agent.role }}
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  <span
                    :class="{
                      'text-green-600 font-medium':
                        agent.state.apiStatus === 'conectada' ||
                        agent.state.isCompatible,
                      'text-red-600 font-medium':
                        agent.state.apiStatus === 'desconectada' ||
                        !agent.state.isCompatible,
                      'text-yellow-600 font-medium':
                        agent.state.apiStatus === 'cargando',
                    }"
                  >
                    {{
                      agent.id === "api-status-agent"
                        ? agent.state.apiStatus
                        : agent.id === "compatibility-agent"
                        ? agent.state.isCompatible
                          ? "Compatible"
                          : "Incompatible"
                        : "N/A"
                    }}
                  </span>
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  <span v-if="agent.id === 'recommendation-agent'">{{
                    agent.state.recommendation || "Sin recomendación"
                  }}</span>
                  <span v-else-if="agent.id === 'compatibility-agent'">{{
                    agent.state.compatibilityWarning ||
                    agent.state.compatibilitySuccess ||
                    "Sin verificar"
                  }}</span>
                  <span v-else-if="agent.id === 'api-status-agent'"
                    >Última verificación:
                    {{ new Date().toLocaleTimeString() }}</span
                  >
                  <span v-else>N/A</span>
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  <button
                    @click="
                      executeFrontendAgent(agent.id, 'checkApiStatus', true)
                    "
                    v-if="agent.id === 'api-status-agent'"
                    class="bg-blue-500 hover:bg-blue-600 text-white text-xs font-semibold py-1 px-2 rounded"
                  >
                    Verificar API
                  </button>
                  <button
                    @click="
                      executeFrontendAgent(
                        agent.id,
                        'checkCompatibility',
                        'vue',
                        'supabase'
                      )
                    "
                    v-else-if="agent.id === 'compatibility-agent'"
                    class="bg-blue-500 hover:bg-blue-600 text-white text-xs font-semibold py-1 px-2 rounded"
                  >
                    Verificar Compatibilidad
                  </button>
                  <button
                    @click="
                      executeFrontendAgent(
                        agent.id,
                        'updateRecommendation',
                        'saas',
                        'realestate'
                      )
                    "
                    v-else-if="agent.id === 'recommendation-agent'"
                    class="bg-blue-500 hover:bg-blue-600 text-white text-xs font-semibold py-1 px-2 rounded"
                  >
                    Generar Recomendación
                  </button>
                  <span v-else>N/A</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Sección de Agentes del Backend -->
      <div class="bg-white rounded-2xl shadow-lg p-6 mb-8">
        <h2 class="text-2xl font-bold text-gray-800 mb-4">
          Agentes del Backend
        </h2>
        <div class="overflow-x-auto">
          <table class="min-w-full bg-white">
            <thead>
              <tr>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  ID
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Nombre
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Rol
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Estado
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Descripción
                </th>
                <th
                  class="py-2 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Acciones
                </th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="agent in backendAgents" :key="agent.id">
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  {{ agent.id }}
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  {{ agent.name }}
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  {{ agent.role }}
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  <span
                    :class="{
                      'text-green-600 font-medium': agent.status === 'activo',
                      'text-yellow-600 font-medium':
                        agent.status === 'en espera',
                      'text-red-600 font-medium':
                        agent.status === 'error' ||
                        agent.status === 'desconocido',
                    }"
                  >
                    {{ agent.status }}
                  </span>
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  {{ agent.description }}
                </td>
                <td class="py-2 px-4 border-b text-sm text-gray-700">
                  <button
                    @click="requestBackendAgentStatus(agent.id)"
                    class="bg-blue-500 hover:bg-blue-600 text-white text-xs font-semibold py-1 px-2 rounded"
                  >
                    Solicitar Estado
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Última Acción Ejecutada -->
      <div v-if="lastActionLog" class="bg-white rounded-2xl shadow-lg p-6 mb-8">
        <h2 class="text-2xl font-bold text-gray-800 mb-4">
          Última Acción Ejecutada
        </h2>
        <div class="space-y-2 text-gray-700 text-sm">
          <p>
            <strong>Agente:</strong> {{ lastActionLog.agente }} ({{
              lastActionLog.tipo
            }})
          </p>
          <p><strong>Acción:</strong> {{ lastActionLog.accion }}</p>
          <p>
            <strong>Resultado:</strong>
            {{ JSON.stringify(lastActionLog.resultado) }}
          </p>
          <p><strong>Nivel:</strong> {{ lastActionLog.nivel }}</p>
          <p>
            <strong>Fecha:</strong>
            {{ new Date(lastActionLog.timestamp).toLocaleString() }}
          </p>
        </div>
      </div>

      <!-- Controles Globales -->
      <div class="bg-white rounded-2xl shadow-lg p-6 flex justify-center gap-4">
        <button
          @click="refreshAllAgents"
          class="bg-purple-600 hover:bg-purple-700 text-white font-semibold py-2 px-4 rounded-lg transition transform hover:scale-[1.02]"
        >
          Actualizar Todos
        </button>
        <button
          @click="goToLogs"
          class="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-lg transition transform hover:scale-[1.02]"
        >
          Ver Historial de Logs
        </button>
        <!-- Futura implementación de conexión en tiempo real -->
        <button
          class="bg-gray-300 text-gray-700 font-semibold py-2 px-4 rounded-lg cursor-not-allowed"
          disabled
        >
          Conectar Tiempo Real (Futuro)
        </button>
      </div>
    </template>

    <!-- Mensaje de acceso denegado para usuarios sin permisos -->
    <template v-else>
      <div class="text-center p-8">
        <div class="text-6xl mb-4 text-red-500">
          <svg
            class="mx-auto h-24 w-24 text-red-500"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
            aria-hidden="true"
          >
            <path
              vector-effect="non-scaling-stroke"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
              d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L3.732 16.5c-.77.833.192 2.5 1.732 2.5z"
            />
          </svg>
        </div>
        <h2 class="text-3xl font-extrabold text-gray-900 mb-4">
          Acceso Denegado
        </h2>
        <p class="text-gray-600 mb-6">
          Este panel requiere permisos de administrador para su acceso.
        </p>
        <div class="space-x-4">
          <button
            @click="goHome"
            class="bg-purple-600 hover:bg-purple-700 text-white font-semibold py-2 px-4 rounded-lg transition"
          >
            Ir al Inicio
          </button>
          <button
            @click="goLogin"
            class="bg-gray-500 hover:bg-gray-600 text-white font-semibold py-2 px-4 rounded-lg transition"
          >
            Cambiar Usuario
          </button>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import { useRouter } from "vue-router";
import { agentCoordinator } from "../agents/agentCoordinator";
import {
  listBackendAgents,
  getBackendAgentStatus,
} from "../services/backendAgentService";
import { useAgentLogService } from "../services/agentLogService";
import { useAuthService } from "../services/authService";

const frontendAgents = ref([]);
const backendAgents = ref([]);
const router = useRouter();
const { logs, addLog } = useAgentLogService();
const { hasPermission } = useAuthService();

const lastActionLog = computed(() => {
  return logs.value.length > 0 ? logs.value[logs.value.length - 1] : null;
});

// Ir al inicio
const goHome = () => {
  router.push("/");
};

// Ir al login para cambiar de usuario/rol
const goLogin = () => {
  router.push("/login");
};

// Cargar agentes del frontend y observar sus estados
const loadFrontendAgents = async () => {
  const registeredAgents = agentCoordinator.listAgents();
  frontendAgents.value = registeredAgents.map((agent) => {
    const agentInstance = agentCoordinator.getAgentById(agent.id);
    // Vincular el estado reactivo del composable directamente
    return {
      ...agent,
      state: agentInstance.instance, // Asume que la instancia del composable expone su estado directamente
    };
  });
  console.log("Agentes Frontend cargados:", frontendAgents.value);
};

// Ejecutar una acción de agente frontend y registrar el log
const executeFrontendAgent = async (agentId, actionName, ...args) => {
  const agentDef = agentCoordinator.getAgentById(agentId);
  if (!agentDef) return;

  let result = null;
  let level = "info";
  try {
    result = await agentCoordinator.executeAgent(agentId, actionName, ...args);
    addLog({
      agente: agentDef.name,
      accion: actionName,
      resultado: result,
      tipo: "frontend",
      nivel: "info",
    });
  } catch (error) {
    console.error(
      `Error al ejecutar acción ${actionName} en ${agentId}:`,
      error
    );
    result = error.message;
    level = "error";
    addLog({
      agente: agentDef.name,
      accion: actionName,
      resultado: result,
      tipo: "frontend",
      nivel: level,
    });
  }
  // Forzar actualización del estado del agente en la tabla si es necesario
  loadFrontendAgents();
};

// Cargar agentes del backend
const loadBackendAgents = async () => {
  try {
    backendAgents.value = await listBackendAgents();
    addLog({
      agente: "Coordinador Backend",
      accion: "listBackendAgents",
      resultado: backendAgents.value.map((a) => a.id),
      tipo: "backend",
      nivel: "info",
    });
  } catch (error) {
    console.error("Error al cargar agentes backend:", error);
    addLog({
      agente: "Coordinador Backend",
      accion: "listBackendAgents",
      resultado: error.message,
      tipo: "backend",
      nivel: "error",
    });
  }
};

// Solicitar estado de un agente backend específico
const requestBackendAgentStatus = async (agentId) => {
  const agentDef = backendAgents.value.find((a) => a.id === agentId);
  if (!agentDef) return;

  let result = null;
  let level = "info";
  try {
    result = await getBackendAgentStatus(agentId);
    addLog({
      agente: agentDef.name,
      accion: "getBackendAgentStatus",
      resultado: result,
      tipo: "backend",
      nivel: "info",
    });
    // Actualizar el estado del agente en la lista
    const index = backendAgents.value.findIndex((a) => a.id === agentId);
    if (index !== -1) {
      backendAgents.value[index] = { ...backendAgents.value[index], ...result };
    }
  } catch (error) {
    console.error(
      `Error al solicitar estado de agente backend ${agentId}:`,
      error
    );
    result = error.message;
    level = "error";
    addLog({
      agente: agentDef.name,
      accion: "getBackendAgentStatus",
      resultado: result,
      tipo: "backend",
      nivel: level,
    });
  }
};

// Actualizar todos los agentes (frontend y backend)
const refreshAllAgents = async () => {
  await loadFrontendAgents();
  await loadBackendAgents();
  addLog({
    agente: "Sistema Global",
    accion: "refreshAllAgents",
    resultado: "Agentes frontend y backend actualizados.",
    tipo: "global",
    nivel: "info",
  });
};

onMounted(() => {
  refreshAllAgents();
  // Iniciar la verificación automática de la API a través del composable
  // useApiStatus ya lo hace en su onMounted
});
</script>

<style scoped>
/* Estilos específicos para el dashboard */
table {
  width: 100%;
  border-collapse: collapse;
}
th,
td {
  text-align: left;
  padding: 8px;
}
thead th {
  background-color: #f3f4f6; /* gray-100 */
}
</style>
