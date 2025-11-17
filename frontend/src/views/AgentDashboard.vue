<template>
  <div class="agent-dashboard">
    <!-- Protección visual basada en roles -->
    <template v-if="hasPermission('admin')">
      <div class="dashboard-header">
        <div class="header-content">
          <h1 class="dashboard-title">🤖 Panel de Monitoreo de Agentes</h1>
          <p class="dashboard-subtitle">
            Sistema Multi-Agente - Monitoreo en Tiempo Real
          </p>
        </div>
        <div class="header-actions">
          <button @click="refreshAllAgents" class="refresh-btn">
            🔄 Actualizar Todo
          </button>
          <router-link to="/agent-logs" class="logs-btn">
            📋 Ver Logs
          </router-link>
        </div>
      </div>

      <!-- Sección de Agentes del Frontend -->
      <div class="panel frontend-panel">
        <div class="panel-header">
          <h2 class="panel-title">🎯 Agentes del Frontend</h2>
          <div class="panel-actions">
            <button @click="loadFrontendAgents" class="action-btn refresh">
              🔄 Actualizar
            </button>
          </div>
        </div>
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
      <div class="panel backend-panel">
        <div class="panel-header">
          <h2 class="panel-title">⚙️ Agentes del Backend</h2>
          <div class="panel-actions">
            <button @click="loadBackendAgents" class="action-btn refresh">
              🔄 Actualizar
            </button>
          </div>
        </div>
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
      <div v-if="lastActionLog" class="panel activity-panel">
        <div class="panel-header">
          <h2 class="panel-title">📋 Última Acción Ejecutada</h2>
        </div>
        <div class="activity-details">
          <div class="activity-item">
            <span class="activity-label">🤖 Agente:</span>
            <span class="activity-value"
              >{{ lastActionLog.agente }} ({{ lastActionLog.tipo }})</span
            >
          </div>
          <div class="activity-item">
            <span class="activity-label">⚡ Acción:</span>
            <span class="activity-value">{{ lastActionLog.accion }}</span>
          </div>
          <div class="activity-item">
            <span class="activity-label">📊 Resultado:</span>
            <span class="activity-value">{{
              JSON.stringify(lastActionLog.resultado)
            }}</span>
          </div>
          <div class="activity-item">
            <span class="activity-label">🏷️ Nivel:</span>
            <span class="activity-value">{{ lastActionLog.nivel }}</span>
          </div>
          <div class="activity-item">
            <span class="activity-label">📅 Fecha:</span>
            <span class="activity-value">{{
              new Date(lastActionLog.timestamp).toLocaleString()
            }}</span>
          </div>
        </div>
      </div>

      <!-- Controles Globales -->
      <div class="panel controls-panel">
        <div class="panel-header">
          <h2 class="panel-title">⚡ Controles Globales</h2>
        </div>
        <div class="controls-grid">
          <button @click="refreshAllAgents" class="control-btn primary">
            🔄 Actualizar Todos
          </button>
          <router-link to="/agent-logs" class="control-btn secondary">
            📋 Ver Historial de Logs
          </router-link>
          <!-- Futura implementación de conexión en tiempo real -->
          <button class="control-btn disabled" disabled>
            🔗 Tiempo Real (Futuro)
          </button>
        </div>
      </div>
    </template>

    <!-- Mensaje de acceso denegado para usuarios sin permisos -->
    <template v-else>
      <div class="unauthorized-container">
        <div class="unauthorized-card">
          <div class="unauthorized-icon">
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
          <h2 class="unauthorized-title">🔒 Acceso Denegado</h2>
          <p class="unauthorized-message">
            Este panel requiere permisos de administrador para su acceso.
          </p>
          <div class="unauthorized-actions">
            <button @click="goHome" class="action-btn primary">
              🏠 Ir al Inicio
            </button>
            <button @click="goLogin" class="action-btn secondary">
              🔑 Cambiar Usuario
            </button>
          </div>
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
/* Estilos modernos del dashboard - Glassmorphism */
.agent-dashboard {
  padding: 20px;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  min-height: 100vh;
  color: #e0e0e0;
}

