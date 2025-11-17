// frontend/src/composables/useRecommendationSystem.js
// Lógica reutilizable para el sistema de recomendaciones.

import { ref } from "vue";

/**
 * Composable para gestionar las recomendaciones de proyectos.
 *
 * @returns {Object} Objeto con las recomendaciones.
 * @property {Ref<string>} recommendation - Recomendación actual.
 * @property {Function} updateRecommendation - Función para actualizar la recomendación.
 * @property {Function} applyRecommendation - Función para aplicar la recomendación a los refs de frontend/backend.
 */
export function useRecommendationSystem() {
  const recommendation = ref("");
  const recommendedFrontend = ref("");
  const recommendedBackend = ref("");

  const scores = {
    // Puntuaciones de ejemplo (0-100)
    saas: {
      realestate: { frontend: "vue", backend: "supabase", score: 90 },
      retail: { frontend: "react", backend: "firebase", score: 85 },
    },
    pwa: {
      offline: { frontend: "react", backend: "nodejs", score: 95 },
      notifications: { frontend: "svelte", backend: "express", score: 88 },
    },
    custom: {
      inventory: { frontend: "angular", backend: "express", score: 80 },
      sales: { frontend: "vue", backend: "supabase", score: 87 },
    },
  };

  /**
   * Actualiza la recomendación basada en el tipo de proyecto y las características/módulos.
   * @param {string} projectType - Tipo de proyecto ('saas', 'pwa', 'custom').
   * @param {string} inputFeaturesOrModules - Cadena de características o módulos separados por comas.
   */
  const updateRecommendation = (projectType, inputFeaturesOrModules) => {
    let bestScore = -1;
    let bestRecommendation = null;

    const searchKey =
      projectType === "saas"
        ? "industry"
        : projectType === "pwa"
        ? "features"
        : "modules";
    const inputList = inputFeaturesOrModules
      ? inputFeaturesOrModules.split(",").map((s) => s.trim().toLowerCase())
      : [];

    if (scores[projectType]) {
      for (const key in scores[projectType]) {
        const config = scores[projectType][key];
        let currentScore = 0;

        if (
          projectType === "saas" &&
          inputFeaturesOrModules &&
          key.toLowerCase() === inputFeaturesOrModules.toLowerCase()
        ) {
          currentScore = config.score;
        } else if (
          (projectType === "pwa" || projectType === "custom") &&
          inputList.includes(key.toLowerCase())
        ) {
          currentScore = config.score;
        }

        if (currentScore > bestScore) {
          bestScore = currentScore;
          bestRecommendation = config;
        }
      }
    }

    if (bestRecommendation) {
      recommendation.value = `Recomendación: Para tu ${projectType}, sugerimos Frontend: ${
        bestRecommendation.frontend.charAt(0).toUpperCase() +
        bestRecommendation.frontend.slice(1)
      }, Backend: ${
        bestRecommendation.backend.charAt(0).toUpperCase() +
        bestRecommendation.backend.slice(1)
      } (Puntuación: ${bestScore}/100).`;
      recommendedFrontend.value = bestRecommendation.frontend;
      recommendedBackend.value = bestRecommendation.backend;
    } else {
      recommendation.value =
        "No hay una recomendación específica para esta combinación. Explora las mejores prácticas.";
      recommendedFrontend.value = "";
      recommendedBackend.value = "";
    }
  };

  /**
   * Aplica la recomendación a los refs de frontend y backend.
   * @param {Ref<string>} frontendRef - Ref del framework frontend.
   * @param {Ref<string>} backendRef - Ref del framework backend.
   */
  const applyRecommendation = (frontendRef, backendRef) => {
    if (recommendedFrontend.value && recommendedBackend.value) {
      frontendRef.value = recommendedFrontend.value;
      backendRef.value = recommendedBackend.value;
      recommendation.value = "Recomendación aplicada.";
      return {
        frontend: recommendedFrontend.value,
        backend: recommendedBackend.value,
      };
    } else {
      recommendation.value = "No hay una recomendación para aplicar.";
      return null;
    }
  };

  return {
    recommendation,
    recommendedFrontend,
    recommendedBackend,
    updateRecommendation,
    applyRecommendation,
  };
}
