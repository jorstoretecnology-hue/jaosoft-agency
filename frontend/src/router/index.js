// frontend/src/router/index.js
// Configuración de rutas y guardias de navegación.

import { createRouter, createWebHistory } from "vue-router";
import { useAuthService } from "../services/authService";

// Importar vistas
import GeneratorView from "../views/GeneratorView.vue";
import AgentDashboard from "../views/AgentDashboard.vue";
import AgentLogs from "../views/AgentLogs.vue";
import Login from "../views/Login.vue";
import Unauthorized from "../views/Unauthorized.vue";
import AIPyramid from "../views/AIPyramid.vue";
import ClientJourneySimulation from "../views/ClientJourneySimulation.vue";
import JaosoftDashboard from "../views/JaosoftDashboard.vue";
import JaosoftUsers from "../views/JaosoftUsers.vue";
import JaosoftConfig from "../views/JaosoftConfig.vue";
import JaosoftAudit from "../views/JaosoftAudit.vue";
import JaosoftMonitor from "../views/JaosoftMonitor.vue";

// Definir rutas
const routes = [
  {
    path: "/",
    name: "Home",
    component: GeneratorView,
    meta: {
      title: "Generador de Proyectos - JaoSoft Agency",
      requiresAuth: false,
    },
  },
  {
    path: "/login",
    name: "Login",
    component: Login,
    meta: {
      title: "Iniciar Sesión - JaoSoft Agency",
      requiresAuth: false,
    },
  },
  {
    path: "/agents",
    name: "AgentDashboard",
    component: AgentDashboard,
    meta: {
      title: "Panel de Agentes - JaoSoft Agency",
      requiresAuth: true,
      requiredRole: "admin", // Solo admin puede acceder
    },
  },
  {
    path: "/agent-logs",
    name: "AgentLogs",
    component: AgentLogs,
    meta: {
      title: "Historial de Agentes - JaoSoft Agency",
      requiresAuth: true,
      requiredRole: "admin", // Solo admin puede acceder
    },
  },
  {
    path: "/unauthorized",
    name: "Unauthorized",
    component: Unauthorized,
    meta: {
      title: "Acceso Restringido - JaoSoft Agency",
      requiresAuth: false,
    },
  },
  {
    path: "/ai-pyramid",
    name: "AIPyramid",
    component: AIPyramid,
    meta: {
      title: "Los Tres Niveles de IA - JaoSoft Agency",
      requiresAuth: false,
    },
  },
  {
    path: "/client-journey",
    name: "ClientJourneySimulation",
    component: ClientJourneySimulation,
    meta: {
      title: "Simulación: Viaje del Cliente - JaoSoft Agency",
      requiresAuth: false,
    },
  },
  {
    path: "/dashboard",
    name: "JaosoftDashboard",
    component: JaosoftDashboard,
    meta: {
      title: "Dashboard Jaosoft Agency - Ecosistema Autónomo",
      requiresAuth: true,
      requiredRole: "admin", // Solo admin puede acceder
    },
  },
  {
    path: "/users",
    name: "JaosoftUsers",
    component: JaosoftUsers,
    meta: {
      title: "Gestión de Usuarios - JaoSoft Agency v3.0",
      requiresAuth: true,
      requiredRole: "admin", // Solo admin puede acceder
    },
  },
  {
    path: "/dashboard/config",
    name: "JaosoftConfig",
    component: JaosoftConfig,
    meta: {
      title: "Configuración del Sistema - JaoSoft Agency v3.0",
      requiresAuth: true,
      requiredRole: "admin", // Solo admin puede acceder
    },
  },
  {
    path: "/audit",
    name: "JaosoftAudit",
    component: JaosoftAudit,
    meta: {
      title: "Auditoría de Calidad - JaoSoft Agency v3.0",
      requiresAuth: true,
      requiredRole: "admin", // Solo admin puede acceder
    },
  },
  {
    path: "/monitor",
    name: "JaosoftMonitor",
    component: JaosoftMonitor,
    meta: {
      title: "Monitoreo Predictivo - JaoSoft Agency v3.0",
      requiresAuth: true,
      requiredRole: "admin", // Solo admin puede acceder
    },
  },
  {
    // Ruta catch-all para páginas no encontradas
    path: "/:pathMatch(.*)*",
    redirect: "/",
  },
];

// Crear instancia del router
const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    // Siempre hacer scroll al top cuando se navega a una nueva ruta
    return { top: 0 };
  },
});

// Guardia de navegación global
router.beforeEach((to, from, next) => {
  const { getRole, hasPermission } = useAuthService();

  // Actualizar el título de la página
  if (to.meta.title) {
    document.title = to.meta.title;
  }

  // Verificar si la ruta requiere autenticación
  if (to.meta.requiresAuth) {
    const currentRole = getRole();

    // Si no hay usuario autenticado, redirigir al login
    if (currentRole === "user") {
      console.warn(
        "Acceso denegado: usuario no autenticado intentando acceder a",
        to.path
      );
      return next("/unauthorized");
    }

    // Verificar permisos específicos de rol
    if (to.meta.requiredRole && !hasPermission(to.meta.requiredRole)) {
      console.warn(
        `Acceso denegado: usuario con rol ${currentRole} intentando acceder a ${to.path} (requiere ${to.meta.requiredRole})`
      );
      return next("/unauthorized");
    }
  }

  // Si el usuario está autenticado como admin/developer e intenta acceder al login, redirigir al home
  if (to.path === "/login" && ["admin", "developer"].includes(getRole())) {
    console.log(
      "Usuario autenticado intentando acceder al login, redirigiendo al home"
    );
    return next("/");
  }

  next();
});

// Guardia después de la navegación (opcional, para logging)
router.afterEach((to, from) => {
  console.log(`Navegación completada: de ${from.path} a ${to.path}`);
});

export default router;
