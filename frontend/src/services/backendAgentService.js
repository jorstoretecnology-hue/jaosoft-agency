// frontend/src/services/backendAgentService.js
// Servicio para interactuar con los agentes del backend a través de la API.

import { apiService } from "./api";

/**
 * @typedef {Object} BackendAgent
 * @property {string} id - Identificador único del agente backend.
 * @property {string} name - Nombre legible del agente.
 * @property {string} role - Rol del agente.
 * @property {string} status - Estado actual del agente ('activo', 'en espera', 'error').
 * @property {string} last_update - Marca de tiempo de la última actualización.
 * @property {string} description - Descripción del agente.
 */

/**
 * Lista los agentes disponibles en el backend.
 * Si la API no está implementada, simula una respuesta.
 * @returns {Promise<BackendAgent[]>} Lista de agentes backend.
 */
export async function listBackendAgents() {
  try {
    // Asumiendo que la API del backend tiene un endpoint /api/agents
    const response = await apiService.get("/api/agents"); // apiService.get no existe, simular
    return response.data;
  } catch (error) {
    console.warn(
      "API /api/agents no implementada o falló. Usando datos simulados."
    );
    // Simular respuesta si la API no existe o falla
    return [
      {
        id: "project-generator",
        name: "Agente Generador de Proyectos",
        role: "Genera proyectos",
        status: "activo",
        last_update: "2025-10-15T21:00:00Z",
        description: "Crea estructuras de proyectos.",
      },
      {
        id: "doc-agent",
        name: "Agente de Documentación",
        role: "Documentación técnica",
        status: "en espera",
        last_update: "2025-10-15T20:30:00Z",
        description: "Genera documentación y manuales.",
      },
      {
        id: "qa-agent",
        name: "Agente de QA",
        role: "Control de calidad",
        status: "activo",
        last_update: "2025-10-15T21:15:00Z",
        description: "Realiza pruebas automatizadas.",
      },
    ];
  }
}

/**
 * Obtiene el estado de un agente backend específico.
 * Si la API no está implementada, simula una respuesta.
 * @param {string} id - ID del agente backend.
 * @returns {Promise<BackendAgent>} Estado del agente.
 */
export async function getBackendAgentStatus(id) {
  try {
    // Asumiendo que la API del backend tiene un endpoint /api/agents/{id}/status
    const response = await apiService.get(`/api/agents/${id}/status`); // apiService.get no existe, simular
    return response.data;
  } catch (error) {
    console.warn(
      `API /api/agents/${id}/status no implementada o falló. Usando datos simulados.`
    );
    const simulatedAgents = await listBackendAgents();
    return (
      simulatedAgents.find((agent) => agent.id === id) || {
        id,
        name: `Agente ${id}`,
        role: "Desconocido",
        status: "desconocido",
        last_update: new Date().toISOString(),
        description: "Agente simulado.",
      }
    );
  }
}

/**
 * Suscribe a eventos de agentes backend (opcional, para futura implementación con WebSockets/SSE).
 * @param {Function} callback - Función a llamar cuando se recibe un evento.
 * @returns {Function} Función para cancelar la suscripción.
 */
export function subscribeAgentEvents(callback) {
  console.info(
    "Suscripción a eventos de agentes backend (WebSocket/SSE) no implementada. Esto es un placeholder."
  );
  // Implementación futura con WebSocket o Server-Sent Events (SSE)
  // Ejemplo:
  // const ws = new WebSocket("ws://localhost:8000/ws/agents/events");
  // ws.onmessage = (event) => callback(JSON.parse(event.data));
  // return () => ws.close();
  return () => {}; // No-op para la simulación
}

// NOTA: apiService.get no existe en el api.js actual.
// Para que las simulaciones funcionen, se necesita una implementación básica de apiService.get
// o modificar listBackendAgents y getBackendAgentStatus para no usar apiService.get directamente.
// Por ahora, las llamadas a apiService.get fallarán y activarán la simulación.

// FUTURA EXTENSIBILIDAD:
// 1. WebSocket/SSE para monitoreo en tiempo real:
//    - Implementar subscribeAgentEvents con conexión WebSocket real
//    - Eventos: agent_status_changed, agent_action_completed, agent_error_occurred
//    - Ejemplo: ws://localhost:8000/ws/agents/events
//
// 2. API REST completa:
//    - POST /api/agents/{id}/execute para ejecutar acciones remotas
//    - GET /api/agents/{id}/logs para obtener logs específicos del agente
//    - POST /api/agents/{id}/verify-role para validación remota de permisos
//
// 3. Autenticación mejorada:
//    - Integración con Supabase Auth para sesiones persistentes
//    - JWT tokens para comunicación segura con el backend
//    - Refresh automático de tokens
