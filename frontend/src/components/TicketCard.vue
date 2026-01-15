<template>
  <div class="bg-slate-800 rounded-xl border border-slate-700 p-5 hover:border-slate-600 transition-colors">
    <!-- Header -->
    <div class="flex items-start justify-between mb-3">
      <span
        class="px-2 py-1 text-xs font-medium rounded-md uppercase tracking-wide border"
        :class="typeClasses"
      >
        {{ ticket.type }}
      </span>
      <span class="text-xs text-slate-500 font-mono">#{{ ticket.id }}</span>
    </div>

    <!-- Title -->
    <h3 class="font-medium text-slate-100 mb-4 leading-snug">
      {{ ticket.title }}
    </h3>

    <!-- Error Message -->
    <div v-if="error" class="mb-4 p-3 bg-red-500/10 border border-red-500/30 rounded-lg text-red-400 text-sm">
      {{ error }}
    </div>

    <!-- Success Message -->
    <div v-if="saved" class="mb-4 p-3 bg-emerald-500/10 border border-emerald-500/30 rounded-lg text-emerald-300 text-sm">
      Saved 
    </div>

    <!-- Editable Fields -->
    <div class="space-y-3">
      <!-- Status -->
      <div class="flex items-center gap-3">
        <label class="text-xs text-slate-400 w-16">Status</label>
        <select
          v-model="form.status"
          class="flex-1 bg-slate-700 border border-slate-600 rounded-lg px-3 py-1.5 text-sm text-slate-200 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent"
          :disabled="saving"
        >
          <option value="open">Open</option>
          <option value="in_progress">In Progress</option>
          <option value="done">Done</option>
        </select>
      </div>

      <!-- Severity -->
      <div class="flex items-center gap-3">
        <label class="text-xs text-slate-400 w-16">Severity</label>
        <select
          v-model="form.severity"
          class="flex-1 bg-slate-700 border border-slate-600 rounded-lg px-3 py-1.5 text-sm text-slate-200 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent"
          :disabled="saving"
        >
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </div>

      <!-- Assignee -->
      <div class="flex items-center gap-3">
        <label class="text-xs text-slate-400 w-16">Assignee</label>
        <input
          v-model="form.assignee"
          type="text"
          placeholder="none"
          class="flex-1 bg-slate-700 border border-slate-600 rounded-lg px-3 py-1.5 text-sm text-slate-200 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent"
          :disabled="saving"
        />
      </div>
    </div>

    <!-- Actions -->
    <div class="mt-4 flex gap-2">
      <button
        @click="save"
        :disabled="saving || !hasChanges"
        class="flex-1 py-2 px-4 rounded-lg font-medium text-sm transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
        :class="hasChanges
          ? 'bg-violet-600 hover:bg-violet-500 text-white'
          : 'bg-slate-700 text-slate-400'"
      >
        <span v-if="saving">Saving...</span>
        <span v-else-if="!hasChanges">No changes</span>
        <span v-else>Save</span>
      </button>


    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, watch } from 'vue'

const props = defineProps({
  ticket: { type: Object, required: true }
})

const emit = defineEmits(['update'])

const form = reactive({
  status: props.ticket.status,
  severity: props.ticket.severity,
  assignee: props.ticket.assignee
})

const saving = ref(false)
const error = ref(null)
const saved = ref(false)
let savedTimer = null

function syncFromTicket(t) {
  form.status = t.status
  form.severity = t.severity
  form.assignee = t.assignee
  error.value = null
  saved.value = false
  if (savedTimer) clearTimeout(savedTimer)
}

watch(() => props.ticket, (newTicket) => {
  syncFromTicket(newTicket)
}, { deep: true })

const hasChanges = computed(() => {
  return form.status !== props.ticket.status ||
         form.severity !== props.ticket.severity ||
         form.assignee !== props.ticket.assignee
})

const typeClasses = computed(() => {
  return props.ticket.type === 'bug'
    ? 'bg-red-500/20 text-red-400 border-red-500/30'
    : 'bg-emerald-500/20 text-emerald-400 border-emerald-500/30'
})

function reset() {
  syncFromTicket(props.ticket)
}

function normalizedAssignee(value) {
  const v = (value ?? '').trim()
  return v.length === 0 ? 'none' : v
}

async function save() {
  saving.value = true
  error.value = null
  saved.value = false
  if (savedTimer) clearTimeout(savedTimer)

  emit('update', {
    id: props.ticket.id,
    update: {
      status: form.status,
      severity: form.severity,
      assignee: normalizedAssignee(form.assignee)
    },
    onSuccess: () => {
      saving.value = false
      saved.value = true
      savedTimer = setTimeout(() => {
        saved.value = false
      }, 1500)
    },
    onError: (err) => {
      error.value = err
      saving.value = false
    }
  })
}
</script>
