const API_BASE = 'http://localhost:8000';

async function parseError(response) {
  try {
    const data = await response.json();

    if (Array.isArray(data.detail)) {
      return data.detail
        .map((err) => {
          const field = err.loc?.slice(1).join('.') || 'field';
          return `${field}: ${err.msg}`;
        })
        .join('; ');
    }

    if (typeof data.detail === 'string') {
      return data.detail;
    }

    return 'An unexpected error occurred';
  } catch {
    return `HTTP ${response.status}: ${response.statusText}`;
  }
}

export async function fetchTickets() {
  try {
    const response = await fetch(`${API_BASE}/tickets`);
    if (!response.ok) {
      const error = await parseError(response);
      return { data: null, error };
    }
    const data = await response.json();
    return { data, error: null };
  } catch {
    return { data: null, error: 'Failed to connect to server' };
  }
}

export async function updateTicket(id, update) {
  try {
    const response = await fetch(`${API_BASE}/tickets/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(update),
    });

    if (!response.ok) {
      const error = await parseError(response);
      return { data: null, error };
    }

    const data = await response.json();
    return { data, error: null };
  } catch {
    return { data: null, error: 'Failed to connect to server' };
  }
}

export async function createTicket(create) {
  try {
    const response = await fetch(`${API_BASE}/tickets`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(create),
    });

    if (!response.ok) {
      const error = await parseError(response);
      return { data: null, error };
    }

    const data = await response.json();
    return { data, error: null };
  } catch {
    return { data: null, error: 'Failed to connect to server' };
  }
}
