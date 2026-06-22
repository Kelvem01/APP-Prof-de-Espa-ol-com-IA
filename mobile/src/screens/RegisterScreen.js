import React, { useState } from 'react';
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet,
  KeyboardAvoidingView, Platform, ScrollView, Alert,
} from 'react-native';
import { register as apiRegister } from '../api/client';

export default function RegisterScreen({ navigation }) {
  const [username, setUsername] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirm, setConfirm] = useState('');
  const [loading, setLoading] = useState(false);

  const handleRegister = async () => {
    if (!username.trim() || !email.trim() || !password || !confirm) {
      Alert.alert('Atenção', 'Preencha todos os campos.');
      return;
    }
    if (password.length < 6) {
      Alert.alert('Atenção', 'A senha deve ter pelo menos 6 caracteres.');
      return;
    }
    if (password !== confirm) {
      Alert.alert('Atenção', 'As senhas não conferem.');
      return;
    }
    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('username', username.trim());
      formData.append('email', email.trim());
      formData.append('password', password);
      formData.append('confirm_password', confirm);

      const res = await fetch('http://10.0.2.2:8000/auth/register', {
        method: 'POST',
        body: formData,
        redirect: 'follow',
      });

      const text = await res.text();

      if (text.includes('criada com sucesso') || text.includes('success')) {
        Alert.alert('Conta criada!', 'Faça login para continuar.', [
          { text: 'OK', onPress: () => navigation.goBack() },
        ]);
      } else if (text.includes('já está em uso') || text.includes('já está cadastrado')) {
        Alert.alert('Erro', 'Usuário ou email já cadastrado.');
      } else {
        Alert.alert('Erro', 'Não foi possível criar a conta.');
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
        <View style={styles.card}>
          <Text style={styles.label}>Nome de usuário</Text>
          <TextInput
            style={styles.input} placeholder="Escolha um nome"
            placeholderTextColor="#c0a090" value={username}
            onChangeText={setUsername} autoCapitalize="none"
          />

          <Text style={styles.label}>Email</Text>
          <TextInput
            style={styles.input} placeholder="seu@email.com"
            placeholderTextColor="#c0a090" value={email}
            onChangeText={setEmail} keyboardType="email-address" autoCapitalize="none"
          />

          <Text style={styles.label}>Senha</Text>
          <TextInput
            style={styles.input} placeholder="Mínimo de 6 caracteres"
            placeholderTextColor="#c0a090" value={password}
            onChangeText={setPassword} secureTextEntry
          />

          <Text style={styles.label}>Confirmar senha</Text>
          <TextInput
            style={styles.input} placeholder="Repita a senha"
            placeholderTextColor="#c0a090" value={confirm}
            onChangeText={setConfirm} secureTextEntry
          />

          <TouchableOpacity
            style={[styles.button, loading && styles.buttonDisabled]}
            onPress={handleRegister} disabled={loading}
          >
            <Text style={styles.buttonText}>{loading ? 'Criando...' : 'Criar conta'}</Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  scroll: { flexGrow: 1, padding: 24, justifyContent: 'center' },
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
});
