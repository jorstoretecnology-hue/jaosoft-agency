// frontend/src/agents/agentRegistry.js
// Registro formal de los agentes del sistema frontend.

/**
 * @typedef {Object} Agent
 * @property {string} id - Identificador único del agente.
 * @property {string} name - Nombre legible del agente.
 * @property {string} file - Ruta al archivo del composable o servicio del agente.
 * @property {string} role - Rol del agente (ej: 'analista', 'validador', 'monitor').
 * @property {string[]} inputs - Lista de entradas que el agente requiere.
 * @property {string[]} outputs - Lista de salidas que el agente produce.
 * @property {string[]} triggers - Eventos o condiciones que activan al agente.
 * @property {string[]} dependencies - Otros agentes o servicios de los que depende.
 */

/**
 * Registro de agentes frontend.
 * @type {Agent[]}
 */
export const agentRegistry = [
  {
    id: "recommendation-agent",
    name: "Agente de Recomendación",
    file: "../composables/useRecommendationSystem",
    role: "Analista de contexto",
    inputs: ["projectType", "industry", "features", "modules"],
    outputs: ["recommendation", "recommendedFrontend", "recommendedBackend"],
    triggers: ["form_field_change"],
    dependencies: [],
  },
  {
    id: "compatibility-agent",
    name: "Agente de Compatibilidad",
    file: "../composables/useCompatibilityChecker",
    role: "Validador de combinaciones",
    inputs: ["frontendFramework", "backendFramework"],
    outputs: ["isCompatible", "compatibilityWarning", "compatibilitySuccess"],
    triggers: ["form_field_change"],
    dependencies: [],
  },
  {
    id: "api-status-agent",
    name: "Agente de Estado de API",
    file: "../composables/useApiStatus",
    role: "Monitor de conexión",
    inputs: [],
    outputs: ["apiStatus"],
    triggers: ["app_mounted", "interval_30s"],
    dependencies: ["apiService"],
  },
  // Aquí se pueden añadir más agentes frontend
];
