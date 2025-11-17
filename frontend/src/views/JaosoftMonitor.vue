<template>
  <div class="monitor-dashboard">
    <!-- Header del Dashboard -->
    <div class="monitor-header">
      <div class="header-content">
        <h1 class="monitor-title">📊 Dashboard de Monitoreo Predictivo</h1>
        <p class="monitor-subtitle">
          Sistema de Observabilidad - Métricas en Tiempo Real
        </p>
      </div>
      <div class="header-controls">
        <button
          @click="refreshAllMetrics"
          class="control-btn refresh"
          :disabled="loading"
        >
          <svg
            v-if="loading"
            class="animate-spin -ml-1 mr-3 h-5 w-5"
            xmlns="http://www.w3.org/2000/svg"
            fill="none"
            viewBox="0 0 24 24"
          >
            <circle
              class="opacity-25"
              cx="12"
              cy="12"
              r="10"
              stroke="currentColor"
              stroke-width="4"
            ></circle>
            <path
              class="opacity-75"
              fill="currentColor"
              d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
            ></path>
          </svg>
          {{ loading ? "Actualizando..." : "🔄 Actualizar Todo" }}
        </button>
        <select
          v-model="timeRange"
          @change="updateTimeRange"
          class="time-range-select"
        >
          <option value="1h">Última Hora</option>
          <option value="24h">Últimas 24h</option>
          <option value="7d">Última Semana</option>
          <option value="30d">Último Mes</option>
        </select>
      </div>
    </div>

    <!-- Estado del Sistema -->
    <div class="system-status">
      <div class="status-grid">
        <div class="status-card" :class="systemHealth.status">
          <div class="status-icon">
            {{
              systemHealth.status === "healthy"
                ? "✅"
                : systemHealth.status === "warning"
                ? "⚠️"
                : "❌"
            }}
          </div>
          <div class="status-info">
            <h3>{{ systemHealth.title }}</h3>
            <p>{{ systemHealth.message }}</p>
          </div>
        </div>

        <div class="status-card">
          <div class="status-icon">📡</div>
          <div class="status-info">
            <h3>{{ systemHealth.apiLatency }}ms</h3>
            <p>Latencia Promedio API</p>
          </div>
        </div>

        <div class="status-card">
          <div class="status-icon">🖥️</div>
          <div class="status-info">
            <h3>{{ systemHealth.cpuUsage }}%</h3>
            <p>Uso de CPU</p>
          </div>
        </div>

        <div class="status-card">
          <div class="status-icon">💾</div>
          <div class="status-info">
            <h3>{{ systemHealth.memoryUsage }}%</h3>
            <p>Uso de Memoria</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Gráficos de Métricas -->
    <div class="metrics-charts">
      <!-- Gráfico de Tiempos de Respuesta -->
      <div class="chart-container">
        <div class="chart-header">
          <h3>📈 Tiempos de Respuesta de Endpoints</h3>
          <div class="chart-controls">
            <button
              @click="toggleAutoRefresh"
              :class="{ active: autoRefresh }"
              class="auto-refresh-btn"
            >
              {{ autoRefresh ? "⏸️ Pausar" : "▶️ Auto-refresh" }}
            </button>
          </div>
        </div>
        <div class="chart-wrapper">
          <Line :data="responseTimeChartData" :options="chartOptions" />
        </div>
      </div>

      <!-- Gráfico de Uso de Recursos -->
      <div class="chart-container">
        <div class="chart-header">
          <h3>🖥️ Uso de Recursos del Sistema</h3>
        </div>
        <div class="chart-wrapper">
          <Line :data="systemResourcesChartData" :options="chartOptions" />
        </div>
      </div>

      <!-- Gráfico de Estado de Servicios -->
      <div class="chart-container">
        <div class="chart-header">
          <h3>🔗 Estado de Servicios</h3>
        </div>
        <div class="chart-wrapper">
          <Doughnut
            :data="servicesStatusChartData"
            :options="doughnutOptions"
          />
        </div>
      </div>

      <!-- Histórico de Auditorías -->
      <div class="chart-container">
        <div class="chart-header">
          <h3>📊 Evolución de Calidad de Código</h3>
        </div>
        <div class="chart-wrapper">
          <Bar :data="qualityEvolutionChartData" :options="chartOptions" />
        </div>
      </div>
    </div>

    <!-- Métricas Detalladas -->
    <div class="detailed-metrics">
      <!-- Tabla de Endpoints -->
      <div class="metrics-section">
        <div class="section-header">
          <h3>🔗 Endpoints Monitorizados</h3>
          <button @click="testAllEndpoints" class="test-btn">
            🧪 Probar Todos
          </button>
        </div>
        <div class="table-container">
          <table class="metrics-table">
            <thead>
              <tr>
                <th>Endpoint</th>
                <th>Estado</th>
                <th>Tiempo de Respuesta</th>
                <th>Última Verificación</th>
                <th>Acciones</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="endpoint in endpointsMetrics" :key="endpoint.url">
                <td class="endpoint-cell">
                  <code>{{ endpoint.url }}</code>
                </td>
                <td>
                  <span :class="['status-badge', endpoint.status]">
                    {{
                      endpoint.status === "success"
                        ? "✅ Operativo"
                        : "❌ Error"
                    }}
                  </span>
                </td>
                <td>
                  <span
                    class="response-time"
                    :class="getResponseTimeClass(endpoint.responseTime)"
                  >
                    {{ endpoint.responseTime }}ms
                  </span>
                </td>
                <td>{{ formatTime(endpoint.lastCheck) }}</td>
                <td>
                  <button
                    @click="testEndpoint(endpoint.url)"
                    class="action-btn test"
                  >
                    🔍 Probar
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Alertas de Rendimiento -->
      <div class="metrics-section">
        <div class="section-header">
          <h3>🚨 Alertas de Rendimiento</h3>
          <button @click="clearAlerts" class="clear-btn">🗑️ Limpiar</button>
        </div>
        <div class="alerts-container">
          <div v-if="performanceAlerts.length === 0" class="no-alerts">
            <div class="success-icon">✅</div>
            <h4>Sistema Operando Normalmente</h4>
            <p>No se detectaron problemas de rendimiento</p>
          </div>
          <div v-else class="alerts-list">
            <div
              v-for="alert in performanceAlerts"
              :key="alert.id"
              :class="['alert-item', alert.severity]"
            >
              <div class="alert-icon">
                {{ alert.severity === "high" ? "🚨" : "⚠️" }}
              </div>
              <div class="alert-content">
                <h4>{{ alert.title }}</h4>
                <p>{{ alert.message }}</p>
                <small>{{ formatTime(alert.timestamp) }}</small>
              </div>
              <button @click="dismissAlert(alert.id)" class="dismiss-btn">
                ✕
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Controles de Monitoreo -->
    <div class="monitoring-controls">
      <div class="controls-section">
        <h3>⚙️ Configuración de Monitoreo</h3>
        <div class="controls-grid">
          <div class="control-group">
            <label>Intervalo de Actualización:</label>
            <select v-model="updateInterval" @change="changeUpdateInterval">
              <option value="5">5 segundos</option>
              <option value="10">10 segundos</option>
              <option value="30">30 segundos</option>
              <option value="60">1 minuto</option>
            </select>
          </div>

          <div class="control-group">
            <label>Umbral de Alerta CPU:</label>
            <input
              v-model.number="cpuThreshold"
              type="number"
              min="50"
              max="95"
            />%
          </div>

          <div class="control-group">
            <label>Umbral de Alerta Memoria:</label>
            <input
              v-model.number="memoryThreshold"
              type="number"
              min="70"
              max="95"
            />%
          </div>

          <div class="control-group">
            <label>Umbral de Latencia:</label>
            <input
              v-model.number="latencyThreshold"
              type="number"
              min="100"
              max="2000"
            />ms
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, computed, watch } from "vue";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from "chart.js";
import { Line, Bar, Doughnut } from "vue-chartjs";

