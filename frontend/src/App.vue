<template>
  <div id="app">
    <!-- Navegación principal -->
    <nav class="bg-white shadow-sm border-b">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between h-16">
          <div class="flex items-center">
            <h1 class="text-xl font-bold text-gray-900">JaoSoft Agency</h1>
          </div>
          <div class="flex items-center space-x-4">
            <!-- Navegación condicional basada en rol -->
            <template v-if="role === 'admin'">
              <router-link
                to="/dashboard"
                class="text-sm font-medium text-gray-700 hover:text-purple-600 transition"
                :class="{ 'text-purple-600': $route.path === '/dashboard' }"
              >
                Dashboard
              </router-link>
              <router-link
                to="/users"
                class="text-sm font-medium text-gray-700 hover:text-purple-600 transition"
                :class="{ 'text-purple-600': $route.path === '/users' }"
              >
                Usuarios
              </router-link>
              <router-link
                to="/dashboard/config"
                class="text-sm font-medium text-gray-700 hover:text-purple-600 transition"
                :class="{
                  'text-purple-600': $route.path === '/dashboard/config',
                }"
              >
                ⚙️ Configuración
              </router-link>
              <router-link
                to="/agents"
                class="text-sm font-medium text-gray-700 hover:text-purple-600 transition"
                :class="{ 'text-purple-600': $route.path === '/agents' }"
              >
                Panel de Agentes
              </router-link>
              <router-link
                to="/agent-logs"
                class="text-sm font-medium text-gray-700 hover:text-purple-600 transition"
                :class="{ 'text-purple-600': $route.path === '/agent-logs' }"
              >
                Historial de Logs
              </router-link>
            </template>
            <template v-else-if="role === 'developer'">
              <router-link
                to="/agents"
                class="text-sm font-medium text-gray-700 hover:text-purple-600 transition"
                :class="{ 'text-purple-600': $route.path === '/agents' }"
              >
                Panel de Agentes (Solo Lectura)
              </router-link>
            </template>

            <!-- Información del usuario y logout -->
            <template v-if="user">
              <span class="text-sm text-gray-500">
                {{ user.username }} ({{ role }})
              </span>
              <button
                @click="logout"
                class="text-sm font-medium text-red-600 hover:text-red-800 transition"
              >
                Cerrar Sesión
              </button>
            </template>
            <template v-else>
              <router-link
                to="/login"
                class="text-sm font-medium text-purple-600 hover:text-purple-800 transition"
              >
                Iniciar Sesión
              </router-link>
            </template>
          </div>
        </div>
      </div>
    </nav>

    <!-- Contenido principal con router-view -->
    <main class="min-h-screen bg-gray-50">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useAuthService } from "./services/authService";

// Servicios de autenticación
const { user, role, logout } = useAuthService();
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
</style>
