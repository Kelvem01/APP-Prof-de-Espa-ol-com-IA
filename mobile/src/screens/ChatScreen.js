import React, { useState, useRef, useEffect } from 'react';
import {
  View, Text, TextInput, TouchableOpacity, StyleSheet,
  FlatList, KeyboardAvoidingView, Platform, ActivityIndicator,
} from 'react-native';
import MessageBubble from '../components/MessageBubble';
import LevelBadge from '../components/LevelBadge';
import { useAuth } from '../context/AuthContext';

const LEVELS = [
  { key: 'iniciante', label: '🌱 Iniciante' },
  { key: 'intermediario', label: '📚 Interm.' },
  { key: 'avancado', label: '🎓 Avançado' },
];

export default function ChatScreen() {
  const { user } = useAuth();
  const [messages, setMessages] = useState([
    { role: 'assistant', content: '¡Hola! Soy la Profesora Luna 🌙✨ Estou aqui para te ajudar a dominar o espanhol! ¿Por dónde empezamos? 🇪🇸' },
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [level, setLevel] = useState(user?.level || 'iniciante');
  const [showLevels, setShowLevels] = useState(false);
  const flatList = useRef(null);

  const send = async () => {
    if (!input.trim()) return;
    const msg = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: msg }]);
    setLoading(true);

    try {
      const formData = new FormData();
      formData.append('message', msg);
      formData.append('history', JSON.stringify(messages));
      formData.append('level', level);

      const res = await fetch('http://10.0.2.2:8000/chat/', { method: 'POST', body: formData });
      const text = await res.text();

      const replyMatch = text.match(/class="msg-luna">([\s\S]*?)<\/div>/);
      if (replyMatch) {
        setMessages(prev => [...prev, { role: 'assistant', content: replyMatch[1].trim() }]);
      } else {
        setMessages(prev => [...prev, { role: 'assistant', content: 'Desculpe, não entendi. Pode repetir? 🤔' }]);
      }
    } catch {
      setMessages(prev => [...prev, { role: 'assistant', content: '❌ Erro de conexão com o servidor.' }]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (flatList.current) {
      setTimeout(() => flatList.current.scrollToEnd({ animated: true }), 100);
    }
  }, [messages]);

  return (
    <KeyboardAvoidingView style={styles.container} behavior={Platform.OS === 'ios' ? 'padding' : null} keyboardVerticalOffset={90}>
      <TouchableOpacity style={styles.levelSelector} onPress={() => setShowLevels(!showLevels)}>
        <LevelBadge level={level} />
        <Text style={styles.levelArrow}>▼</Text>
      </TouchableOpacity>

      {showLevels && (
        <View style={styles.levelPicker}>
          {LEVELS.map(l => (
            <TouchableOpacity key={l.key} style={styles.levelOption}
              onPress={() => { setLevel(l.key); setShowLevels(false); }}>
              <Text style={[styles.levelOptionText, level === l.key && styles.levelOptionActive]}>{l.label}</Text>
            </TouchableOpacity>
          ))}
        </View>
      )}

      <FlatList
        ref={flatList}
        data={messages}
        keyExtractor={(_, i) => String(i)}
        renderItem={({ item }) => <MessageBubble role={item.role} content={item.content} />}
        contentContainerStyle={styles.msgList}
        onContentSizeChange={() => flatList.current?.scrollToEnd({ animated: true })}
      />

      {loading && (
        <View style={styles.loadingRow}>
          <ActivityIndicator size="small" color="#8b2635" />
          <Text style={styles.loadingText}>Luna está pensando...</Text>
        </View>
      )}

      <View style={styles.inputRow}>
        <TextInput style={styles.input}
          placeholder="Escreva em português ou español..."
          placeholderTextColor="#c0a090"
          value={input} onChangeText={setInput}
          onSubmitEditing={send} returnKeyType="send"
        />
        <TouchableOpacity style={styles.sendBtn} onPress={send} disabled={loading || !input.trim()}>
          <Text style={styles.sendText}>→</Text>
        </TouchableOpacity>
      </View>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  levelSelector: { flexDirection: 'row', alignItems: 'center', padding: 10, paddingHorizontal: 16, gap: 6 },
  levelArrow: { fontSize: 10, color: '#8b2635' },
  levelPicker: {
    backgroundColor: '#fff', marginHorizontal: 16, borderRadius: 10,
    borderWidth: 1, borderColor: 'rgba(139,38,53,0.15)', overflow: 'hidden',
  },
  levelOption: { padding: 12, borderBottomWidth: 1, borderBottomColor: 'rgba(139,38,53,0.08)' },
  levelOptionText: { fontSize: 14, color: '#5a3a2a' },
  levelOptionActive: { color: '#8b2635', fontWeight: '700' },
  msgList: { padding: 16, flexGrow: 1 },
  loadingRow: { flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 8, paddingVertical: 8 },
  loadingText: { fontSize: 12, color: '#8b2635', fontStyle: 'italic' },
  inputRow: { flexDirection: 'row', padding: 10, gap: 8, backgroundColor: '#fef9f2', borderTopWidth: 1, borderTopColor: 'rgba(139,38,53,0.1)' },
  input: {
    flex: 1, backgroundColor: '#fff', borderRadius: 10,
    borderWidth: 1.5, borderColor: 'rgba(139,38,53,0.2)',
    paddingHorizontal: 14, paddingVertical: 10, fontSize: 15, color: '#3d2010',
  },
  sendBtn: { width: 44, height: 44, borderRadius: 10, backgroundColor: '#8b2635', justifyContent: 'center', alignItems: 'center' },
  sendText: { color: '#fff', fontSize: 20, fontWeight: '700' },
});
