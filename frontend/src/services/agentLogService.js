// frontend/src/services/agentLogService.js
// Store reactivo global para el registro de eventos y acciones de agentes.

import { ref } from "vue";

/**
 * @typedef {Object} AgentLogEntry
 * @property {string} id - ID único del log.
 * @property {string} timestamp - Marca de tiempo ISO del evento.
 * @property {string} agente - Nombre del agente que realizó la acción.
 * @property {string} accion - Descripción de la acción realizada.
 * @property {any} resultado - Resultado o detalles de la acción.
 * @property {string} tipo - Tipo de agente ('frontend', 'backend').
 * @property {string} nivel - Nivel del log ('info', 'warning', 'error').
 */

/**
 * Array reactivo para almacenar todos los logs de agentes.
 * @type {Ref<AgentLogEntry[]>}
 */
const logs = ref([]);

/**
 * Composable para interactuar con el servicio de logs de agentes.
 * Proporciona métodos para añadir y listar logs.
 *
 * @returns {Object} Objeto con el estado de los logs y funciones.
 * @property {Ref<AgentLogEntry[]>} logs - Array reactivo de logs.
 * @property {Function} addLog - Función para añadir un nuevo log.
 * @property {Function} listLogs - Función para obtener todos los logs.
 */
export function useAgentLogService() {
  /**
   * Añade una nueva entrada al registro de logs.
   * @param {Object} entry - Objeto con los detalles del log (agente, accion, resultado, tipo, nivel).
   */
  const addLog = (entry) => {
    logs.value.push({
      ...entry,
      id: crypto.randomUUID(), // Generar un ID único para cada log
      timestamp: new Date().toISOString(),
    });
    console.log(
      `[LOG - ${entry.nivel.toUpperCase()}] Agente: ${entry.agente}, Acción: ${
        entry.accion
      }, Resultado: ${JSON.stringify(entry.resultado)}`
    );
  };

  /**
   * Obtiene todas las entradas del registro de logs.
   * @returns {AgentLogEntry[]} Array de logs.
   */
  const listLogs = () => logs.value;

  return {
    logs,
    addLog,
    listLogs,
  };
}