// Registrar componentes de Chart.js
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

// Estados reactivos
const loading = ref(false);
const autoRefresh = ref(true);
const updateInterval = ref(10);
const timeRange = ref("24h");

// Métricas del sistema
const systemHealth = ref({
  status: "healthy",
  title: "Sistema Saludable",
  message: "Todos los servicios operando normalmente",
  apiLatency: "45",
  cpuUsage: "23",
  memoryUsage: "67",
});

// Métricas de endpoints
const endpointsMetrics = ref([
  {
    url: "http://localhost:8000/ping",
    status: "success",
    responseTime: 15,
    lastCheck: new Date(),
  },
  {
    url: "http://localhost:8000/api/generate/jaosoft/users",
    status: "success",
    responseTime: 85,
    lastCheck: new Date(),
  },
  {
    url: "http://localhost:8000/jaosoft/environment-status",
    status: "success",
    responseTime: 45,
    lastCheck: new Date(),
  },
]);

// Alertas de rendimiento
const performanceAlerts = ref([
  {
    id: 1,
    title: "CPU Elevada",
    message: "Uso de CPU por encima del 70% durante 5 minutos",
    severity: "warning",
    timestamp: new Date(),
  },
]);

// Configuración de umbrales
const cpuThreshold = ref(70);
const memoryThreshold = ref(80);
const latencyThreshold = ref(500);

