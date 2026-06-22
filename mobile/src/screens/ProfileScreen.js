import React, { useState } from 'react';
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet,
  ScrollView, Alert, ActivityIndicator,
} from 'react-native';
import { useAuth } from '../context/AuthContext';
import LevelBadge from '../components/LevelBadge';

const LEVELS = ['iniciante', 'intermediario', 'avancado'];

export default function ProfileScreen({ navigation }) {
  const { user, signOut, updateUser } = useAuth();
  const [selectedLevel, setSelectedLevel] = useState(user?.level || 'iniciante');
  const [currentPw, setCurrentPw] = useState('');
  const [newPw, setNewPw] = useState('');
  const [confirmPw, setConfirmPw] = useState('');
  const [savingLevel, setSavingLevel] = useState(false);
  const [savingPw, setSavingPw] = useState(false);

  const handleLevelChange = async (level) => {
    setSelectedLevel(level);
    setSavingLevel(true);
    try {
      const formData = new FormData();
      formData.append('action', 'level');
      formData.append('level', level);
      await fetch('http://10.0.2.2:8000/profile/', { method: 'POST', body: formData });
      await updateUser({ level });
      Alert.alert('Sucesso', 'Nível atualizado!');
    } catch {
      Alert.alert('Erro', 'Não foi possível atualizar o nível.');
    } finally {
      setSavingLevel(false);
    }
  };

  const handlePasswordChange = async () => {
    if (!currentPw || !newPw || !confirmPw) {
      Alert.alert('Atenção', 'Preencha todos os campos.');
      return;
    }
    if (newPw.length < 6) {
      Alert.alert('Atenção', 'A nova senha deve ter pelo menos 6 caracteres.');
      return;
    }
    if (newPw !== confirmPw) {
      Alert.alert('Atenção', 'As senhas não conferem.');
      return;
    }
    setSavingPw(true);
    try {
      const formData = new FormData();
      formData.append('action', 'password');
      formData.append('current_password', currentPw);
      formData.append('new_password', newPw);
      formData.append('confirm_password', confirmPw);
      const res = await fetch('http://10.0.2.2:8000/profile/', { method: 'POST', body: formData });
      const text = await res.text();
      if (text.includes('Senha alterada')) {
        Alert.alert('Sucesso', 'Senha alterada!');
        setCurrentPw(''); setNewPw(''); setConfirmPw('');
      } else {
        Alert.alert('Erro', 'Senha atual incorreta.');
      }
    } catch {
      Alert.alert('Erro', 'Não foi possível alterar a senha.');
    } finally {
      setSavingPw(false);
    }
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.scroll}>
      <View style={styles.profileHeader}>
        <View style={styles.avatar}><Text style={styles.avatarText}>🌙</Text></View>
        <Text style={styles.username}>{user?.username}</Text>
        <Text style={styles.email}>{user?.email}</Text>
        <LevelBadge level={user?.level || 'iniciante'} size="lg" />
      </View>

      <View style={styles.section}>
        <Text style={styles.sectionTitle}>📊 Alterar Nível</Text>
        <View style={styles.levelRow}>
          {LEVELS.map((lvl) => (
            <TouchableOpacity
              key={lvl}
              style={[styles.levelBtn, selectedLevel === lvl && styles.levelBtnActive]}
              onPress={() => handleLevelChange(lvl)}
              disabled={savingLevel}
            >
              {savingLevel && selectedLevel === lvl ? (
                <ActivityIndicator size="small" color="#fff" />
              ) : (
                <Text style={[styles.levelBtnText, selectedLevel === lvl && styles.levelBtnTextActive]}>
                  {lvl === 'iniciante' ? '🌱 Iniciante' : lvl === 'intermediario' ? '📚 Interm.' : '🎓 Avançado'}
                </Text>
              )}
            </TouchableOpacity>
          ))}
        </View>
      </View>

      <View style={styles.section}>
        <Text style={styles.sectionTitle}>🔒 Alterar Senha</Text>
        <TextInput style={styles.input} placeholder="Senha atual" placeholderTextColor="#c0a090"
          secureTextEntry value={currentPw} onChangeText={setCurrentPw} />
        <TextInput style={styles.input} placeholder="Nova senha" placeholderTextColor="#c0a090"
          secureTextEntry value={newPw} onChangeText={setNewPw} />
        <TextInput style={styles.input} placeholder="Confirmar nova senha" placeholderTextColor="#c0a090"
          secureTextEntry value={confirmPw} onChangeText={setConfirmPw} />
        <TouchableOpacity style={[styles.button, savingPw && styles.buttonDisabled]}
          onPress={handlePasswordChange} disabled={savingPw}>
          <Text style={styles.buttonText}>{savingPw ? 'Alterando...' : 'Alterar Senha'}</Text>
        </TouchableOpacity>
      </View>

      <TouchableOpacity style={styles.logoutBtn} onPress={signOut}>
        <Text style={styles.logoutText}>🚪 Sair da conta</Text>
      </TouchableOpacity>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  scroll: { padding: 16, paddingBottom: 40 },
  profileHeader: { alignItems: 'center', marginBottom: 24, marginTop: 8 },
  avatar: { width: 72, height: 72, borderRadius: 36, backgroundColor: '#f5d5a0', justifyContent: 'center', alignItems: 'center', marginBottom: 12 },
  avatarText: { fontSize: 32 },
  username: { fontSize: 22, fontWeight: '700', color: '#8b2635' },
  email: { fontSize: 13, color: '#a07050', marginVertical: 4 },
  section: {
    backgroundColor: 'rgba(255,255,255,0.8)', borderRadius: 16, padding: 18,
    borderWidth: 1, borderColor: 'rgba(139,38,53,0.1)', marginBottom: 16,
  },
  sectionTitle: { fontSize: 16, fontWeight: '700', color: '#8b2635', marginBottom: 12 },
  levelRow: { flexDirection: 'row', gap: 8 },
  levelBtn: {
    flex: 1, padding: 10, borderRadius: 10, alignItems: 'center',
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)', backgroundColor: 'rgba(255,255,255,0.5)',
  },
  levelBtnActive: { backgroundColor: '#8b2635', borderColor: '#8b2635' },
  levelBtnText: { fontSize: 12, fontWeight: '700', color: '#8b2635' },
  levelBtnTextActive: { color: '#fff' },
  input: {
    backgroundColor: 'rgba(255,255,255,0.9)', borderRadius: 10,
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)',
    padding: 12, fontSize: 15, color: '#3d2010', marginBottom: 10,
  },
  button: { backgroundColor: '#8b2635', borderRadius: 10, padding: 12, alignItems: 'center', marginTop: 4 },
  buttonDisabled: { opacity: 0.6 },
  buttonText: { color: '#fff', fontWeight: '700', fontSize: 14 },
  logoutBtn: { alignItems: 'center', padding: 16, marginTop: 8 },
  logoutText: { color: '#a07050', fontWeight: '700', fontSize: 14 },
});
