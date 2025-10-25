<template>
  <div class="min-h-screen p-8 bg-gray-50">
    <!-- Protección visual basada en roles -->
    <template v-if="hasPermission('admin')">
      <h1 class="text-4xl font-extrabold text-gray-900 mb-8 text-center">
        Historial de Actividad de Agentes
      </h1>

      <!-- Filtros -->
      <div class="bg-white rounded-2xl shadow-lg p-6 mb-8">
        <h2 class="text-2xl font-bold text-gray-800 mb-4">Filtros</h2>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">
              Tipo
            </label>
            <select
              v-model="filterType"
              class="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            >
              <option value="">Todos</option>
              <option value="frontend">Frontend</option>
              <option value="backend">Backend</option>
              <option value="global">Global</option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">
              Nivel
            </label>
            <select
              v-model="filterLevel"
              class="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            >
              <option value="">Todos</option>
              <option value="info">Info</option>
              <option value="warning">Warning</option>
              <option value="error">Error</option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">
              Fecha Desde
            </label>
            <input
              v-model="filterDateFrom"
              type="datetime-local"
              class="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">
              Fecha Hasta
            </label>
            <input
              v-model="filterDateTo"
              type="datetime-local"
              class="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            />
          </div>
        </div>
        <div class="mt-4 flex gap-2">
          <button
            @click="applyFilters"
            class="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-lg transition"
          >
            Aplicar Filtros
          </button>
          <button
            @click="clearFilters"
            class="bg-gray-500 hover:bg-gray-600 text-white font-semibold py-2 px-4 rounded-lg transition"
          >
            Limpiar Filtros
          </button>
        </div>
      </div>

      <!-- Tabla de Logs -->
      <div class="bg-white rounded-2xl shadow-lg p-6 mb-8">
        <div class="flex justify-between items-center mb-4">
          <h2 class="text-2xl font-bold text-gray-800">
            Registros de Actividad
          </h2>
          <div class="flex gap-2">
            <button
              @click="goToDashboard"
              class="bg-purple-600 hover:bg-purple-700 text-white font-semibold py-2 px-4 rounded-lg transition"
            >
              Ver Panel de Agentes
            </button>
            <button
              @click="exportToCSV"
              class="bg-green-600 hover:bg-green-700 text-white font-semibold py-2 px-4 rounded-lg transition"
            >
              Exportar CSV
            </button>
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="min-w-full bg-white">
            <thead>
              <tr>
                <th
                  class="py-3 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Fecha
                </th>
                <th
                  class="py-3 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Agente
                </th>
                <th
                  class="py-3 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Acción
                </th>
                <th
                  class="py-3 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Resultado
                </th>
                <th
                  class="py-3 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Tipo
                </th>
                <th
                  class="py-3 px-4 border-b text-left text-sm font-semibold text-gray-600"
                >
                  Nivel
                </th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="log in filteredLogs" :key="log.id">
                <td class="py-3 px-4 border-b text-sm text-gray-700">
                  {{ new Date(log.timestamp).toLocaleString() }}
                </td>
                <td class="py-3 px-4 border-b text-sm text-gray-700">
                  {{ log.agente }}
                </td>
                <td class="py-3 px-4 border-b text-sm text-gray-700">
                  {{ log.accion }}
                </td>
                <td
                  class="py-3 px-4 border-b text-sm text-gray-700 max-w-xs truncate"
                >
                  {{
                    typeof log.resultado === "string"
                      ? log.resultado
                      : JSON.stringify(log.resultado)
                  }}
                </td>
                <td class="py-3 px-4 border-b text-sm text-gray-700">
                  <span
                    :class="{
                      'bg-blue-100 text-blue-800': log.tipo === 'frontend',
                      'bg-green-100 text-green-800': log.tipo === 'backend',
                      'bg-purple-100 text-purple-800': log.tipo === 'global',
                    }"
                    class="px-2 py-1 rounded-full text-xs font-medium"
                  >
                    {{ log.tipo }}
                  </span>
                </td>
                <td class="py-3 px-4 border-b text-sm text-gray-700">
                  <span
                    :class="{
                      'text-green-600 font-medium': log.nivel === 'info',
                      'text-yellow-600 font-medium': log.nivel === 'warning',
                      'text-red-600 font-medium': log.nivel === 'error',
                    }"
                  >
                    {{ log.nivel }}
                  </span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        <div
          v-if="filteredLogs.length === 0"
          class="text-center py-8 text-gray-500"
        >
          No hay registros que coincidan con los filtros aplicados.
        </div>
      </div>

      <!-- Estadísticas -->
      <div class="bg-white rounded-2xl shadow-lg p-6">
        <h2 class="text-2xl font-bold text-gray-800 mb-4">Estadísticas</h2>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div class="text-center p-4 bg-blue-50 rounded-lg">
            <div class="text-2xl font-bold text-blue-600">
              {{ stats.total }}
            </div>
            <div class="text-sm text-blue-800">Total de Registros</div>
          </div>
          <div class="text-center p-4 bg-green-50 rounded-lg">
            <div class="text-2xl font-bold text-green-600">
              {{ stats.info }}
            </div>
            <div class="text-sm text-green-800">Nivel Info</div>
          </div>
          <div class="text-center p-4 bg-yellow-50 rounded-lg">
            <div class="text-2xl font-bold text-yellow-600">
              {{ stats.warning }}
            </div>
            <div class="text-sm text-yellow-800">Nivel Warning</div>
          </div>
          <div class="text-center p-4 bg-red-50 rounded-lg">
            <div class="text-2xl font-bold text-red-600">{{ stats.error }}</div>
            <div class="text-sm text-red-800">Nivel Error</div>
          </div>
        </div>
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
import { ref, computed, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useAgentLogService } from "../services/agentLogService";
import { useAuthService } from "../services/authService";

