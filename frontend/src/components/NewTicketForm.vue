<template>
  <div class="bg-slate-800/50 rounded-xl border border-slate-700 p-5 mb-6">
    <h2 class="text-lg font-semibold text-slate-200 mb-4">Create New Ticket</h2>

    <!-- Error Message -->
    <div
      v-if="error"
      class="mb-4 p-3 bg-red-500/10 border border-red-500/30 rounded-lg text-red-400 text-sm"
    >
      {{ error }}
    </div>

    <!-- Success Message -->
    <div
      v-if="created"
      class="mb-4 p-3 bg-emerald-500/10 border border-emerald-500/30 rounded-lg text-emerald-300 text-sm"
    >
      Created 
    </div>

    <form @submit.prevent="submit" class="flex flex-wrap gap-4">
      <!-- Title Input -->
      <div class="flex-1 min-w-[200px]">
        <label class="block text-xs text-slate-400 mb-1.5">Title</label>
        <input
          v-model="form.title"
          type="text"
          placeholder="Describe the issue or feature..."
          required
          class="w-full bg-slate-700 border border-slate-600 rounded-lg px-3 py-2 text-sm text-slate-200 placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent"
          :disabled="saving"
        />
      </div>

      <!-- Type Select -->
      <div class="w-32">
        <label class="block text-xs text-slate-400 mb-1.5">Type</label>
        <select
          v-model="form.type"
          required
          class="w-full bg-slate-700 border border-slate-600 rounded-lg px-3 py-2 text-sm text-slate-200 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent"
          :disabled="saving"
        >
          <option value="bug">Bug</option>
          <option value="feature">Feature</option>
        </select>
      </div>

      <!-- Submit Button -->
      <div class="flex items-end">
        <button
          type="submit"
          :disabled="saving || !form.title.trim()"
          class="px-5 py-2 bg-violet-600 hover:bg-violet-500 disabled:bg-slate-700 disabled:text-slate-500 text-white font-medium rounded-lg transition-colors disabled:cursor-not-allowed"
        >
          <span v-if="saving">Creating...</span>
          <span v-else>Create</span>
        </button>
      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, ref } from "vue"
import { createTicket } from "../api"

const emit = defineEmits(["created"])

const form = reactive({
  title: "",
  type: "bug",
})

const saving = ref(false)
const error = ref(null)
const created = ref(false)
let createdTimer = null

async function submit() {
  const title = form.title.trim()
  if (!title) return

  saving.value = true
  error.value = null
  created.value = false
  if (createdTimer) clearTimeout(createdTimer)

  const { data, error: apiError } = await createTicket({
    title,
    type: form.type,
  })

  if (apiError) {
    error.value = apiError
  } else {
    emit("created", data)
    form.title = ""
    form.type = "bug"

    created.value = true
    createdTimer = setTimeout(() => {
      created.value = false
    }, 1500)
  }

  saving.value = false
}
</script>
