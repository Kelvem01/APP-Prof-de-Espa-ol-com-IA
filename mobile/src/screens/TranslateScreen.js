import React, { useState } from 'react';
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet,
  ScrollView, ActivityIndicator, Alert,
} from 'react-native';
import { useAuth } from '../context/AuthContext';

export default function TranslateScreen() {
  const { user } = useAuth();
  const [direction, setDirection] = useState('pt_to_es');
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const translate = async () => {
    if (!text.trim()) { Alert.alert('Atenção', 'Digite um texto para traduzir.'); return; }
    setLoading(true);
    setResult(null);
    try {
      const formData = new FormData();
      formData.append('text', text.trim());
      formData.append('direction', direction);
      formData.append('level', user?.level || 'iniciante');

      const res = await fetch('http://10.0.2.2:8000/translate/', { method: 'POST', body: formData });
      const html = await res.text();

      const dirMatch = html.match(/<strong>([\s\S]*?)<\/strong>/);
      const resultMatch = html.match(/class="result-box">([\s\S]*?)<\/div>/);
      setResult({
        direction: dirMatch ? dirMatch[1].trim() : (direction === 'pt_to_es' ? 'Português → Espanhol' : 'Espanhol → Português'),
        translation: resultMatch ? resultMatch[1].trim() : 'Tradução indisponível',
      });
    } catch {
      Alert.alert('Erro', 'Não foi possível traduzir.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.scroll}>
      <View style={styles.directionRow}>
        <TouchableOpacity style={[styles.dirBtn, direction === 'pt_to_es' && styles.dirActive]}
          onPress={() => setDirection('pt_to_es')}>
          <Text style={[styles.dirText, direction === 'pt_to_es' && styles.dirTextActive]}>🇧🇷 PT → ES 🇪🇸</Text>
        </TouchableOpacity>
        <TouchableOpacity style={[styles.dirBtn, direction === 'es_to_pt' && styles.dirActive]}
          onPress={() => setDirection('es_to_pt')}>
          <Text style={[styles.dirText, direction === 'es_to_pt' && styles.dirTextActive]}>🇪🇸 ES → PT 🇧🇷</Text>
        </TouchableOpacity>
      </View>

      <TextInput style={[styles.input, styles.textArea]}
        placeholder="Digite o texto aqui..."
        placeholderTextColor="#c0a090" multiline value={text}
        onChangeText={setText} />

      <TouchableOpacity style={styles.button} onPress={translate} disabled={loading}>
        {loading ? <ActivityIndicator color="#fff" /> : <Text style={styles.buttonText}>🔄 Traduzir e Explicar</Text>}
      </TouchableOpacity>

      {result && (
        <View style={styles.resultCard}>
          <Text style={styles.dirLabel}>{result.direction}</Text>
          <View style={styles.resultBox}>
            <Text style={styles.resultText}>{result.translation}</Text>
          </View>
        </View>
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  scroll: { padding: 16, paddingBottom: 40 },
  directionRow: { flexDirection: 'row', gap: 10, marginBottom: 16 },
  dirBtn: {
    flex: 1, padding: 12, borderRadius: 10, alignItems: 'center',
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)', backgroundColor: 'rgba(255,255,255,0.6)',
  },
  dirActive: { backgroundColor: '#8b2635', borderColor: '#8b2635' },
  dirText: { fontSize: 13, fontWeight: '700', color: '#8b2635' },
  dirTextActive: { color: '#fff' },
  input: {
    backgroundColor: 'rgba(255,255,255,0.9)', borderRadius: 10,
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)',
    padding: 12, fontSize: 15, color: '#3d2010',
  },
  textArea: { minHeight: 120, textAlignVertical: 'top', marginBottom: 12 },
  button: { backgroundColor: '#8b2635', borderRadius: 10, padding: 13, alignItems: 'center', marginBottom: 16 },
  buttonText: { color: '#fff', fontWeight: '700', fontSize: 15 },
  resultCard: { marginTop: 8 },
  dirLabel: { fontSize: 13, color: '#a07050', fontWeight: '700', marginBottom: 8 },
  resultBox: {
    backgroundColor: '#fff8f0', borderRadius: 12, padding: 16,
    borderLeftWidth: 4, borderLeftColor: '#8b2635',
  },
  resultText: { fontSize: 14, color: '#3d2010', lineHeight: 22 },
});
