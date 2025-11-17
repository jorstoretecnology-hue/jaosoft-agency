<template>
  <div
    class="flex flex-col items-center justify-center min-h-screen px-4 py-8 bg-gray-50"
  >
    <!-- Header -->
    <div class="text-center mb-6">
      <div class="text-3xl mb-2"></div>
      <!-- Eliminado emoji -->
      <h1 class="text-4xl font-extrabold text-gray-900 leading-tight">
        Generador de <br />Proyectos
      </h1>
      <div
        class="w-64 h-2 bg-gradient-to-r from-purple-600 to-pink-400 rounded-full mx-auto my-4"
      ></div>
      <p class="text-gray-600">
        Transforma tus ideas en proyectos completos en segundos
      </p>
    </div>

    <!-- API Status -->
    <div class="mb-4">
      <button
        class="px-4 py-2 border rounded-lg shadow-sm flex items-center gap-2 cursor-default"
        :class="{
          'bg-green-100 border-green-200 text-green-700':
            apiStatus === 'conectada',
          'bg-red-100 border-red-200 text-red-700':
            apiStatus === 'desconectada' || apiStatus === 'error',
          'bg-yellow-100 border-yellow-200 text-yellow-700':
            apiStatus === 'cargando',
        }"
      >
        <span v-if="apiStatus === 'conectada'"
          >API de generación conectada</span
        >
        <span v-if="apiStatus === 'desconectada'"
          >API de generación desconectada</span
        >
        <span v-if="apiStatus === 'error'">Error al conectar con la API</span>
        <span v-if="apiStatus === 'cargando'">Conectando con la API...</span>
      </button>
    </div>

    <!-- Form Card -->
    <div class="bg-white rounded-2xl shadow-lg w-full max-w-md p-6">
      <form @submit.prevent="generateProject" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-800 mb-0.5">
            Nombre del proyecto
          </label>
          <input
            v-model="projectName"
            type="text"
            placeholder="Ej: Mi Tienda Online"
            class="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            required
          />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-800 mb-1">
            Tipo de Proyecto
          </label>
          <select
            v-model="projectType"
            class="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            required
          >
            <option value="" disabled>Selecciona un tipo</option>
            <option value="saas">SaaS Application</option>
            <option value="pwa">Progressive Web App</option>
            <option value="custom">Custom Business App</option>
          </select>
        </div>

        <div v-if="projectType === 'saas'">
          <label class="block text-sm font-medium text-gray-800 mb-0.5">
            Industria
          </label>
          <input
            v-model="industry"
            type="text"
            placeholder="Ej: realestate, retail, services"
            class="w-full border border-gray-300 rounded-lg px-4 py-1.5 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            required
          />
        </div>

        <div v-if="projectType === 'custom'">
          <label class="block text-sm font-medium text-gray-800 mb-0.5">
            Módulos
          </label>
          <input
            v-model="modules"
            type="text"
            placeholder="Ej: inventory,sales,accounting,reports"
            class="w-full border border-gray-300 rounded-lg px-4 py-1.5 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            required
          />
          <p class="text-xs text-gray-500 mt-0.5">
            Separa cada módulo con una coma
          </p>
        </div>

        <div v-if="projectType === 'saas' || projectType === 'pwa'">
          <label class="block text-sm font-medium text-gray-800 mb-0.5">
            Funcionalidades
          </label>
          <input
            v-model="features"
            type="text"
            placeholder="Ej: citas, pagos en línea, notificaciones"
            class="w-full border border-gray-300 rounded-lg px-4 py-1.5 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            required
          />
          <p class="text-xs text-gray-500 mt-0.5">
            Separa cada funcionalidad con una coma
          </p>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-800 mb-0.5">
            Framework Frontend
          </label>
          <select
            v-model="frontendFramework"
            class="w-full border border-gray-300 rounded-lg px-4 py-1.5 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            required
          >
            <option value="" disabled>Selecciona un framework</option>
            <option value="vue">Vue</option>
            <option value="react">React</option>
            <option value="angular">Angular</option>
            <option value="nextjs">Next.js</option>
            <option value="svelte">Svelte</option>
            <option value="vanilla">Vanilla JS</option>
            <option value="vue-base">Vue Base</option>
          </select>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-800 mb-0.5">
            Framework Backend
          </label>
          <select
            v-model="backendFramework"
            class="w-full border border-gray-300 rounded-lg px-4 py-1.5 focus:ring-2 focus:ring-purple-500 focus:outline-none"
            required
          >
            <option value="" disabled>Selecciona un framework</option>
            <option value="supabase">Supabase</option>
            <option value="firebase">Firebase</option>
            <option value="express">Express</option>
            <option value="nodejs">Node.js</option>
          </select>
        </div>

        <!-- Recomendación del sistema -->
        <div
          v-if="recommendation"
          class="mt-4 text-center p-3 rounded-lg bg-blue-100 text-blue-800"
        >
          {{ recommendation }}
          <button
            v-if="recommendedFrontend && recommendedBackend"
            @click="applyRecommendationLocal"
            type="button"
            class="ml-2 px-3 py-1 text-xs font-semibold text-blue-700 bg-blue-200 rounded-md hover:bg-blue-300"
          >
            Aplicar
          </button>
        </div>

        <!-- Advertencia de compatibilidad -->
        <div
          v-if="compatibilityWarning"
          class="mt-4 text-center p-3 rounded-lg bg-yellow-100 text-yellow-800"
        >
          {{ compatibilityWarning }}
        </div>

        <!-- Mensaje de éxito de compatibilidad -->
        <div
          v-if="compatibilitySuccess && !compatibilityWarning"
          class="mt-4 text-center p-3 rounded-lg bg-green-100 text-green-800"
        >
          {{ compatibilitySuccess }}
        </div>

        <button
          type="submit"
          :disabled="isLoading || !isFormValid"
          class="w-full py-3 text-white font-semibold rounded-lg bg-gradient-to-r from-purple-600 to-pink-500 hover:opacity-90 transition transform hover:scale-[1.02] flex items-center justify-center disabled:opacity-50 disabled:scale-100"
        >
          <svg
            v-if="isLoading"
            class="animate-spin -ml-1 mr-3 h-5 w-5 text-white"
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
          <span v-if="isLoading">Generando...</span>
          <span v-else>Generar Proyecto</span>
          <!-- Eliminado emoji -->
        </button>
      </form>

      <!-- Dynamic Feedback Message -->
      <div
        v-if="status !== STATUS.IDLE"
        class="mt-4 text-center p-3 rounded-lg"
        :class="{
          'bg-green-100 text-green-800': status === STATUS.SUCCESS,
          'bg-red-100 text-red-800': status === STATUS.ERROR,
        }"
      >
        {{ message }}
      </div>
    </div>

    <!-- Footer -->
    <footer class="mt-8 text-gray-500 text-sm">
      Impulsado por inteligencia artificial avanzada
    </footer>
  </div>
