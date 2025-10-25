// frontend/src/composables/useCompatibilityChecker.js
// Lógica reutilizable para verificar la compatibilidad de frameworks y funcionalidades.

import { ref } from "vue";

/**
 * Composable para verificar la compatibilidad de las selecciones del proyecto.
 *
 * @returns {Object} Objeto con el estado de compatibilidad.
 * @property {Ref<boolean>} isCompatible - Indica si la combinación actual es compatible.
 * @property {Ref<string>} compatibilityWarning - Mensaje de advertencia de compatibilidad.
 * @property {Ref<string>} compatibilitySuccess - Mensaje de éxito de compatibilidad.
 * @property {Function} checkCompatibility - Función para verificar la compatibilidad.
 */
export function useCompatibilityChecker() {
  const isCompatible = ref(true);
  const compatibilityWarning = ref("");
  const compatibilitySuccess = ref("");

  // Combinaciones "buenas"
  const goodCombinations = [
    {
      frontend: "vue",
      backend: "supabase",
      message: "Vue y Supabase son una combinación potente y moderna.",
    },
    {
      frontend: "react",
      backend: "supabase",
      message:
        "React y Supabase son compatibles y populares para aplicaciones escalables.",
    },
    {
      frontend: "angular",
      backend: "firebase",
      message:
        "Angular y Firebase son una excelente combinación para aplicaciones en tiempo real.",
    },
    {
      frontend: "svelte",
      backend: "nodejs",
      message: "Svelte y Node.js ofrecen una combinación ligera y flexible.",
    },
    {
      frontend: "vue",
      backend: "express",
      message:
        "Vue y Express son una combinación robusta para aplicaciones web.",
    },
    {
      frontend: "react",
      backend: "nodejs",
      message: "React y Node.js son una combinación clásica y versátil.",
    },
  ];

  // Combinaciones "malas" o con advertencias
  const badCombinations = [
    {
      frontend: "vanilla",
      backend: "firebase",
      message:
        "Advertencia: Vanilla JS con Firebase puede requerir más configuración manual y no es ideal para proyectos grandes.",
    },
    {
      frontend: "angular",
      backend: "nodejs",
      message:
        "Advertencia: Angular con Node.js es posible, pero Express o NestJS suelen ser más comunes para Angular.",
    },
  ];

  /**
   * Verifica la compatibilidad de los frameworks seleccionados.
   * @param {string} frontend - Framework frontend seleccionado.
   * @param {string} backend - Framework backend seleccionado.
   */
  const checkCompatibility = (frontend, backend) => {
    isCompatible.value = true;
    compatibilityWarning.value = "";
    compatibilitySuccess.value = "";

    const currentCombination = { frontend, backend };

    // Verificar combinaciones malas
    const badMatch = badCombinations.find(
      (combo) => combo.frontend === frontend && combo.backend === backend
    );
    if (badMatch) {
      isCompatible.value = false;
      compatibilityWarning.value = badMatch.message;
      return;
    }

    // Verificar combinaciones buenas
    const goodMatch = goodCombinations.find(
      (combo) => combo.frontend === frontend && combo.backend === backend
    );
    if (goodMatch) {
      compatibilitySuccess.value = goodMatch.message;
      return;
    }

    // Si no hay coincidencias específicas, asumir compatibilidad general
    compatibilitySuccess.value =
      "La combinación seleccionada parece compatible.";
  };

  return {
    isCompatible,
    compatibilityWarning,
    compatibilitySuccess,
    checkCompatibility,
  };
}