// Datos para gráficos
const responseTimeChartData = ref({
  labels: ["00:00", "04:00", "08:00", "12:00", "16:00", "20:00"],
  datasets: [
    {
      label: "/ping",
      data: [12, 15, 18, 14, 16, 15],
      borderColor: "rgb(59, 130, 246)",
      backgroundColor: "rgba(59, 130, 246, 0.1)",
      tension: 0.4,
    },
    {
      label: "/api/generate/*",
      data: [45, 52, 48, 55, 49, 47],
      borderColor: "rgb(16, 185, 129)",
      backgroundColor: "rgba(16, 185, 129, 0.1)",
      tension: 0.4,
    },
  ],
});

const systemResourcesChartData = ref({
  labels: ["00:00", "04:00", "08:00", "12:00", "16:00", "20:00"],
  datasets: [
    {
      label: "CPU (%)",
      data: [23, 45, 32, 67, 43, 38],
      borderColor: "rgb(245, 101, 101)",
      backgroundColor: "rgba(245, 101, 101, 0.1)",
      tension: 0.4,
    },
    {
      label: "Memoria (%)",
      data: [45, 52, 48, 71, 58, 63],
      borderColor: "rgb(139, 92, 246)",
      backgroundColor: "rgba(139, 92, 246, 0.1)",
      tension: 0.4,
    },
  ],
});

const servicesStatusChartData = ref({
  labels: ["Operativos", "Con Problemas", "Caídos"],
  datasets: [
    {
      data: [8, 1, 0],
      backgroundColor: [
        "rgb(16, 185, 129)",
        "rgb(245, 158, 11)",
        "rgb(239, 68, 68)",
      ],
      borderWidth: 0,
    },
  ],
});

const qualityEvolutionChartData = ref({
  labels: ["Ene", "Feb", "Mar", "Abr", "May", "Jun"],
  datasets: [
    {
      label: "Puntuación de Calidad",
      data: [85, 88, 92, 95, 98, 100],
      backgroundColor: "rgba(59, 130, 246, 0.1)",
      borderColor: "rgb(59, 130, 246)",
      borderWidth: 2,
      fill: true,
    },
  ],
});

// Opciones de gráficos
const chartOptions = ref({
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: "top",
      labels: {
        color: "#e0e0e0",
      },
    },
    title: {
      display: false,
    },
  },
  scales: {
    x: {
      ticks: {
        color: "#e0e0e0",
      },
      grid: {
        color: "rgba(255, 255, 255, 0.1)",
      },
    },
    y: {
      ticks: {
        color: "#e0e0e0",
      },
      grid: {
        color: "rgba(255, 255, 255, 0.1)",
      },
    },
  },
});

const doughnutOptions = ref({
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: "bottom",
      labels: {
        color: "#e0e0e0",
      },
    },
  },
});

// Variables para auto-refresh
let refreshInterval = null;

// Propiedades computadas
const getResponseTimeClass = (responseTime) => {
  if (responseTime > latencyThreshold.value) return "high-latency";
  if (responseTime > latencyThreshold.value * 0.7) return "medium-latency";
  return "low-latency";
};

// Métodos
const refreshAllMetrics = async () => {
  loading.value = true;
  try {
    await Promise.all([
      fetchSystemMetrics(),
      fetchEndpointsMetrics(),
      fetchQualityMetrics(),
      checkPerformanceAlerts(),
    ]);
  } catch (error) {
    console.error("Error actualizando métricas:", error);
  } finally {
    loading.value = false;
  }
};

const fetchSystemMetrics = async () => {
  try {
    // Simular obtención de métricas del sistema
    systemHealth.value = {
      status: "healthy",
      title: "Sistema Saludable",
      message: "Todos los servicios operando normalmente",
      apiLatency: "45",
      cpuUsage: "23",
      memoryUsage: "67",
    };
  } catch (error) {
    console.error("Error obteniendo métricas del sistema:", error);
  }
};