</template>

<script setup>
import { ref, computed, watch } from "vue"; // Añadido watch
import { apiService } from "../services/api";

// Importar los nuevos composables
import { useApiStatus } from "../composables/useApiStatus";
import { useRecommendationSystem } from "../composables/useRecommendationSystem";
import { useCompatibilityChecker } from "../composables/useCompatibilityChecker";

// Estados del formulario
const projectName = ref("");
const projectType = ref(""); // saas, pwa, custom
const industry = ref(""); // Solo para SaaS
const features = ref(""); // Para SaaS y PWA
const modules = ref(""); // Solo para Custom App
const frontendFramework = ref("");
const backendFramework = ref("");

// Estados de UI y feedback
const isLoading = ref(false);

// Constantes de estado para evitar inconsistencias
const STATUS = {
  IDLE: "idle",
  LOADING: "loading",
  SUCCESS: "success",
  ERROR: "error",
};

const status = ref(STATUS.IDLE);
const message = ref("");

// Usar composables
const { apiStatus, checkApiStatus } = useApiStatus();
const {
  recommendation,
  recommendedFrontend,
  recommendedBackend,
  updateRecommendation,
  applyRecommendation,
} = useRecommendationSystem();
const {
  isCompatible,
  compatibilityWarning,
  compatibilitySuccess,
  checkCompatibility,
} = useCompatibilityChecker();

