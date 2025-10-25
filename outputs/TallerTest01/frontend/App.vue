<template>
  <div id="app">
    <Sidebar />
    <div class="main-content">
      <router-view />
    </div>
  </div>
</template>

<script>
import Sidebar from './components/Sidebar.vue'

export default {
  name: 'App',
  components: { Sidebar }
}
</script>

<style>
#app {
  display: flex;
  height: 100vh;
}
.main-content {
  flex: 1;
  overflow-y: auto;
  background: #f8f9fa;
}
</style>