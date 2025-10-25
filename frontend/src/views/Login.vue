<template>
  <div
    class="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8"
  >
    <div class="max-w-md w-full space-y-8">
      <div>
        <div class="text-center">
          <div class="text-6xl mb-4"></div>
          <!-- Sin emoji -->
          <h2 class="text-3xl font-extrabold text-gray-900">
            Acceso al Sistema
          </h2>
          <p class="mt-2 text-sm text-gray-600">
            Inicia sesión para acceder al panel de agentes
          </p>
        </div>
      </div>
      <form class="mt-8 space-y-6" @submit.prevent="handleLogin">
        <div class="rounded-md shadow-sm -space-y-px">
          <div>
            <label for="username" class="sr-only">Nombre de usuario</label>
            <input
              id="username"
              name="username"
              type="text"
              autocomplete="username"
              required
              v-model="username"
              class="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-t-md focus:outline-none focus:ring-purple-500 focus:border-purple-500 focus:z-10 sm:text-sm"
              placeholder="Nombre de usuario"
            />
          </div>
          <div>
            <label for="role" class="sr-only">Rol</label>
            <select
              id="role"
              name="role"
              required
              v-model="selectedRole"
              class="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-b-md focus:outline-none focus:ring-purple-500 focus:border-purple-500 focus:z-10 sm:text-sm"
            >
              <option value="" disabled>Selecciona tu rol</option>
              <option value="admin">Administrador</option>
              <option value="developer">Desarrollador</option>
              <option value="user">Usuario</option>
            </select>
          </div>
        </div>

        <div>
          <button
            type="submit"
            :disabled="isLoading || !isFormValid"
            class="group relative w-full flex justify-center py-2 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-purple-600 hover:bg-purple-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-purple-500 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <span class="absolute left-0 inset-y-0 flex items-center pl-3">
              <svg
                v-if="isLoading"
                class="animate-spin h-5 w-5 text-purple-300"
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
            </span>
            <span v-if="isLoading">Iniciando sesión...</span>
            <span v-else>Iniciar Sesión</span>
          </button>
        </div>

        <!-- Mensaje de error -->
        <div v-if="errorMessage" class="rounded-md bg-red-50 p-4">
          <div class="flex">
            <div class="ml-3">
              <h3 class="text-sm font-medium text-red-800">
                Error de autenticación
              </h3>
              <div class="mt-2 text-sm text-red-700">
                {{ errorMessage }}
              </div>
            </div>
          </div>
        </div>

        <!-- Información de roles -->
        <div class="rounded-md bg-blue-50 p-4">
          <div class="flex">
            <div class="ml-3">
              <h3 class="text-sm font-medium text-blue-800">
                Información de Roles
              </h3>
              <div class="mt-2 text-sm text-blue-700">
                <p>
                  <strong>Administrador:</strong> Acceso completo a todos los
                  módulos
                </p>
                <p>
                  <strong>Desarrollador:</strong> Acceso de lectura a paneles
                  internos
                </p>
                <p>
                  <strong>Usuario:</strong> Acceso limitado al generador básico
                </p>
              </div>
            </div>
          </div>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from "vue";
import { useRouter } from "vue-router";
import { useAuthService } from "../services/authService";

// Estados del formulario
const username = ref("");
const selectedRole = ref("");
const isLoading = ref(false);
const errorMessage = ref("");

// Servicios
const router = useRouter();
const { loginLocal } = useAuthService();

// Validación del formulario
const isFormValid = computed(() => {
  return username.value.trim() !== "" && selectedRole.value !== "";
});

// Manejar el inicio de sesión
const handleLogin = async () => {
  if (!isFormValid.value) {
    errorMessage.value = "Por favor, completa todos los campos.";
    return;
  }

  isLoading.value = true;
  errorMessage.value = "";

  try {
    const success = loginLocal(username.value, selectedRole.value);
    if (success) {
      console.log(
        `Inicio de sesión exitoso para ${username.value} con rol ${selectedRole.value}`
      );
      router.push("/"); // Redirigir al home después del login
    } else {
      errorMessage.value =
        "Error al iniciar sesión. Verifica tus credenciales.";
    }
  } catch (error) {
    console.error("Error durante el inicio de sesión:", error);
    errorMessage.value = "Error interno del sistema. Inténtalo de nuevo.";
  } finally {
    isLoading.value = false;
  }
};
</script>

<style scoped>
/* Estilos específicos para el login */
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
</style>