// Propiedades computadas para validación del formulario
const isFormValid = computed(() => {
  const isProjectNameValid = projectName.value.trim() !== "";
  const isProjectTypeSelected = projectType.value.trim() !== "";
  const isFrontendFrameworkSelected = frontendFramework.value.trim() !== "";
  const isBackendFrameworkSelected = backendFramework.value.trim() !== "";

  let baseValid =
    isProjectNameValid &&
    isProjectTypeSelected &&
    isFrontendFrameworkSelected &&
    isBackendFrameworkSelected;

  let formSpecificValid = false;
  if (projectType.value === "saas") {
    formSpecificValid =
      industry.value.trim() !== "" && features.value.trim() !== "";
  } else if (projectType.value === "pwa") {
    formSpecificValid = features.value.trim() !== "";
  } else if (projectType.value === "custom") {
    formSpecificValid = modules.value.trim() !== "";
  } else {
    formSpecificValid = false;
  }

  // No incluir compatibilidad en la validación del formulario
  return baseValid && formSpecificValid;
});

// Función local para aplicar recomendación
const applyRecommendationLocal = () => {
  const result = applyRecommendation(frontendFramework, backendFramework);
  if (result) {
    // Actualizar validación después de aplicar la recomendación
    checkCompatibility(frontendFramework.value, backendFramework.value);
  }
};

// Función para limpiar el formulario
const resetForm = () => {
  projectName.value = "";
  projectType.value = "";
  industry.value = "";
  features.value = "";
  modules.value = "";
  frontendFramework.value = "";
  backendFramework.value = "";
  status.value = STATUS.IDLE;
  message.value = "";
};

// Observar cambios en los campos para generar recomendaciones y verificar compatibilidad
watch(
  [
    projectType,
    industry,
    features,
    modules,
    frontendFramework,
    backendFramework,
  ],
  () => {
    const projectData = {
      projectType: projectType.value,
      industry: industry.value,
      features: features.value,
      modules: modules.value,
      frontend: frontendFramework.value,
      backend: backendFramework.value,
    };
    updateRecommendation(
      projectData.projectType,
      projectData.features || projectData.modules || projectData.industry
    );
    checkCompatibility(projectData.frontend, projectData.backend);
  },
  { immediate: true }
);

const generateProject = async () => {
  if (!isFormValid.value) {
    message.value = "Por favor, rellena todos los campos requeridos.";
    status.value = STATUS.ERROR;
    return;
  }

  // Si hay warning de compatibilidad, pedir confirmación
  if (compatibilityWarning.value) {
    const confirmed = confirm(
      `${compatibilityWarning.value}\n\n¿Deseas continuar de todas formas?`
    );
    if (!confirmed) return;
  }

  isLoading.value = true;
  status.value = STATUS.LOADING;
  message.value = "";

  const projectData = {
    name: projectName.value,
    project_type: projectType.value,
    frontend: frontendFramework.value,
    backend: backendFramework.value,
  };

  if (projectType.value === "saas") {
    projectData.industry = industry.value;
    projectData.features = features.value;
  } else if (projectType.value === "pwa") {
    projectData.features = features.value;
  } else if (projectType.value === "custom") {
    projectData.modules = modules.value;
  }

  try {
    const response = await apiService.generateProject(projectData);

    if (response.success) {
      status.value = STATUS.SUCCESS;
      message.value = `¡Proyecto '${response.project_name}' generado con éxito! Ruta: ${response.output_path}`;

      // Limpiar formulario después de 3 segundos
      setTimeout(() => {
        resetForm();
      }, 3000);
    } else {
      status.value = STATUS.ERROR;
      message.value =
        response.error || "Hubo un problema al generar el proyecto.";
    }
  } catch (error) {
    status.value = STATUS.ERROR;

    // Proporcionar mensajes de error más específicos
    if (error.message.includes("No se pudo conectar con el servidor")) {
      message.value =
        "El servidor backend no está corriendo. Por favor, ejecuta el comando '.\\start_all_services.bat' para iniciar todos los servicios.";
    } else if (error.message.includes("Timeout")) {
      message.value =
        "La operación está tardando demasiado. El servidor podría estar sobrecargado.";
    } else if (error.message.includes("HTTP error! status: 500")) {
      message.value =
        "Error interno del servidor. Revisa los logs del backend.";
    } else {
      message.value =
        error.message ||
        "Error desconocido. Verifica la conexión e intenta nuevamente.";
    }

    console.error("API call failed:", error);
  } finally {
    isLoading.value = false;
  }
};
</script>