const fetchEndpointsMetrics = async () => {
  try {
    // Simular testing de endpoints
    endpointsMetrics.value = [
      {
        url: "http://localhost:8000/ping",
        status: "success",
        responseTime: Math.floor(Math.random() * 20) + 10,
        lastCheck: new Date(),
      },
      {
        url: "http://localhost:8000/api/generate/jaosoft/users",
        status: "success",
        responseTime: Math.floor(Math.random() * 50) + 60,
        lastCheck: new Date(),
      },
      {
        url: "http://localhost:8000/jaosoft/environment-status",
        status: "success",
        responseTime: Math.floor(Math.random() * 30) + 30,
        lastCheck: new Date(),
      },
    ];
  } catch (error) {
    console.error("Error obteniendo métricas de endpoints:", error);
  }
};

const fetchQualityMetrics = async () => {
  try {
    // Obtener datos de calidad desde Supabase
    const response = await fetch(
      "http://localhost:8000/jaosoft/quality-audit/history?limit=10"
    );
    if (response.ok) {
      const data = await response.json();
      if (data.audits && data.audits.length > 0) {
        const audits = data.audits.slice(0, 6).reverse();
        qualityEvolutionChartData.value.labels = audits.map((audit) =>
          new Date(audit.created_at).toLocaleDateString("es-ES", {
            month: "short",
          })
        );
        qualityEvolutionChartData.value.datasets[0].data = audits.map(
          (audit) => audit.score
        );
      }
    }
  } catch (error) {
    console.error("Error obteniendo métricas de calidad:", error);
  }
};

const testEndpoint = async (endpointUrl) => {
  try {
    const startTime = performance.now();
    const response = await fetch(endpointUrl);
    const responseTime = Math.round(performance.now() - startTime);

    // Actualizar endpoint en la lista
    const endpoint = endpointsMetrics.value.find((e) => e.url === endpointUrl);
    if (endpoint) {
      endpoint.status = response.ok ? "success" : "error";
      endpoint.responseTime = responseTime;
      endpoint.lastCheck = new Date();
    }

    // Verificar si necesita generar alerta
    checkPerformanceAlerts();
  } catch (error) {
    console.error("Error probando endpoint:", error);
    const endpoint = endpointsMetrics.value.find((e) => e.url === endpointUrl);
    if (endpoint) {
      endpoint.status = "error";
      endpoint.lastCheck = new Date();
    }
  }
};

const testAllEndpoints = async () => {
  loading.value = true;
  try {
    await Promise.all(
      endpointsMetrics.value.map((endpoint) => testEndpoint(endpoint.url))
    );
  } catch (error) {
    console.error("Error probando endpoints:", error);
  } finally {
    loading.value = false;
  }
};

const checkPerformanceAlerts = () => {
  const alerts = [];

  // Verificar CPU
  const cpuUsage = parseFloat(systemHealth.value.cpuUsage);
  if (cpuUsage > cpuThreshold.value) {
    alerts.push({
      id: Date.now(),
      title: "CPU Elevada",
      message: `Uso de CPU: ${cpuUsage}% (umbral: ${cpuThreshold.value}%)`,
      severity: cpuUsage > 90 ? "high" : "warning",
      timestamp: new Date(),
    });
  }

  // Verificar memoria
  const memoryUsage = parseFloat(systemHealth.value.memoryUsage);
  if (memoryUsage > memoryThreshold.value) {
    alerts.push({
      id: Date.now() + 1,
      title: "Memoria Elevada",
      message: `Uso de memoria: ${memoryUsage}% (umbral: ${memoryThreshold.value}%)`,
      severity: memoryUsage > 90 ? "high" : "warning",
      timestamp: new Date(),
    });
  }

  // Verificar latencia promedio
  const avgLatency =
    endpointsMetrics.value.reduce(
      (sum, endpoint) => sum + endpoint.responseTime,
      0
    ) / endpointsMetrics.value.length;
  if (avgLatency > latencyThreshold.value) {
    alerts.push({
      id: Date.now() + 2,
      title: "Latencia Alta",
      message: `Latencia promedio: ${Math.round(avgLatency)}ms (umbral: ${
        latencyThreshold.value
      }ms)`,
      severity: avgLatency > 1000 ? "high" : "warning",
      timestamp: new Date(),
    });
  }

  performanceAlerts.value = alerts;
};

