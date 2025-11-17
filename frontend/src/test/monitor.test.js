import { describe, it, expect, beforeEach, vi } from "vitest";
import { mount } from "@vue/test-utils";
import JaosoftMonitor from "../views/JaosoftMonitor.vue";

// Mock de Chart.js
vi.mock("vue-chartjs", () => ({
  Line: {
    template: '<div class="mock-chart">Line Chart</div>',
    props: ["data", "options"],
  },
  Bar: {
    template: '<div class="mock-chart">Bar Chart</div>',
    props: ["data", "options"],
  },
  Doughnut: {
    template: '<div class="mock-chart">Doughnut Chart</div>',
    props: ["data", "options"],
  },
}));

// Mock de fetch
global.fetch = vi.fn();

describe("JaosoftMonitor.vue", () => {
  let wrapper;

  beforeEach(() => {
    fetch.mockClear();
    wrapper = mount(JaosoftMonitor, {
      global: {
        stubs: {
          Line: true,
          Bar: true,
          Doughnut: true,
        },
      },
    });
  });

  it("renders the monitor dashboard", () => {
    expect(wrapper.find(".monitor-dashboard").exists()).toBe(true);
    expect(wrapper.find(".monitor-title").text()).toContain(
      "Dashboard de Monitoreo Predictivo"
    );
  });

  it("displays system status cards", () => {
    const statusCards = wrapper.findAll(".status-card");
    expect(statusCards.length).toBeGreaterThan(0);
  });

  it("shows charts containers", () => {
    const chartContainers = wrapper.findAll(".chart-container");
    expect(chartContainers.length).toBe(4); // 4 tipos de gráficos
  });

  it("has monitoring controls", () => {
    expect(wrapper.find(".monitoring-controls").exists()).toBe(true);
    expect(wrapper.findAll(".control-group").length).toBe(4); // 4 tipos de umbrales
  });

  it("displays endpoints table", () => {
    const table = wrapper.find(".metrics-table");
    expect(table.exists()).toBe(true);
    expect(table.findAll("th").length).toBe(5); // 5 columnas
  });

  it("shows alerts section", () => {
    const alertsSection = wrapper.find(".alerts-container");
    expect(alertsSection.exists()).toBe(true);
  });

  it("has auto-refresh controls", () => {
    const autoRefreshBtn = wrapper.find(".auto-refresh-btn");
    expect(autoRefreshBtn.exists()).toBe(true);
  });

  it("displays time range selector", () => {
    const timeRangeSelect = wrapper.find(".time-range-select");
    expect(timeRangeSelect.exists()).toBe(true);
    expect(timeRangeSelect.findAll("option").length).toBe(4); // 4 opciones de tiempo
  });

  it("shows threshold configuration inputs", () => {
    const inputs = wrapper.findAll('input[type="number"]');
    expect(inputs.length).toBe(3); // CPU, Memory, Latency thresholds
  });

  it("has test all endpoints button", () => {
    const testBtn = wrapper.find(".test-btn");
    expect(testBtn.exists()).toBe(true);
    expect(testBtn.text()).toContain("Probar Todos");
  });

  it("displays loading state correctly", async () => {
    // Simular estado de loading
    await wrapper.setData({ loading: true });

    const loadingButton = wrapper.find(".control-btn");
    expect(loadingButton.attributes("disabled")).toBeDefined();
  });

  it("toggles auto-refresh correctly", async () => {
    const autoRefreshBtn = wrapper.find(".auto-refresh-btn");

    // Estado inicial
    expect(wrapper.vm.autoRefresh).toBe(true);
    expect(autoRefreshBtn.classes()).toContain("active");

    // Toggle off
    await autoRefreshBtn.trigger("click");
    expect(wrapper.vm.autoRefresh).toBe(false);
    expect(autoRefreshBtn.classes()).not.toContain("active");

    // Toggle on
    await autoRefreshBtn.trigger("click");
    expect(wrapper.vm.autoRefresh).toBe(true);
    expect(autoRefreshBtn.classes()).toContain("active");
  });

  it("updates time range correctly", async () => {
    const timeRangeSelect = wrapper.find(".time-range-select");

    // Cambiar a "Última Semana"
    await timeRangeSelect.setValue("7d");
    expect(wrapper.vm.timeRange).toBe("7d");
  });

  it("clears alerts when clear button is clicked", async () => {
    // Agregar alertas de prueba
    await wrapper.setData({
      performanceAlerts: [
        {
          id: 1,
          title: "Test Alert",
          message: "Test message",
          severity: "warning",
          timestamp: new Date(),
        },
      ],
    });

    const clearBtn = wrapper.find(".clear-btn");
    await clearBtn.trigger("click");

    expect(wrapper.vm.performanceAlerts).toHaveLength(0);
  });

  it("dismisses individual alerts", async () => {
    // Agregar alertas de prueba
    await wrapper.setData({
      performanceAlerts: [
        {
          id: 1,
          title: "Test Alert 1",
          message: "Test message 1",
          severity: "warning",
          timestamp: new Date(),
        },
        {
          id: 2,
          title: "Test Alert 2",
          message: "Test message 2",
          severity: "warning",
          timestamp: new Date(),
        },
      ],
    });

    // Dismiss primera alerta
    wrapper.vm.dismissAlert(1);
    expect(wrapper.vm.performanceAlerts).toHaveLength(1);
    expect(wrapper.vm.performanceAlerts[0].id).toBe(2);
  });

  it("formats time correctly", () => {
    const testDate = new Date("2025-01-01T12:30:45");
    const formatted = wrapper.vm.formatTime(testDate);

    expect(formatted).toMatch(/12:30:45/);
  });

  it("calculates response time classes correctly", () => {
    const testCases = [
      { responseTime: 100, threshold: 500, expected: "low-latency" },
      { responseTime: 400, threshold: 500, expected: "medium-latency" },
      { responseTime: 600, threshold: 500, expected: "high-latency" },
    ];

    testCases.forEach(({ responseTime, threshold, expected }) => {
      wrapper.vm.latencyThreshold = threshold;
      const result = wrapper.vm.getResponseTimeClass(responseTime);
      expect(result).toBe(expected);
    });
  });

  it("displays no alerts message when no alerts", async () => {
    await wrapper.setData({ performanceAlerts: [] });

    const noAlerts = wrapper.find(".no-alerts");
    expect(noAlerts.exists()).toBe(true);
    expect(noAlerts.text()).toContain("Sistema Operando Normalmente");
  });

  it("displays alerts when they exist", async () => {
    const testAlerts = [
      {
        id: 1,
        title: "CPU Alta",
        message: "Uso de CPU por encima del 70%",
        severity: "warning",
        timestamp: new Date(),
      },
    ];

    await wrapper.setData({ performanceAlerts: testAlerts });

    const alertsList = wrapper.find(".alerts-list");
    expect(alertsList.exists()).toBe(true);

    const alertItems = wrapper.findAll(".alert-item");
    expect(alertItems.length).toBe(1);
    expect(alertItems[0].text()).toContain("CPU Alta");
  });

  it("has responsive design classes", () => {
    const monitorDashboard = wrapper.find(".monitor-dashboard");
    expect(monitorDashboard.classes()).toContain("monitor-dashboard");
  });

  it("displays correct initial data", () => {
    // Verificar que los datos iniciales están correctos
    expect(wrapper.vm.timeRange).toBe("24h");
    expect(wrapper.vm.updateInterval).toBe(10);
    expect(wrapper.vm.autoRefresh).toBe(true);
    expect(wrapper.vm.loading).toBe(false);
  });

  it("has all required chart data structures", () => {
    // Verificar que los datos de gráficos están inicializados
    expect(wrapper.vm.responseTimeChartData).toBeDefined();
    expect(wrapper.vm.systemResourcesChartData).toBeDefined();
    expect(wrapper.vm.servicesStatusChartData).toBeDefined();
    expect(wrapper.vm.qualityEvolutionChartData).toBeDefined();
  });

  it("has chart options configured", () => {
    expect(wrapper.vm.chartOptions).toBeDefined();
    expect(wrapper.vm.chartOptions.responsive).toBe(true);
    expect(wrapper.vm.doughnutOptions).toBeDefined();
  });
});
