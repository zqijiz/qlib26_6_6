<script setup>
import { ref } from 'vue'
import axios from 'axios'

const configText = ref(`qlib_init:
    provider_uri: "~/.qlib/qlib_data/cn_data"
    region: cn
market: &market csi300
benchmark: &benchmark SH000300
data_handler_config: &data_handler_config
    start_time: 2008-01-01
    end_time: 2020-08-01
    fit_start_time: 2008-01-01
    fit_end_time: 2014-12-31
    instruments: *market`)

const resultMessage = ref('')
const isLoading = ref(false)

const runTask = async () => {
  isLoading.value = true
  resultMessage.value = ''
  try {
    const response = await axios.post('http://localhost:8000/api/run_task', {
      config: configText.value
    })
    resultMessage.value = `Success: ${response.data.message}`
  } catch (error) {
    if (error.response) {
      resultMessage.value = `Error: ${error.response.data.detail || error.message}`
    } else {
      resultMessage.value = `Error: ${error.message}`
    }
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <div class="container">
    <h1>Qlib Web UI Dashboard</h1>
    <p>Submit a Qlib configuration to start a backtest task.</p>

    <div class="editor-section">
      <label for="config">YAML Configuration:</label>
      <textarea id="config" v-model="configText" rows="15" cols="80"></textarea>
    </div>

    <button @click="runTask" :disabled="isLoading">
      {{ isLoading ? 'Submitting...' : 'Run Task' }}
    </button>

    <div v-if="resultMessage" class="result" :class="{ error: resultMessage.startsWith('Error') }">
      {{ resultMessage }}
    </div>
  </div>
</template>

<style scoped>
.container {
  max-width: 800px;
  margin: 0 auto;
  padding: 2rem;
  font-family: Arial, sans-serif;
}

h1 {
  color: #2c3e50;
}

.editor-section {
  margin: 1.5rem 0;
  display: flex;
  flex-direction: column;
}

label {
  margin-bottom: 0.5rem;
  font-weight: bold;
}

textarea {
  font-family: monospace;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 4px;
  resize: vertical;
}

button {
  background-color: #4CAF50;
  color: white;
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}

button:hover {
  background-color: #45a049;
}

button:disabled {
  background-color: #cccccc;
  cursor: not-allowed;
}

.result {
  margin-top: 20px;
  padding: 15px;
  background-color: #e7f3fe;
  border-left: 6px solid #2196F3;
}

.result.error {
  background-color: #ffdddd;
  border-left: 6px solid #f44336;
}
</style>