const toggleAutoRefresh = () => {
  autoRefresh.value = !autoRefresh.value;

  if (autoRefresh.value) {
    startAutoRefresh();
  } else {
    stopAutoRefresh();
  }
};

const startAutoRefresh = () => {
  if (refreshInterval) {
    clearInterval(refreshInterval);
  }

  refreshInterval = setInterval(() => {
    if (autoRefresh.value) {
      refreshAllMetrics();
    }
  }, updateInterval.value * 1000);
};

const stopAutoRefresh = () => {
  if (refreshInterval) {
    clearInterval(refreshInterval);
    refreshInterval = null;
  }
};

const changeUpdateInterval = () => {
  if (autoRefresh.value) {
    stopAutoRefresh();
    startAutoRefresh();
  }
};

const updateTimeRange = () => {
  // Actualizar datos según el rango de tiempo seleccionado
  fetchQualityMetrics();
};

const clearAlerts = () => {
  performanceAlerts.value = [];
};

const dismissAlert = (alertId) => {
  const index = performanceAlerts.value.findIndex(
    (alert) => alert.id === alertId
  );
  if (index > -1) {
    performanceAlerts.value.splice(index, 1);
  }
};

const formatTime = (date) => {
  return new Date(date).toLocaleTimeString("es-ES", {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  });
};

// Lifecycle hooks
onMounted(() => {
  refreshAllMetrics();
  startAutoRefresh();
});

onUnmounted(() => {
  stopAutoRefresh();
});

// Watcher para cambios en umbrales
watch([cpuThreshold, memoryThreshold, latencyThreshold], () => {
  checkPerformanceAlerts();
});
</script>

<style scoped>
.monitor-dashboard {
  padding: 20px;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  min-height: 100vh;
  color: #e0e0e0;
}

.monitor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(15px);
  border-radius: 15px;
  padding: 25px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.header-content {
  flex: 1;
}

