// frontend/src/agents/agentCoordinator.js
// Gestiona la coordinación y ejecución de los agentes frontend.

import { agentRegistry } from "./agentRegistry";
import { ref, shallowRef } from "vue";

/**
 * @typedef {Object} AgentInstance
 * @property {string} id - ID del agente.
 * @property {string} name - Nombre del agente.
 * @property {string} role - Rol del agente.
 * @property {Object} instance - Instancia del composable o servicio del agente.
 * @property {Object} state - Estado reactivo observable del agente.
 */

/**
 * Coordinador de agentes frontend.
 * Carga y gestiona las instancias de los agentes.
 */
class AgentCoordinator {
  constructor() {
    /** @type {Map<string, AgentInstance>} */
    this.agents = new Map();
    this.loadAgents();
  }

  /**
   * Carga dinámicamente todos los agentes del registro.
   */
  async loadAgents() {
    for (const agentDef of agentRegistry) {
      try {
        // Importar dinámicamente el módulo del agente
        const module = await import(/* @vite-ignore */ agentDef.file + ".js");
        // Mapeo directo de IDs de agentes a nombres de composables
        const composableNameMap = {
          "recommendation-agent": "useRecommendationSystem",
          "compatibility-agent": "useCompatibilityChecker",
          "api-status-agent": "useApiStatus",
        };

        const composableName =
          composableNameMap[agentDef.id] ||
          `use${agentDef.name.replace(/\s/g, "")}`;
        const useAgentComposable = module[composableName];

        if (useAgentComposable) {
          const instance = useAgentComposable();
          this.agents.set(agentDef.id, {
            ...agentDef,
            instance,
            state: shallowRef({}), // Estado reactivo para observar
          });
          console.log(`Agente cargado: ${agentDef.name} (${agentDef.id})`);
        } else {
          console.warn(
            `Composable 'use${agentDef.name.replace(
              /\s/g,
              ""
            )}' no encontrado en ${agentDef.file}`
          );
        }
      } catch (error) {
        console.error(
          `Error al cargar el agente ${agentDef.name} (${agentDef.id}):`,
          error
        );
      }
    }
  }

  /**
   * Lista todos los agentes registrados.
   * @returns {Agent[]} Lista de definiciones de agentes.
   */
  listAgents() {
    return Array.from(this.agents.values()).map((agent) => ({
      id: agent.id,
      name: agent.name,
      role: agent.role,
      inputs: agent.inputs,
      outputs: agent.outputs,
      dependencies: agent.dependencies,
      state: agent.state.value, // Retorna el estado actual
    }));
  }

  /**
   * Obtiene un agente por su ID.
   * @param {string} id - ID del agente.
   * @returns {AgentInstance | undefined} Instancia del agente.
   */
  getAgentById(id) {
    return this.agents.get(id);
  }

  /**
   * Ejecuta una acción específica de un agente.
   * @param {string} id - ID del agente.
   * @param {string} actionName - Nombre del método a ejecutar en la instancia del agente.
   * @param {...any} args - Argumentos para el método.
   * @returns {any} Resultado de la acción.
   */
  executeAgent(id, actionName, ...args) {
    const agent = this.getAgentById(id);
    if (!agent) {
      console.error(`Agente con ID ${id} no encontrado.`);
      return null;
    }
    if (typeof agent.instance[actionName] === "function") {
      const result = agent.instance[actionName](...args);
      // Actualizar el estado observable del agente si la acción modifica su estado interno
      // Esto es un ejemplo, la lógica real dependerá de cómo cada composable exponga su estado
      if (actionName.startsWith("update") || actionName.startsWith("check")) {
        agent.state.value = { ...agent.state.value, ...agent.instance }; // Copia superficial del estado
      }
      return result;
    } else {
      console.error(`Acción '${actionName}' no encontrada en el agente ${id}.`);
      return null;
    }
  }

  /**
   * Observa el estado reactivo de un agente.
   * @param {string} id - ID del agente.
   * @returns {Ref<Object> | undefined} Ref reactivo del estado del agente.
   */
  observeAgentState(id) {
    const agent = this.getAgentById(id);
    return agent ? agent.state : undefined;
  }
}

export const agentCoordinator = new AgentCoordinator();
