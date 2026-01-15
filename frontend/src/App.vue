<template>
  <div class="min-h-screen bg-slate-900 text-slate-100">
    <!-- Header -->
    <header class="bg-slate-800/50 backdrop-blur-sm border-b border-slate-700 sticky top-0 z-10">
      <div class="max-w-6xl mx-auto px-4 py-4">
        <h1 class="text-2xl font-bold bg-gradient-to-r from-violet-400 to-indigo-400 bg-clip-text text-transparent">
           Game Backlog Manager
        </h1>
      </div>
    </header>

    <main class="max-w-6xl mx-auto px-4 py-8">
      <!-- Global Error -->
      <div v-if="globalError" class="mb-6 p-4 bg-red-500/10 border border-red-500/30 rounded-lg text-red-400">
        <p class="font-medium"> {{ globalError }}</p>
      </div>

      <!-- New Ticket Form -->
      <NewTicketForm @created="handleTicketCreated" class="mb-8" />

      <!-- Loading State -->
      <div v-if="loading" class="text-center py-12">
        <div class="inline-block w-8 h-8 border-4 border-violet-500 border-t-transparent rounded-full animate-spin"></div>
        <p class="mt-4 text-slate-400">Loading tickets...</p>
      </div>

      <!-- Ticket List -->
      <TicketList 
        v-else 
        :tickets="tickets" 
        @update="handleTicketUpdate" 
      />
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { fetchTickets, updateTicket } from './api'
import TicketList from './components/TicketList.vue'
import NewTicketForm from './components/NewTicketForm.vue'

const tickets = ref([])
const loading = ref(true)
const globalError = ref(null)

async function loadTickets() {
  loading.value = true
  globalError.value = null
  
  const { data, error } = await fetchTickets()
  
  if (error) {
    globalError.value = error
  } else {
    tickets.value = data
  }
  
  loading.value = false
}

async function handleTicketUpdate({ id, update, onSuccess, onError }) {
  const { data, error } = await updateTicket(id, update)
  
  if (error) {
    onError(error)
  } else {
    // Update the ticket in our local state
    const index = tickets.value.findIndex(t => t.id === id)
    if (index !== -1) {
      tickets.value[index] = data
    }
    onSuccess()
  }
}

function handleTicketCreated(newTicket) {
  tickets.value.push(newTicket)
}

onMounted(loadTickets)
</script>
