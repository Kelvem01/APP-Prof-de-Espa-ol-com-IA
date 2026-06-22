import React, { useState } from 'react';
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet,
  ScrollView, ActivityIndicator, Alert,
} from 'react-native';
import { useAuth } from '../context/AuthContext';

const TOPICS = [
  'Verbos no presente (ser/estar)', 'Vocabulário de viagem',
  'Presente do subjuntivo', 'Expressões idiomáticas',
  'Comida e restaurante', 'Passado (pretérito indefinido)',
];

export default function ExerciseScreen() {
  const { user } = useAuth();
  const [selectedTopic, setSelectedTopic] = useState(TOPICS[0]);
  const [customTopic, setCustomTopic] = useState('');
  const [exercise, setExercise] = useState('');
  const [answers, setAnswers] = useState('');
  const [correction, setCorrection] = useState('');
  const [loading, setLoading] = useState(false);
  const [correcting, setCorrecting] = useState(false);

  const generate = async () => {
    const topic = customTopic.trim() || selectedTopic;
    setLoading(true);
    setExercise(''); setCorrection(''); setAnswers('');
    try {
      const formData = new FormData();
      formData.append('action', 'generate');
      formData.append('topic', topic);
      formData.append('level', user?.level || 'iniciante');

      const res = await fetch('http://10.0.2.2:8000/exercise/', { method: 'POST', body: formData });
      const text = await res.text();

      const match = text.match(/class="result-box">([\s\S]*?)<\/div>/);
      if (match) setExercise(match[1].trim());
      else setExercise(text.substring(0, 500));
    } catch {
      Alert.alert('Erro', 'Não foi possível gerar o exercício.');
    } finally {
      setLoading(false);
    }
  };

  const correct = async () => {
    if (!answers.trim()) { Alert.alert('Atenção', 'Digite suas respostas.'); return; }
    setCorrecting(true);
    try {
      const formData = new FormData();
      formData.append('action', 'correct');
      formData.append('exercise_content', exercise);
      formData.append('answers', answers);
      formData.append('level', user?.level || 'iniciante');

      const res = await fetch('http://10.0.2.2:8000/exercise/', { method: 'POST', body: formData });
      const text = await res.text();

      const match = text.match(/class="result-box">([\s\S]*?)<\/div>/g);
      if (match && match.length > 1) setCorrection(match[1].trim());
      else setCorrection(text.substring(0, 500));
    } catch {
      Alert.alert('Erro', 'Não foi possível corrigir.');
    } finally {
      setCorrecting(false);
    }
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.scroll}>
      <TouchableOpacity style={styles.topicSelector} onPress={() => {
        const idx = TOPICS.indexOf(selectedTopic);
        setSelectedTopic(TOPICS[(idx + 1) % TOPICS.length]);
      }}>
        <Text style={styles.topicLabel}>Tema: {selectedTopic}</Text>
        <Text style={styles.topicHint}>Toque para trocar</Text>
      </TouchableOpacity>

      <TextInput style={styles.input} placeholder="Ou digite seu próprio tema"
        placeholderTextColor="#c0a090" value={customTopic} onChangeText={setCustomTopic} />

      <TouchableOpacity style={styles.button} onPress={generate} disabled={loading}>
        {loading ? <ActivityIndicator color="#fff" /> : <Text style={styles.buttonText}>🎲 Gerar Exercício</Text>}
      </TouchableOpacity>

      {exercise ? (
        <>
          <View style={styles.resultBox}>
            <Text style={styles.resultText}>{exercise}</Text>
          </View>

          <Text style={styles.sectionTitle}>📬 Suas respostas</Text>
          <TextInput style={[styles.input, styles.textArea]}
            placeholder="1. Soy estudiante&#10;2. Ella está cansada..."
            placeholderTextColor="#c0a090" multiline value={answers}
            onChangeText={setAnswers} />

          <TouchableOpacity style={[styles.button, styles.correctBtn]}
            onPress={correct} disabled={correcting}>
            {correcting ? <ActivityIndicator color="#fff" /> : <Text style={styles.buttonText}>✅ Corrigir</Text>}
          </TouchableOpacity>
        </>
      ) : null}

      {correction ? (
        <View style={[styles.resultBox, styles.correctionBox]}>
          <Text style={styles.correctionTitle}>📊 Correção da Luna</Text>
          <Text style={styles.resultText}>{correction}</Text>
        </View>
      ) : null}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  scroll: { padding: 16, paddingBottom: 40 },
  topicSelector: {
    backgroundColor: 'rgba(255,255,255,0.8)', borderRadius: 12, padding: 14,
    borderWidth: 1, borderColor: 'rgba(139,38,53,0.1)', marginBottom: 10,
  },
  topicLabel: { fontSize: 15, fontWeight: '700', color: '#8b2635' },
  topicHint: { fontSize: 11, color: '#a07050', marginTop: 2 },
  input: {
    backgroundColor: 'rgba(255,255,255,0.9)', borderRadius: 10,
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)',
    padding: 12, fontSize: 15, color: '#3d2010', marginBottom: 10,
  },
  textArea: { minHeight: 100, textAlignVertical: 'top' },
  button: {
    backgroundColor: '#8b2635', borderRadius: 10, padding: 13,
    alignItems: 'center', marginBottom: 16,
  },
  correctBtn: { backgroundColor: '#2d6a4f' },
  buttonText: { color: '#fff', fontWeight: '700', fontSize: 15 },
  sectionTitle: { fontSize: 16, fontWeight: '700', color: '#8b2635', marginVertical: 8 },
  resultBox: {
    backgroundColor: '#fff8f0', borderRadius: 12, padding: 16,
    borderLeftWidth: 4, borderLeftColor: '#8b2635', marginBottom: 16,
  },
  correctionBox: { borderLeftColor: '#2d6a4f' },
  correctionTitle: { fontSize: 15, fontWeight: '700', color: '#2d6a4f', marginBottom: 8 },
  resultText: { fontSize: 14, color: '#3d2010', lineHeight: 22 },
});
