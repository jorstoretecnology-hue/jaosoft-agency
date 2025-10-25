<template>
  <div
    class="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 py-8 px-4"
  >
    <div class="max-w-4xl mx-auto">
      <!-- Encabezado -->
      <div class="text-center mb-12">
        <h1 class="text-4xl md:text-5xl font-bold text-gray-800 mb-4">
          Simulación Interactiva: Viaje del Cliente en JaoSoft Agency
        </h1>
        <p class="text-xl text-gray-600 mb-8">
          Visualiza cómo los agentes inteligentes de JaoSoft coordinan el
          proceso completo, desde el primer contacto hasta la entrega final.
        </p>
      </div>

      <!-- Botón de Control -->
      <div class="text-center mb-12">
        <button
          @click="startSimulation"
          :disabled="isRunning"
          :class="[
            'px-8 py-4 text-lg font-semibold rounded-lg transition-all duration-300',
            isRunning
              ? 'bg-gray-400 cursor-not-allowed'
              : 'bg-blue-600 hover:bg-blue-700 text-white shadow-lg hover:shadow-xl',
          ]"
        >
          {{ isRunning ? "Simulación en Progreso..." : "Iniciar Simulación" }}
        </button>
      </div>

      <!-- Fases de la Simulación -->
      <div class="space-y-6 mb-12">
        <div
          v-for="(phase, phaseIndex) in phases"
          :key="phaseIndex"
          :class="[
            'bg-white rounded-lg shadow-lg p-6 transition-all duration-500',
            phaseIndex <= currentPhase
              ? 'opacity-100 translate-y-0'
              : 'opacity-50 translate-y-4',
            phaseIndex < currentPhase ? 'border-l-4 border-green-500' : '',
          ]"
        >
          <!-- Título y Descripción de la Fase -->
          <div class="mb-4">
            <h3 class="text-2xl font-bold text-gray-800 mb-2">
              {{ phase.title }}
            </h3>
            <p class="text-gray-600">
              {{ phase.description }}
            </p>
          </div>

          <!-- Pasos de la Fase -->
          <div class="space-y-2">
            <div
              v-for="(step, stepIndex) in phase.steps"
              :key="stepIndex"
              :class="[
                'flex items-center p-3 rounded transition-all duration-300',
                simulationResults[phaseIndex] &&
                simulationResults[phaseIndex].steps.includes(step)
                  ? 'bg-green-50 text-green-800'
                  : 'bg-gray-50 text-gray-600',
              ]"
            >
              <div
                :class="[
                  'w-3 h-3 rounded-full mr-3 transition-colors duration-300',
                  simulationResults[phaseIndex] &&
                  simulationResults[phaseIndex].steps.includes(step)
                    ? 'bg-green-500'
                    : 'bg-gray-300',
                ]"
              ></div>
              {{ step }}
            </div>
          </div>

          <!-- Estado de la Fase -->
          <div class="mt-4 text-sm font-semibold">
            <span
              :class="[
                'px-3 py-1 rounded-full',
                phaseIndex < currentPhase
                  ? 'bg-green-100 text-green-800'
                  : phaseIndex === currentPhase && isRunning
                  ? 'bg-blue-100 text-blue-800'
                  : 'bg-gray-100 text-gray-600',
              ]"
            >
              {{
                phaseIndex < currentPhase
                  ? "Completado"
                  : phaseIndex === currentPhase && isRunning
                  ? "En Progreso"
                  : "Pendiente"
              }}
            </span>
          </div>
        </div>
      </div>

      <!-- Panel Final - Métricas -->
      <div
        v-if="!isRunning && currentPhase >= phases.length"
        class="bg-white rounded-lg shadow-lg p-8"
      >
        <h3 class="text-2xl font-bold text-gray-800 mb-6 text-center">
          Métricas del Proceso Completo
        </h3>

        <!-- Tabla de Métricas -->
        <div class="overflow-x-auto mb-8">
          <table
            class="w-full table-auto border-collapse border border-gray-300"
          >
            <thead>
              <tr class="bg-gray-100">
                <th
                  class="border border-gray-300 px-4 py-3 text-left font-semibold"
                >
                  Métrica
                </th>
                <th
                  class="border border-gray-300 px-4 py-3 text-left font-semibold"
                >
                  Valor
                </th>
                <th
                  class="border border-gray-300 px-4 py-3 text-left font-semibold"
                >
                  Comparación con mercado
                </th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td class="border border-gray-300 px-4 py-3 font-semibold">
                  Tiempo total
                </td>
                <td class="border border-gray-300 px-4 py-3">2 semanas</td>
                <td class="border border-gray-300 px-4 py-3">
                  vs 3-4 meses tradicional
                </td>
              </tr>
              <tr class="bg-gray-50">
                <td class="border border-gray-300 px-4 py-3 font-semibold">
                  Agentes ejecutados
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  7 agentes especializados
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  vs 5-7 desarrolladores
                </td>
              </tr>
              <tr>
                <td class="border border-gray-300 px-4 py-3 font-semibold">
                  Documentación
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  8 documentos profesionales
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  vs documentación básica
                </td>
              </tr>
              <tr class="bg-gray-50">
                <td class="border border-gray-300 px-4 py-3 font-semibold">
                  Calidad de código
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  95%+ test coverage
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  vs 60-70% promedio
                </td>
              </tr>
              <tr>
                <td class="border border-gray-300 px-4 py-3 font-semibold">
                  Satisfacción cliente
                </td>
                <td class="border border-gray-300 px-4 py-3">95%</td>
                <td class="border border-gray-300 px-4 py-3">
                  vs 75% promedio industria
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Diferenciadores Competitivos -->
        <div class="bg-gradient-to-r from-blue-50 to-purple-50 rounded-lg p-6">
          <h4 class="text-xl font-bold text-gray-800 mb-4">
            Diferenciadores Competitivos de JaoSoft
          </h4>

          <div class="space-y-4">
            <div>
              <h5 class="font-semibold text-gray-800 mb-2">
                Nivel 3: IA Autónoma en Acción
              </h5>
              <ul class="text-gray-700 space-y-1">
                <li>
                  • Agentes coordinados: 7 agentes especializados trabajando en
                  paralelo
                </li>
                <li>
                  • Documentación automática: Generación inteligente de
                  documentación profesional
                </li>
                <li>
                  • Procesos optimizados: Flujos de trabajo automatizados y
                  validados
                </li>
                <li>
                  • Trazabilidad completa: Logs detallados de cada acción y
                  decisión
                </li>
              </ul>
            </div>

            <div>
              <h5 class="font-semibold text-gray-800 mb-2">
                Ecosistema Integrado
              </h5>
              <ul class="text-gray-700 space-y-1">
                <li>
                  • Landing page inteligente → Sistema de ventas → Desarrollo
                  autónomo → Entrega perfecta
                </li>
                <li>
                  • Coordinación humano-IA: Equipo humano para estrategia +
                  Agentes IA para ejecución
                </li>
                <li>
                  • Monitoreo en tiempo real: Dashboard con métricas y estado de
                  proyectos
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from "vue";
import { useAgentLogService } from "../services/agentLogService.js";

