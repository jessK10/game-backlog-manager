<template>
  <div>
    <div class="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between mb-4">
      <h2 class="text-xl font-semibold text-slate-200">
        Tickets <span class="text-slate-500">({{ filteredTickets.length }})</span>
      </h2>

      <div class="flex gap-2">
        <div class="flex items-center gap-2">
          <label class="text-sm text-slate-400">Filter</label>
          <select v-model="statusFilter" class="px-3 py-2 rounded-lg bg-slate-800 text-slate-200 border border-slate-700">
            <option value="all">All</option>
            <option value="open">Open</option>
            <option value="in_progress">In Progress</option>
            <option value="done">Done</option>
          </select>
        </div>

        <div class="flex items-center gap-2">
          <label class="text-sm text-slate-400">Sort</label>
          <select v-model="sortOrder" class="px-3 py-2 rounded-lg bg-slate-800 text-slate-200 border border-slate-700">
            <option value="desc">Newest</option>
            <option value="asc">Oldest</option>
          </select>
        </div>
      </div>
    </div>

    <div v-if="filteredTickets.length === 0" class="text-center py-12 text-slate-500">
      <p>No tickets match the filter. Try “All”.</p>
    </div>

    <div class="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
      <TicketCard
        v-for="ticket in filteredTickets"
        :key="ticket.id"
        :ticket="ticket"
        @update="(payload) => $emit('update', payload)"
      />
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import TicketCard from './TicketCard.vue'

const props = defineProps({
  tickets: { type: Array, required: true }
})

defineEmits(['update'])

const statusFilter = ref('all')
const sortOrder = ref('desc')

const filteredTickets = computed(() => {
  let list = [...props.tickets]

  if (statusFilter.value !== 'all') {
    list = list.filter(t => t.status === statusFilter.value)
  }

  list.sort((a, b) => {
    return sortOrder.value === 'desc' ? b.id - a.id : a.id - b.id
  })

  return list
})
</script>
