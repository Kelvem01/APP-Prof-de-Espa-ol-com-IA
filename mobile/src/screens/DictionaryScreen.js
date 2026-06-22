import React, { useState } from 'react';
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet,
  ScrollView, ActivityIndicator, Alert,
} from 'react-native';

export default function DictionaryScreen() {
  const [word, setWord] = useState('');
  const [context, setContext] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const search = async () => {
    if (!word.trim()) { Alert.alert('Atenção', 'Digite uma palavra para buscar.'); return; }
    setLoading(true);
    setResult(null);
    try {
      const formData = new FormData();
      formData.append('word', word.trim());
      formData.append('context', context.trim());

      const res = await fetch('http://10.0.2.2:8000/dictionary/', { method: 'POST', body: formData });
      const html = await res.text();

      const wordMatch = html.match(/📌 (.*?)<\/h/);
      const entryMatch = html.match(/class="result-box">([\s\S]*?)<\/div>/);
      setResult({
        word: wordMatch ? wordMatch[1].trim() : word.trim(),
        entry: entryMatch ? entryMatch[1].trim() : 'Entrada não encontrada.',
      });
    } catch {
      Alert.alert('Erro', 'Não foi possível buscar a palavra.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.scroll}>
      <View style={styles.card}>
        <Text style={styles.label}>Palavra em espanhol</Text>
        <TextInput style={styles.input}
          placeholder="ex: quedar, madrugada, añoranza..."
          placeholderTextColor="#c0a090" value={word}
          onChangeText={setWord} autoCapitalize="none"
          onSubmitEditing={search} returnKeyType="search"
        />

        <Text style={styles.label}>Contexto (opcional)</Text>
        <TextInput style={styles.input}
          placeholder="ex: 'Me quedé en casa'"
          placeholderTextColor="#c0a090" value={context}
          onChangeText={setContext} autoCapitalize="none"
        />

        <TouchableOpacity style={styles.button} onPress={search} disabled={loading}>
          {loading ? <ActivityIndicator color="#fff" /> : <Text style={styles.buttonText}>📖 Buscar no Dicionário</Text>}
        </TouchableOpacity>
      </View>

      {result && (
        <View style={styles.resultCard}>
          <Text style={styles.wordTitle}>📌 {result.word}</Text>
          <View style={styles.resultBox}>
            <Text style={styles.resultText}>{result.entry}</Text>
          </View>
        </View>
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  scroll: { padding: 16, paddingBottom: 40 },
  card: {
    backgroundColor: 'rgba(255,255,255,0.8)', borderRadius: 16, padding: 18,
    borderWidth: 1, borderColor: 'rgba(139,38,53,0.1)',
    shadowColor: '#8b2635', shadowOpacity: 0.04, shadowRadius: 10, elevation: 2,
  },
  label: { fontSize: 11, fontWeight: '700', color: '#8b2635', letterSpacing: 0.8, textTransform: 'uppercase', marginBottom: 6, marginTop: 8 },
  input: {
    backgroundColor: 'rgba(255,255,255,0.9)', borderRadius: 10,
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)',
    padding: 12, fontSize: 15, color: '#3d2010', marginBottom: 4,
  },
  button: { backgroundColor: '#8b2635', borderRadius: 10, padding: 13, alignItems: 'center', marginTop: 12 },
  buttonText: { color: '#fff', fontWeight: '700', fontSize: 15 },
  resultCard: { marginTop: 16 },
  wordTitle: { fontSize: 20, fontWeight: '700', color: '#8b2635', marginBottom: 8 },
  resultBox: {
    backgroundColor: '#fff8f0', borderRadius: 12, padding: 16,
    borderLeftWidth: 4, borderLeftColor: '#8b2635',
  },
  resultText: { fontSize: 14, color: '#3d2010', lineHeight: 22 },
});