export default {
  name: "ClientJourneySimulation",
  setup() {
    // Estado reactivo para la simulación
    const currentPhase = ref(0);
    const simulationResults = ref([]);
    const isRunning = ref(false);

    // Servicio de logs
    const { addLog } = useAgentLogService();

    // Definición de las fases del proceso
    const phases = ref([
      {
        title: "Fase 1: Captura de Lead",
        description:
          "El cliente visita la landing, llena el formulario y el sistema califica el lead automáticamente.",
        steps: [
          "Cliente visita jaosoft.com",
          "Formulario completado con datos del proyecto",
          "Sistema califica lead como alta prioridad",
          "Correo automático enviado al cliente",
        ],
      },
      {
        title: "Fase 2: Calificación y Seguimiento",
        description:
          "El equipo humano y los agentes de ventas coordinan el contacto y validan detalles del proyecto.",
        steps: [
          "Notificación interna enviada",
          "Llamada programada",
          "Validación de presupuesto y cronograma",
          "Conversión a cliente oficial",
        ],
      },
      {
        title: "Fase 3: Onboarding",
        description:
          "El cliente es asignado a un Project Manager y se programa la reunión inicial.",
        steps: [
          "Reunión de kickoff programada",
          "Asignación de PM",
          "Briefing con requerimientos iniciales",
          "Cliente oficialmente onboarded",
        ],
      },
      {
        title: "Fase 4: Levantamiento de Requerimientos",
        description:
          "El sistema analiza procesos, identifica oportunidades y genera documentación automática.",
        steps: [
          "Análisis del negocio y flujos",
          "Detección de puntos de dolor",
          "Generación automática de PRD.md, USER_STORIES.md, API_DOCS.md, etc.",
        ],
      },
      {
        title: "Fase 5: Desarrollo con Agentes IA",
        description:
          "Los agentes IA colaboran en paralelo para crear el sistema completo.",
        steps: [
          "Agente Arquitecto define stack y arquitectura",
          "Agente Frontend desarrolla interfaz",
          "Agente Backend implementa API",
          "Agente DevOps configura CI/CD",
          "Agente QA valida calidad y performance",
        ],
      },
      {
        title: "Fase 6: Entrega al Cliente",
        description:
          "El sistema entrega el proyecto completo y se inicia soporte post-venta.",
        steps: [
          "Proyecto desplegado en producción",
          "Documentación entregada",
          "Training del cliente programado",
          "Soporte post-venta activado",
        ],
      },
    ]);

    // Función para iniciar la simulación
    const startSimulation = () => {
      if (isRunning.value) return;

      isRunning.value = true;
      simulationResults.value = [];
      currentPhase.value = 0;

      // Registrar inicio de la simulación
      addLog({
        agente: "SimulationCoordinator",
        accion: "Nueva simulación iniciada: Viaje del Cliente JaoSoft",
        resultado: {
          fases_totales: phases.value.length,
          pasos_totales: phases.value.reduce(
            (total, phase) => total + phase.steps.length,
            0
          ),
          duracion_estimada: "30 segundos",
        },
        tipo: "frontend",
        nivel: "info",
      });

      runNextPhase();
    };

    // Función para ejecutar la siguiente fase
    const runNextPhase = () => {
      if (currentPhase.value >= phases.value.length) {
        // Registrar finalización de la simulación
        addLog({
          agente: "SimulationCoordinator",
          accion: "Simulación completada exitosamente",
          resultado: {
            fases_completadas: phases.value.length,
            tiempo_total: "30 segundos",
            pasos_totales: phases.value.reduce(
              (total, phase) => total + phase.steps.length,
              0
            ),
          },
          tipo: "frontend",
          nivel: "info",
        });
        isRunning.value = false;
        return;
      }

      const phase = phases.value[currentPhase.value];
      simulationResults.value.push({ title: phase.title, steps: [] });

      // Registrar inicio de la fase
      addLog({
        agente: "SimulationCoordinator",
        accion: `Iniciando ${phase.title}`,
        resultado: {
          fase: currentPhase.value + 1,
          descripcion: phase.description,
          pasos: phase.steps.length,
        },
        tipo: "frontend",
        nivel: "info",
      });

      phase.steps.forEach((step, index) => {
        setTimeout(() => {
          simulationResults.value[currentPhase.value].steps.push(step);

          // Registrar cada paso completado
          addLog({
            agente: "SimulationCoordinator",
            accion: `Paso completado: ${step}`,
            resultado: {
              fase: phase.title,
              paso: index + 1,
              total_pasos: phase.steps.length,
              progreso: `${Math.round(
                ((currentPhase.value * phase.steps.length + index + 1) /
                  (phases.value.length * phases.value[0].steps.length)) *
                  100
              )}%`,
            },
            tipo: "frontend",
            nivel: "info",
          });

          // Si es el último paso de la fase, pasar a la siguiente fase
          if (index === phase.steps.length - 1) {
            // Registrar finalización de la fase
            addLog({
              agente: "SimulationCoordinator",
              accion: `Fase completada: ${phase.title}`,
              resultado: {
                fase: currentPhase.value + 1,
                pasos_completados: phase.steps.length,
                tiempo_fase: `${phase.steps.length} segundos`,
              },
              tipo: "frontend",
              nivel: "info",
            });

            currentPhase.value++;

            // Pequeña pausa antes de la siguiente fase
            setTimeout(runNextPhase, 1000);
          }
        }, index * 1000); // 1 segundo entre cada paso
      });
    };

    return {
      currentPhase,
      simulationResults,
      isRunning,
      phases,
      startSimulation,
    };
  },
};
</script>

<style scoped>
/* Estilos adicionales para mejorar las animaciones */
.transition-all {
  transition-property: all;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
}

/* Efectos hover para las tarjetas */
.bg-white:hover {
  transform: translateY(-2px);
  transition: transform 0.3s ease;
}

/* Responsividad mejorada */
@media (max-width: 768px) {
  .text-4xl {
    font-size: 2rem;
  }

  .text-2xl {
    font-size: 1.5rem;
  }

  .py-8 {
    padding: 1.5rem;
  }
}

/* Animación para los puntos de estado */
@keyframes pulse-green {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}

.bg-green-500 {
  animation: pulse-green 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}
</style>
