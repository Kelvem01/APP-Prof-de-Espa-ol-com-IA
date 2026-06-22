import React, { useState } from 'react';
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet,
  KeyboardAvoidingView, Platform, ScrollView, Alert,
} from 'react-native';
import { useAuth } from '../context/AuthContext';
import { login as apiLogin } from '../api/client';

export default function LoginScreen({ navigation }) {
  const { signIn } = useAuth();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);

  const handleLogin = async () => {
    if (!username.trim() || !password.trim()) {
      Alert.alert('Atenção', 'Preencha todos os campos.');
      return;
    }
    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('username', username.trim());
      formData.append('password', password);

      const res = await fetch('http://10.0.2.2:8000/auth/login', {
        method: 'POST',
        body: formData,
        redirect: 'follow',
      });

      const text = await res.text();
      const isLoggedIn = text.includes('¡Hola') || text.includes('dashboard') || text.includes('Dashboard');

      if (isLoggedIn) {
        await signIn({ username: username.trim(), level: 'iniciante' });
      } else {
        Alert.alert('Erro', 'Usuário ou senha inválidos.');
      }
    } catch (e) {
      Alert.alert('Erro', 'Não foi possível conectar ao servidor.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <KeyboardAvoidingView style={styles.container} behavior={Platform.OS === 'ios' ? 'padding' : null}>
      <ScrollView contentContainerStyle={styles.scroll}>
        <View style={styles.header}>
          <Text style={styles.logo}>🌙</Text>
          <Text style={styles.title}>Profesora Luna</Text>
          <Text style={styles.subtitle}>Sua professora de espanhol com IA</Text>
        </View>

        <View style={styles.card}>
          <Text style={styles.label}>Usuário ou Email</Text>
          <TextInput
            style={styles.input}
            placeholder="Seu nome de usuário"
            placeholderTextColor="#c0a090"
            value={username}
            onChangeText={setUsername}
            autoCapitalize="none"
          />

          <Text style={styles.label}>Senha</Text>
          <TextInput
            style={styles.input}
            placeholder="Sua senha"
            placeholderTextColor="#c0a090"
            value={password}
            onChangeText={setPassword}
            secureTextEntry
          />

          <TouchableOpacity
            style={[styles.button, loading && styles.buttonDisabled]}
            onPress={handleLogin}
            disabled={loading}
          >
            <Text style={styles.buttonText}>{loading ? 'Entrando...' : 'Entrar'}</Text>
          </TouchableOpacity>

          <TouchableOpacity onPress={() => navigation.navigate('Register')}>
            <Text style={styles.footerText}>
              Ainda não tem conta? <Text style={styles.footerLink}>Criar conta</Text>
            </Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  scroll: { flexGrow: 1, justifyContent: 'center', padding: 24 },
  header: { alignItems: 'center', marginBottom: 32 },
  logo: { fontSize: 64, marginBottom: 8 },
  title: { fontSize: 28, fontWeight: '700', color: '#8b2635', fontFamily: 'Playfair Display' },
  subtitle: { fontSize: 14, color: '#a07050', letterSpacing: 1, marginTop: 4, textTransform: 'uppercase' },
  card: {
    backgroundColor: 'rgba(255,255,255,0.85)', borderRadius: 16,
    padding: 24, borderWidth: 1, borderColor: 'rgba(139,38,53,0.1)',
    shadowColor: '#8b2635', shadowOpacity: 0.06, shadowRadius: 12, elevation: 4,
  },
  label: { fontSize: 11, fontWeight: '700', color: '#8b2635', letterSpacing: 0.8, textTransform: 'uppercase', marginBottom: 6, marginTop: 12 },
  input: {
    backgroundColor: 'rgba(255,255,255,0.9)', borderRadius: 10,
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)',
    padding: 12, fontSize: 15, color: '#3d2010',
  },
  button: {
    backgroundColor: '#8b2635', borderRadius: 10, padding: 14,
    alignItems: 'center', marginTop: 20,
    shadowColor: '#8b2635', shadowOpacity: 0.3, shadowRadius: 8, elevation: 4,
  },
  buttonDisabled: { opacity: 0.6 },
  buttonText: { color: '#fff', fontWeight: '700', fontSize: 15, letterSpacing: 0.5 },
  footerText: { textAlign: 'center', marginTop: 20, fontSize: 13, color: '#5a3a2a' },
  footerLink: { color: '#8b2635', fontWeight: '700' },
});
