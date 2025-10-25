<template>
  <div
    class="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 py-8 px-4"
  >
    <div class="max-w-6xl mx-auto">
      <!-- Título Principal -->
      <div class="text-center mb-12">
        <h1 class="text-4xl md:text-5xl font-bold text-gray-800 mb-4">
          Los Tres Niveles de la Inteligencia Artificial
        </h1>
        <h2 class="text-2xl md:text-3xl font-semibold text-blue-600">
          Cómo JaoSoft lleva la IA al Nivel 3: Agentes Autónomos Inteligentes
        </h2>
      </div>

      <!-- Introducción -->
      <div class="bg-white rounded-lg shadow-lg p-8 mb-12">
        <p class="text-lg text-gray-700 leading-relaxed">
          La inteligencia artificial se puede dividir en tres capas evolutivas
          que representan diferentes grados de sofisticación y autonomía.
          Mientras que la mayoría de los usuarios operan entre los niveles 1 y
          2, la verdadera revolución ocurre en el nivel 3, donde los sistemas no
          solo responden o automatizan, sino que piensan, deciden y coordinan
          acciones de manera independiente.
        </p>
      </div>

      <!-- Pirámide de Niveles -->
      <div class="relative mb-16">
        <!-- Nivel 3 - Autónomo (parte superior) -->
        <div
          class="bg-gradient-to-r from-purple-600 to-purple-700 rounded-t-lg shadow-xl p-8 text-white relative z-10"
        >
          <div class="text-center">
            <h3 class="text-2xl font-bold mb-4">Nivel 3: IA Autónoma</h3>
            <p class="mb-6">
              Sistemas capaces de planificar, decidir y coordinar acciones con
              objetivos independientes. Los agentes operan con autonomía y
              eligen herramientas dinámicamente.
            </p>

            <!-- Diagrama Mermaid Nivel 3 -->
            <div class="bg-white rounded-lg p-6 mb-6">
              <div class="mermaid text-gray-800">
                graph TD A[Usuario] --> B[AgentCoordinator] B --> C[Agente de
                Recomendación] B --> D[Agente de Compatibilidad] B --> E[Agente
                de Estado API] C --> F[Logs en Tiempo Real] D --> F E --> F F
                --> G[Aprendizaje y Decisiones Autónomas]
              </div>
            </div>

            <div class="bg-purple-800 bg-opacity-50 rounded-lg p-4">
              <p class="font-semibold">JaoSoft Warp Lite Pro</p>
              <p>Ecosistema Multi-Agente integrado (frontend + backend)</p>
            </div>
          </div>
        </div>

        <!-- Nivel 2 - Automatizado (parte media) -->
        <div
          class="bg-gradient-to-r from-blue-500 to-blue-600 shadow-xl p-8 text-white relative z-20"
          style="margin-top: -20px"
        >
          <div class="text-center">
            <h3 class="text-2xl font-bold mb-4">Nivel 2: IA Automatizada</h3>
            <p class="mb-6">
              IA que conecta modelos con herramientas o APIs para automatizar
              procesos repetitivos y tareas productivas.
            </p>

            <!-- Diagrama Mermaid Nivel 2 -->
            <div class="bg-white rounded-lg p-6 mb-6">
              <div class="mermaid text-gray-800">
                graph TD A[Modelo IA] --> B[Herramienta externa] B --> C[Acción
                automatizada]
              </div>
            </div>

            <div class="bg-blue-800 bg-opacity-50 rounded-lg p-4">
              <p class="font-semibold">Motor de generación de proyectos</p>
              <p>Sistema de documentación automatizado</p>
            </div>
          </div>
        </div>

        <!-- Nivel 1 - Respuesta (parte inferior) -->
        <div
          class="bg-gradient-to-r from-gray-500 to-gray-600 shadow-xl p-8 text-white relative z-30"
          style="margin-top: -20px"
        >
          <div class="text-center">
            <h3 class="text-2xl font-bold mb-4">Nivel 1: IA de Respuesta</h3>
            <p class="mb-6">
              Modelos de lenguaje que generan texto, código o análisis bajo
              demanda, pero sin objetivos ni autonomía.
            </p>

            <!-- Diagrama Mermaid Nivel 1 -->
            <div class="bg-white rounded-lg p-6 mb-6">
              <div class="mermaid text-gray-800">
                graph TD A[Usuario] --> B[Modelo de Lenguaje] B --> C[Respuesta
                generada]
              </div>
            </div>

            <div class="bg-gray-800 bg-opacity-50 rounded-lg p-4">
              <p class="font-semibold">Composables</p>
              <p>useRecommendationSystem, useCompatibilityChecker</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Tabla Comparativa -->
      <div class="bg-white rounded-lg shadow-lg p-8 mb-12">
        <h3 class="text-2xl font-bold text-gray-800 mb-6 text-center">
          Comparativa de Niveles
        </h3>
        <div class="overflow-x-auto">
          <table
            class="w-full table-auto border-collapse border border-gray-300"
          >
            <thead>
              <tr class="bg-gray-100">
                <th
                  class="border border-gray-300 px-4 py-3 text-left font-semibold"
                >
                  Nivel
                </th>
                <th
                  class="border border-gray-300 px-4 py-3 text-left font-semibold"
                >
                  Descripción
                </th>
                <th
                  class="border border-gray-300 px-4 py-3 text-left font-semibold"
                >
                  Ejemplo
                </th>
                <th
                  class="border border-gray-300 px-4 py-3 text-left font-semibold"
                >
                  Implementación en JaoSoft
                </th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td
                  class="border border-gray-300 px-4 py-3 font-semibold text-purple-600"
                >
                  Nivel 1
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  IA de respuesta textual (modelos de lenguaje)
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  ChatGPT, Claude
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  Composables de IA
                </td>
              </tr>
              <tr class="bg-gray-50">
                <td
                  class="border border-gray-300 px-4 py-3 font-semibold text-blue-600"
                >
                  Nivel 2
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  Automatización y conexión de APIs
                </td>
                <td class="border border-gray-300 px-4 py-3">Zapier, Relay</td>
                <td class="border border-gray-300 px-4 py-3">
                  Motor generador y documentación automatizada
                </td>
              </tr>
              <tr>
                <td
                  class="border border-gray-300 px-4 py-3 font-semibold text-purple-800"
                >
                  Nivel 3
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  Agentes con autonomía y coordinación
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  AutoGen, CrewAI
                </td>
                <td class="border border-gray-300 px-4 py-3">
                  Ecosistema Multi-Agente (AgentDashboard + Logs +
                  BackendAgents)
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Conclusión -->
      <div
        class="bg-gradient-to-r from-purple-700 to-purple-800 rounded-lg shadow-xl p-8 text-white text-center"
      >
        <h3 class="text-2xl font-bold mb-6">Conclusión</h3>
        <p class="text-lg mb-6">
          JaoSoft representa la evolución natural hacia la IA autónoma.
          Cualquier usuario puede escalar su productividad conectando agentes
          entre sí para crear sistemas cada vez más sofisticados.
        </p>
        <div class="bg-purple-900 bg-opacity-50 rounded-lg p-6 text-left">
          <p class="text-xl font-semibold italic">
            "El futuro no pertenece a quienes usan la IA, sino a quienes la
            organizan.<br />
            En JaoSoft, construimos sistemas donde los agentes piensan, actúan y
            colaboran."
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "AIPyramid",
  mounted() {
    // Inicializar Mermaid para los diagramas
    if (window.mermaid) {
      window.mermaid.init(undefined, ".mermaid");
    }
  },
};
</script>

<style scoped>
/* Estilos adicionales específicos para la pirámide */
.mermaid {
  font-family: "Arial", sans-serif;
}

/* Efectos hover para las tarjetas */
.bg-gradient-to-r:hover {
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
</style>
