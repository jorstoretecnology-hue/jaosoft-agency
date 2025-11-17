<template>
  <div class="p-6">
    <div class="mb-6">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">
        🧩 Auditoría de Calidad del Código
      </h1>
      <p class="text-gray-600">
        Análisis automatizado de calidad de código con herramientas
        profesionales
      </p>
    </div>

    <!-- Controles de auditoría -->
    <div class="bg-white rounded-lg shadow-lg p-6 mb-6">
      <div
        class="flex flex-col sm:flex-row gap-4 items-start sm:items-center justify-between"
      >
        <div
          class="flex flex-col sm:flex-row gap-4 items-start sm:items-center"
        >
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">
              Modo de Auditoría
            </label>
            <select
              v-model="mode"
              class="border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-purple-500 focus:outline-none"
              :disabled="loading"
            >
              <option value="quick">⚡ Rápido (Básico)</option>
              <option value="deep">🧠 Profundo (Con IA)</option>
            </select>
          </div>

          <div class="flex gap-2">
            <button
              @click="runAudit"
              :disabled="loading"
              class="px-4 py-2 bg-gradient-to-r from-purple-600 to-pink-500 text-white font-semibold rounded-lg hover:opacity-90 transition transform hover:scale-[1.02] disabled:opacity-50 disabled:scale-100 flex items-center gap-2"
            >
              <svg
                v-if="loading"
                class="animate-spin h-4 w-4"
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
              {{ loading ? "Ejecutando..." : "🚀 Ejecutar Auditoría" }}
            </button>

            <button
              @click="loadReport"
              :disabled="loading"
              class="px-4 py-2 border border-gray-300 text-gray-700 font-semibold rounded-lg hover:bg-gray-50 transition disabled:opacity-50"
            >
              📄 Cargar Reporte
            </button>
          </div>
        </div>

        <div class="text-sm text-gray-500">
          <div>Última ejecución: {{ lastRun || "Nunca" }}</div>
          <div>
            Estado: <span :class="statusClass">{{ statusText }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Estado de carga -->
    <div
      v-if="loading"
      class="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6"
    >
      <div class="flex items-center gap-3">
        <svg
          class="animate-spin h-5 w-5 text-blue-600"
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
        <div>
          <div class="font-medium text-blue-900">
            Ejecutando auditoría de calidad...
          </div>
          <div class="text-sm text-blue-700">
            Esto puede tomar unos minutos dependiendo del modo seleccionado
          </div>
        </div>
      </div>
    </div>

    <!-- Reporte de resultados -->
    <div v-if="report && !loading" class="space-y-6">
      <!-- Resumen ejecutivo -->
      <div class="bg-white rounded-lg shadow-lg p-6">
        <h2
          class="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2"
        >
          📊 Resumen Ejecutivo
        </h2>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <div class="bg-green-50 border border-green-200 rounded-lg p-4">
            <div class="text-2xl font-bold text-green-600">{{ score }}/100</div>
            <div class="text-sm text-green-700">Puntuación General</div>
          </div>
          <div class="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <div class="text-2xl font-bold text-blue-600">{{ toolsRun }}</div>
            <div class="text-sm text-blue-700">Herramientas Ejecutadas</div>
          </div>
          <div class="bg-purple-50 border border-purple-200 rounded-lg p-4">
            <div class="text-2xl font-bold text-purple-600">
              {{ issuesFound }}
            </div>
            <div class="text-sm text-purple-700">Problemas Detectados</div>
          </div>
          <div class="bg-orange-50 border border-orange-200 rounded-lg p-4">
            <div class="text-2xl font-bold text-orange-600">
              {{ suggestionsCount }}
            </div>
            <div class="text-sm text-orange-700">Sugerencias IA</div>
          </div>
        </div>
      </div>

      <!-- Detalles por herramienta -->
      <div class="bg-white rounded-lg shadow-lg p-6">
        <h2
          class="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2"
        >
          🔍 Resultados por Herramienta
        </h2>
        <div class="space-y-4">
          <div
            v-for="(result, tool) in toolResults"
            :key="tool"
            class="border border-gray-200 rounded-lg p-4"
          >
            <div class="flex items-center justify-between mb-2">
              <h3 class="font-semibold text-gray-900 capitalize">
                {{ tool.replace("_", " ") }}
              </h3>
              <span
                class="px-2 py-1 text-xs font-medium rounded-full"
                :class="getStatusClass(result.status)"
              >
                {{ result.status }}
              </span>
            </div>
            <pre
              class="text-sm bg-gray-50 p-3 rounded border overflow-auto max-h-40"
              >{{ result.output }}</pre
            >
          </div>
        </div>
      </div>

      <!-- Sugerencias de IA -->
      <div
        v-if="aiSuggestions && aiSuggestions.length > 0"
        class="bg-white rounded-lg shadow-lg p-6"
      >
        <h2
          class="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2"
        >
          🤖 Sugerencias de Refactorización (IA)
        </h2>
        <div class="space-y-3">
          <div
            v-for="(suggestion, index) in aiSuggestions"
            :key="index"
            class="flex items-start gap-3 p-3 bg-gradient-to-r from-purple-50 to-pink-50 border border-purple-200 rounded-lg"
          >
            <div
              class="flex-shrink-0 w-6 h-6 bg-gradient-to-r from-purple-600 to-pink-500 rounded-full flex items-center justify-center"
            >
              <span class="text-white text-xs font-bold">{{ index + 1 }}</span>
            </div>
            <div class="flex-1">
              <p class="text-gray-800">{{ suggestion }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Acciones -->
      <div class="bg-white rounded-lg shadow-lg p-6">
        <h2
          class="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2"
        >
          ⚡ Acciones Rápidas
        </h2>
        <div class="flex flex-wrap gap-3">
          <button
            @click="exportReport"
            class="px-4 py-2 bg-green-600 text-white font-semibold rounded-lg hover:bg-green-700 transition"
          >
            📥 Exportar Reporte
          </button>
          <button
            @click="runAudit"
            class="px-4 py-2 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 transition"
          >
            🔄 Re-ejecutar
          </button>
          <button
            @click="clearReport"
            class="px-4 py-2 border border-gray-300 text-gray-700 font-semibold rounded-lg hover:bg-gray-50 transition"
          >
            🗑️ Limpiar
          </button>
        </div>
      </div>
    </div>

    <!-- Estado vacío -->
    <div v-if="!report && !loading" class="text-center py-12">
      <div class="text-6xl mb-4">🧩</div>
      <h3 class="text-xl font-semibold text-gray-900 mb-2">
        No hay reportes de auditoría disponibles
      </h3>
      <p class="text-gray-600 mb-6">
        Ejecuta una auditoría para generar un análisis completo de la calidad
        del código
      </p>
      <button
        @click="runAudit"
        class="px-6 py-3 bg-gradient-to-r from-purple-600 to-pink-500 text-white font-semibold rounded-lg hover:opacity-90 transition transform hover:scale-[1.02]"
      >
        🚀 Ejecutar Primera Auditoría
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import axios from "axios";

// Estados reactivos
const mode = ref("quick");
const loading = ref(false);
const report = ref("");
const lastRun = ref("");
const status = ref("idle");

// Datos del reporte
const score = ref(0);
const toolsRun = ref(0);
const issuesFound = ref(0);
const suggestionsCount = ref(0);
const toolResults = ref({});
const aiSuggestions = ref([]);

// Propiedades computadas
const statusText = computed(() => {
  switch (status.value) {
    case "success":
      return "✅ Completado";
    case "error":
      return "❌ Error";
    case "running":
      return "🔄 Ejecutando";
    default:
      return "⏳ Inactivo";
  }
});

const statusClass = computed(() => {
  switch (status.value) {
    case "success":
      return "text-green-600 font-medium";
    case "error":
      return "text-red-600 font-medium";
    case "running":
      return "text-blue-600 font-medium";
    default:
      return "text-gray-600 font-medium";
  }
});

// Métodos
const runAudit = async () => {
  loading.value = true;
  status.value = "running";

  try {
    // Ejecutar auditoría en el backend
    await axios.post(`/jaosoft/quality-audit/run?mode=${mode.value}`);

    // Cargar el reporte generado
    await loadReport();

    status.value = "success";
    lastRun.value = new Date().toLocaleString();
  } catch (error) {
    console.error("Error ejecutando auditoría:", error);
    status.value = "error";
    report.value = `Error ejecutando auditoría: ${
      error.response?.data?.message || error.message
    }`;
  } finally {
    loading.value = false;
  }
};

const loadReport = async () => {
  try {
    const response = await axios.get("/jaosoft/quality-audit");
    if (response.data.status === "success") {
      report.value = response.data.report;
      parseReport(response.data.report);
    } else {
      report.value = "No hay reportes disponibles";
    }
  } catch (error) {
    console.error("Error cargando reporte:", error);
    report.value = `Error cargando reporte: ${
      error.response?.data?.message || error.message
    }`;
  }
};

const parseReport = (reportContent) => {
  // Parsear el contenido del reporte para extraer métricas
  const lines = reportContent.split("\n");

  // Extraer puntuación
  const scoreMatch = reportContent.match(/Puntaje Estimado: (\d+)\/100/);
  if (scoreMatch) {
    score.value = parseInt(scoreMatch[1]);
  }

  // Contar herramientas ejecutadas
  toolsRun.value = (reportContent.match(/#### \w+/g) || []).length;

  // Contar problemas (líneas que contienen errores/warnings)
  issuesFound.value = (
    reportContent.match(/error|warning|Error|Warning/gi) || []
  ).length;

  // Contar sugerencias de IA
  const suggestionsSection = reportContent.split(
    "## 🤖 Sugerencias de Refactorización (IA)"
  );
  if (suggestionsSection.length > 1) {
    const suggestionsText = suggestionsSection[1];
    suggestionsCount.value = (suggestionsText.match(/^- /gm) || []).length;
  }

  // Parsear resultados por herramienta
  toolResults.value = {};
  const sections = reportContent.split("#### ");

  sections.forEach((section) => {
    if (section.includes("\n```")) {
      const toolName = section.split("\n")[0].toLowerCase().replace(" ", "_");
      const content = section.split("\n```")[1]?.split("```")[0]?.trim();
      if (toolName && content) {
        toolResults.value[toolName] = {
          status:
            content.includes("Sin") || content.includes("OK")
              ? "success"
              : "warning",
          output: content,
        };
      }
    }
  });

  // Extraer sugerencias de IA
  const aiSection = reportContent.split(
    "## 🤖 Sugerencias de Refactorización (IA)"
  );
  if (aiSection.length > 1) {
    const suggestionsText = aiSection[1];
    aiSuggestions.value = (suggestionsText.match(/^- (.+)/gm) || []).map(
      (match) => match.replace(/^- /, "")
    );
  }
};

const getStatusClass = (status) => {
  switch (status) {
    case "success":
      return "bg-green-100 text-green-800";
    case "warning":
      return "bg-yellow-100 text-yellow-800";
    case "error":
      return "bg-red-100 text-red-800";
    default:
      return "bg-gray-100 text-gray-800";
  }
};

const exportReport = () => {
  if (!report.value) return;

  const blob = new Blob([report.value], { type: "text/markdown" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `quality-audit-${new Date().toISOString().split("T")[0]}.md`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
};

const clearReport = () => {
  report.value = "";
  score.value = 0;
  toolsRun.value = 0;
  issuesFound.value = 0;
  suggestionsCount.value = 0;
  toolResults.value = {};
  aiSuggestions.value = [];
  status.value = "idle";
};

// Cargar reporte al montar el componente
onMounted(() => {
  loadReport();
});
</script>

<style scoped>
/* Estilos adicionales si es necesario */
pre {
  white-space: pre-wrap;
  word-wrap: break-word;
}
</style>
