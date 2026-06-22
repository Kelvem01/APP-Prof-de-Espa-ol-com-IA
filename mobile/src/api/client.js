import axios from 'axios';
import { Platform } from 'react-native';

const BASE_URL = Platform.select({
  android: 'http://10.0.2.2:8000',
  ios: 'http://localhost:8000',
  default: 'http://localhost:8000',
});

const api = axios.create({
  baseURL: BASE_URL,
  timeout: 60000,
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use(async (config) => {
  try {
    const { getItemAsync } = require('expo-secure-store');
    const token = await getItemAsync('session_token');
    if (token) config.headers.Authorization = `Bearer ${token}`;
  } catch {}
  return config;
});

export const login = (username, password) =>
  api.post('/auth/login', { username, password }, { withCredentials: true });

export const register = (username, email, password, confirm_password) =>
  api.post('/auth/register', { username, email, password, confirm_password }, { withCredentials: true });

export const getProfile = () => api.get('/profile/');

export const updateLevel = (level) =>
  api.post('/profile/', { action: 'level', level });

export const updatePassword = (current_password, new_password, confirm_password) =>
  api.post('/profile/', { action: 'password', current_password, new_password, confirm_password });

export const sendChat = (message, history, level) =>
  api.post('/chat/', { message, history, level });

export const generateExercise = (topic, level) =>
  api.post('/exercise/', { action: 'generate', topic, level });

export const correctExercise = (exercise_content, answers, level) =>
  api.post('/exercise/', { action: 'correct', exercise_content, answers, level });

export const translateText = (text, direction, level) =>
  api.post('/translate/', { text, direction, level });

export const dictionarySearch = (word, context) =>
  api.post('/dictionary/', { word, context });

export default api;