.dashboard-header {
  text-align: center;
  margin-bottom: 30px;
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(15px);
  border-radius: 15px;
  padding: 25px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.header-content {
  margin-bottom: 20px;
}

.dashboard-title {
  font-size: 2.5rem;
  margin-bottom: 10px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  background: linear-gradient(45deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.dashboard-subtitle {
  font-size: 1.2rem;
  opacity: 0.9;
  margin-bottom: 20px;
}

.header-actions {
  display: flex;
  justify-content: center;
  gap: 15px;
  flex-wrap: wrap;
}

.refresh-btn,
.logs-btn {
  background: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  padding: 12px 24px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  transition: all 0.3s;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.refresh-btn:hover,
.logs-btn:hover {
  background: rgba(255, 255, 255, 0.25);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
}

.panel {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(15px);
  border-radius: 15px;
  padding: 20px;
  margin-bottom: 20px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  transition: transform 0.3s;
}

.panel:hover {
  transform: translateY(-2px);
}

.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  padding-bottom: 15px;
}

.panel-title {
  margin: 0;
  font-size: 1.4rem;
  color: #ffeb3b;
  display: flex;
  align-items: center;
  gap: 10px;
}

.panel-actions {
  display: flex;
  gap: 10px;
}

.action-btn {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  padding: 8px 15px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.3s;
}

.action-btn:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: translateY(-1px);
}

.action-btn.refresh {
  background: rgba(33, 150, 243, 0.2);
  color: #2196f3;
  border-color: rgba(33, 150, 243, 0.3);
}

.action-btn.refresh:hover {
  background: rgba(33, 150, 243, 0.3);
}

/* Estilos para tablas */
table {
  width: 100%;
  border-collapse: collapse;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
  overflow: hidden;
}

thead th {
  background: rgba(255, 255, 255, 0.1);
  padding: 15px;
  text-align: left;
  font-weight: 600;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  color: #e0e0e0;
}

tbody td {
  padding: 15px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  color: #e0e0e0;
}

tbody tr:hover {
  background: rgba(255, 255, 255, 0.05);
}

/* Estilos para botones de acción en tablas */
tbody .bg-blue-500 {
  background: rgba(33, 150, 243, 0.2) !important;
  color: #2196f3 !important;
  border: 1px solid rgba(33, 150, 243, 0.3);
  padding: 6px 12px !important;
  border-radius: 6px;
  font-size: 0.8rem;
  transition: all 0.3s;
}

tbody .bg-blue-500:hover {
  background: rgba(33, 150, 243, 0.3) !important;
  transform: translateY(-1px);
}

/* Estilos para estados */
.text-green-600 {
  color: #4caf50 !important;
  background: rgba(76, 175, 80, 0.1);
  padding: 2px 8px;
  border-radius: 4px;
  font-weight: 500;
}

.text-red-600 {
  color: #f44336 !important;
  background: rgba(244, 67, 54, 0.1);
  padding: 2px 8px;
  border-radius: 4px;
  font-weight: 500;
}

.text-yellow-600 {
  color: #ff9800 !important;
  background: rgba(255, 152, 0, 0.1);
  padding: 2px 8px;
  border-radius: 4px;
  font-weight: 500;
}

/* Panel de actividad */
.activity-details {
  display: grid;
  gap: 15px;
}

.activity-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.activity-item:last-child {
  border-bottom: none;
}

.activity-label {
  font-weight: 500;
  color: #ffeb3b;
  min-width: 120px;
}

.activity-value {
  font-family: monospace;
  background: rgba(0, 0, 0, 0.1);
  padding: 4px 8px;
  border-radius: 4px;
  color: #e0e0e0;
  flex: 1;
  margin-left: 15px;
}

/* Panel de controles */
.controls-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 15px;
}

.control-btn {
  padding: 15px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  transition: all 0.3s;
  text-decoration: none;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.control-btn.primary {
  background: linear-gradient(45deg, #667eea, #764ba2);
  color: white;
}

.control-btn.primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);
}

.control-btn.secondary {
  background: rgba(255, 255, 255, 0.1);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.control-btn.secondary:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

.control-btn.disabled {
  background: rgba(255, 255, 255, 0.05);
  color: rgba(255, 255, 255, 0.4);
  cursor: not-allowed;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.control-btn.disabled:hover {
  transform: none;
  background: rgba(255, 255, 255, 0.05);
}

/* Responsive design */
@media (max-width: 768px) {
  .agent-dashboard {
    padding: 15px;
  }

  .dashboard-title {
    font-size: 2rem;
  }

  .dashboard-subtitle {
    font-size: 1rem;
  }

  .header-actions {
    flex-direction: column;
    align-items: center;
  }

  .panel-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }

  .controls-grid {
    grid-template-columns: 1fr;
  }

  table {
    font-size: 0.9rem;
  }

  th,
  td {
    padding: 10px 8px;
  }
}

/* Animaciones */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.panel {
  animation: fadeIn 0.5s ease-out;
}

.panel:nth-child(1) {
  animation-delay: 0.1s;
}

.panel:nth-child(2) {
  animation-delay: 0.2s;
}

.panel:nth-child(3) {
  animation-delay: 0.3s;
}

.panel:nth-child(4) {
  animation-delay: 0.4s;
}

/* Estilos para el mensaje de acceso denegado */
.unauthorized-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 20px;
}

.unauthorized-card {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(15px);
  border-radius: 15px;
  padding: 40px;
  text-align: center;
  border: 1px solid rgba(255, 255, 255, 0.15);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  max-width: 500px;
  width: 100%;
}

.unauthorized-icon {
  margin-bottom: 20px;
}

.unauthorized-title {
  font-size: 2rem;
  margin-bottom: 15px;
  color: #ffeb3b;
}

.unauthorized-message {
  font-size: 1.1rem;
  margin-bottom: 25px;
  opacity: 0.9;
  line-height: 1.6;
}

.unauthorized-actions {
  display: flex;
  gap: 15px;
  justify-content: center;
  flex-wrap: wrap;
}

.action-btn {
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  transition: all 0.3s;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.action-btn.primary {
  background: linear-gradient(45deg, #667eea, #764ba2);
  color: white;
}

.action-btn.primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);
}

.action-btn.secondary {
  background: rgba(255, 255, 255, 0.1);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.action-btn.secondary:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

@media (max-width: 768px) {
  .unauthorized-card {
    padding: 30px 20px;
  }

  .unauthorized-title {
    font-size: 1.5rem;
  }

  .unauthorized-actions {
    flex-direction: column;
  }

  .action-btn {
    width: 100%;
    justify-content: center;
  }
}
</style>