// Estados de filtros
const filterType = ref("");
const filterLevel = ref("");
const filterDateFrom = ref("");
const filterDateTo = ref("");

// Obtener logs del servicio
const { logs } = useAgentLogService();

// Logs filtrados
const filteredLogs = computed(() => {
  let filtered = logs.value;

  // Filtrar por tipo
  if (filterType.value) {
    filtered = filtered.filter((log) => log.tipo === filterType.value);
  }

  // Filtrar por nivel
  if (filterLevel.value) {
    filtered = filtered.filter((log) => log.nivel === filterLevel.value);
  }

  // Filtrar por fecha desde
  if (filterDateFrom.value) {
    const fromDate = new Date(filterDateFrom.value);
    filtered = filtered.filter((log) => new Date(log.timestamp) >= fromDate);
  }

  // Filtrar por fecha hasta
  if (filterDateTo.value) {
    const toDate = new Date(filterDateTo.value);
    filtered = filtered.filter((log) => new Date(log.timestamp) <= toDate);
  }

  // Ordenar por fecha descendente (más reciente primero)
  return filtered.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
});

// Estadísticas
const stats = computed(() => {
  const total = filteredLogs.value.length;
  const info = filteredLogs.value.filter((log) => log.nivel === "info").length;
  const warning = filteredLogs.value.filter(
    (log) => log.nivel === "warning"
  ).length;
  const error = filteredLogs.value.filter(
    (log) => log.nivel === "error"
  ).length;

  return { total, info, warning, error };
});

// Aplicar filtros
const applyFilters = () => {
  // Los filtros se aplican automáticamente a través de computed
  console.log("Filtros aplicados:", {
    type: filterType.value,
    level: filterLevel.value,
    dateFrom: filterDateFrom.value,
    dateTo: filterDateTo.value,
  });
};

// Limpiar filtros
const clearFilters = () => {
  filterType.value = "";
  filterLevel.value = "";
  filterDateFrom.value = "";
  filterDateTo.value = "";
};

// Exportar a CSV
const exportToCSV = () => {
  if (filteredLogs.value.length === 0) {
    alert("No hay datos para exportar.");
    return;
  }

  const headers = ["Fecha", "Agente", "Acción", "Resultado", "Tipo", "Nivel"];
  const csvContent = [
    headers.join(","),
    ...filteredLogs.value.map((log) =>
      [
        new Date(log.timestamp).toLocaleString(),
        log.agente,
        log.accion,
        typeof log.resultado === "string"
          ? log.resultado
          : JSON.stringify(log.resultado),
        log.tipo,
        log.nivel,
      ].join(",")
    ),
  ].join("\n");

  const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
  const link = document.createElement("a");
  const url = URL.createObjectURL(blob);
  link.setAttribute("href", url);
  link.setAttribute(
    "download",
    `agent-logs-${new Date().toISOString().split("T")[0]}.csv`
  );
  link.style.visibility = "hidden";
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
};

onMounted(() => {
  console.log("AgentLogs.vue montado. Logs actuales:", logs.value.length);
});

// Servicios
const router = useRouter();
const { hasPermission } = useAuthService();

// Ir al panel de agentes
const goToDashboard = () => {
  router.push("/agents");
};

// Ir al inicio
const goHome = () => {
  router.push("/");
};

// Ir al login para cambiar de usuario/rol
const goLogin = () => {
  router.push("/login");
};
</script>

<style scoped>
/* Estilos específicos para el panel de logs */
table {
  width: 100%;
  border-collapse: collapse;
}
th,
td {
  text-align: left;
  padding: 12px;
}
thead th {
  background-color: #f3f4f6; /* gray-100 */
  position: sticky;
  top: 0;
}
tbody tr:hover {
  background-color: #f9fafb; /* gray-50 */
}
</style>
