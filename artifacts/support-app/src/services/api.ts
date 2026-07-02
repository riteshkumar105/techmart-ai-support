const API_BASE = '/api';

export const setAuth = (token: string, user: any) => {
  localStorage.setItem('tm_token', token);
  localStorage.setItem('tm_user', JSON.stringify(user));
};

export const clearAuth = () => {
  localStorage.removeItem('tm_token');
  localStorage.removeItem('tm_user');
};

export const getToken = () => localStorage.getItem('tm_token');
export const getUser = () => {
  try {
    return JSON.parse(localStorage.getItem('tm_user') || 'null');
  } catch {
    return null;
  }
};

const getHeaders = (withAuth = false) => {
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
  };
  if (withAuth) {
    const token = getToken();
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }
  }
  return headers;
};

export const api = {
  login: async (credentials: any) => {
    const res = await fetch(`${API_BASE}/login`, {
      method: 'POST',
      headers: getHeaders(),
      body: JSON.stringify(credentials),
    });
    if (!res.ok) throw new Error('Login failed');
    return res.json();
  },
  
  register: async (credentials: any) => {
    const res = await fetch(`${API_BASE}/register`, {
      method: 'POST',
      headers: getHeaders(),
      body: JSON.stringify(credentials),
    });
    if (!res.ok) throw new Error('Registration failed');
    return res.json();
  },
  
  chat: async (message: string) => {
    const res = await fetch(`${API_BASE}/chat`, {
      method: 'POST',
      headers: getHeaders(true),
      body: JSON.stringify({ message }),
    });
    if (!res.ok) {
      if (res.status === 401) {
        clearAuth();
        window.location.href = '/login';
      }
      throw new Error('Failed to send message');
    }
    return res.json();
  },
  
  history: async () => {
    const res = await fetch(`${API_BASE}/history`, {
      method: 'GET',
      headers: getHeaders(true),
    });
    if (!res.ok) {
      if (res.status === 401) {
        clearAuth();
        window.location.href = '/login';
      }
      throw new Error('Failed to load history');
    }
    return res.json();
  },
};