.monitor-title {
  font-size: 2.5rem;
  margin-bottom: 10px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  background: linear-gradient(45deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.monitor-subtitle {
  font-size: 1.2rem;
  opacity: 0.9;
  margin: 0;
}

.header-controls {
  display: flex;
  gap: 15px;
  align-items: center;
}

.control-btn {
  background: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  padding: 12px 20px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  gap: 8px;
}

.control-btn:hover {
  background: rgba(255, 255, 255, 0.25);
  transform: translateY(-2px);
}

.control-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.time-range-select {
  padding: 8px 12px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  font-size: 0.9rem;
}

.system-status {
  margin-bottom: 30px;
}

.status-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.status-card {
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

.status-card:hover {
  transform: translateY(-2px);
}

.status-card.healthy {
  border-left: 4px solid #4caf50;
}

.status-card.warning {
  border-left: 4px solid #ff9800;
}

.status-card.error {
  border-left: 4px solid #f44336;
}

.status-icon {
  font-size: 2.5rem;
  min-width: 50px;
  text-align: center;
}

.status-info h3 {
  font-size: 1.8rem;
  margin: 0 0 5px 0;
  font-weight: bold;
}

.status-info p {
  margin: 0;
  opacity: 0.8;
  font-size: 0.9rem;
}

.metrics-charts {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 30px;
  margin-bottom: 40px;
}

.chart-container {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(15px);
  border-radius: 15px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  padding-bottom: 15px;
}

.chart-header h3 {
  margin: 0;
  color: #ffeb3b;
  font-size: 1.2rem;
}

.chart-controls {
  display: flex;
  gap: 10px;
}

.auto-refresh-btn {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  padding: 8px 12px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.3s;
}

.auto-refresh-btn.active {
  background: rgba(76, 175, 80, 0.2);
  border-color: rgba(76, 175, 80, 0.3);
  color: #4caf50;
}

.chart-wrapper {
  height: 300px;
  position: relative;
}

.detailed-metrics {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 30px;
  margin-bottom: 40px;
}

.metrics-section {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(15px);
  border-radius: 15px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.15);
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  padding-bottom: 15px;
}

.section-header h3 {
  margin: 0;
  color: #ffeb3b;
}

.test-btn,
.clear-btn {
  background: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  padding: 8px 15px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.3s;
}

.test-btn:hover,
.clear-btn:hover {
  background: rgba(255, 255, 255, 0.25);
}

.table-container {
  overflow-x: auto;
}

.metrics-table {
  width: 100%;
  border-collapse: collapse;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
  overflow: hidden;
}

.metrics-table th {
  background: rgba(255, 255, 255, 0.1);
  padding: 15px;
  text-align: left;
  font-weight: 600;
  color: #e0e0e0;
}

.metrics-table td {
  padding: 15px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  color: #e0e0e0;
}

.endpoint-cell code {
  background: rgba(0, 0, 0, 0.2);
  padding: 4px 8px;
  border-radius: 4px;
  font-family: monospace;
  font-size: 0.9rem;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 500;
}

.status-badge.success {
  background: rgba(76, 175, 80, 0.2);
  color: #4caf50;
}

.status-badge.error {
  background: rgba(244, 67, 54, 0.2);
  color: #f44336;
}

.response-time {
  font-family: monospace;
  font-weight: bold;
  padding: 2px 6px;
  border-radius: 4px;
}

.response-time.low-latency {
  color: #4caf50;
  background: rgba(76, 175, 80, 0.1);
}

.response-time.medium-latency {
  color: #ff9800;
  background: rgba(255, 152, 0, 0.1);
}

.response-time.high-latency {
  color: #f44336;
  background: rgba(244, 67, 54, 0.1);
}

.action-btn {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  padding: 6px 12px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.8rem;
  transition: all 0.3s;
}

.action-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.action-btn.test {
  background: rgba(33, 150, 243, 0.2);
  color: #2196f3;
  border-color: rgba(33, 150, 243, 0.3);
}

.alerts-container {
  min-height: 100px;
}

.no-alerts {
  text-align: center;
  padding: 40px 20px;
  color: rgba(255, 255, 255, 0.7);
}

.success-icon {
  font-size: 4rem;
  margin-bottom: 20px;
  opacity: 0.5;
}

.alerts-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.alert-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  border-radius: 10px;
  border-left: 4px solid;
}

.alert-item.warning {
  background: rgba(255, 152, 0, 0.1);
  border-left-color: #ff9800;
}

.alert-item.high {
  background: rgba(244, 67, 54, 0.1);
  border-left-color: #f44336;
}

.alert-icon {
  font-size: 1.5rem;
  min-width: 30px;
}

.alert-content {
  flex: 1;
}

.alert-content h4 {
  margin: 0 0 5px 0;
  color: #ffeb3b;
}

.alert-content p {
  margin: 0 0 5px 0;
  opacity: 0.9;
}

.alert-content small {
  opacity: 0.6;
  font-size: 0.8rem;
}

.dismiss-btn {
  background: none;
  border: none;
  color: rgba(255, 255, 255, 0.6);
  font-size: 1.2rem;
  cursor: pointer;
  padding: 5px;
  transition: color 0.3s;
}

.dismiss-btn:hover {
  color: white;
}

.monitoring-controls {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(15px);
  border-radius: 15px;
  padding: 25px;
  border: 1px solid rgba(255, 255, 255, 0.15);
}

.controls-section h3 {
  margin: 0 0 20px 0;
  color: #ffeb3b;
}

.controls-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.control-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.control-group label {
  font-weight: 500;
  color: #e0e0e0;
}

.control-group input,
.control-group select {
  padding: 8px 12px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  font-size: 0.9rem;
}

.control-group input:focus,
.control-group select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
}

/* Responsive design */
@media (max-width: 768px) {
  .monitor-dashboard {
    padding: 15px;
  }

  .monitor-title {
    font-size: 2rem;
  }

  .monitor-subtitle {
    font-size: 1rem;
  }

  .header-controls {
    flex-direction: column;
    gap: 10px;
  }

  .metrics-charts {
    grid-template-columns: 1fr;
  }

  .detailed-metrics {
    grid-template-columns: 1fr;
  }

  .controls-grid {
    grid-template-columns: 1fr;
  }

  .status-grid {
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  }
}

/* Animaciones */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.chart-container,
.metrics-section {
  animation: fadeInUp 0.5s ease-out;
}

.chart-container:nth-child(1) {
  animation-delay: 0.1s;
}
.chart-container:nth-child(2) {
  animation-delay: 0.2s;
}
.chart-container:nth-child(3) {
  animation-delay: 0.3s;
}
.chart-container:nth-child(4) {
  animation-delay: 0.4s;
}
</style>
