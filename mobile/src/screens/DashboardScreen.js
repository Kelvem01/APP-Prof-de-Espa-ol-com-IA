import React, { useState, useCallback } from 'react';
import {
  View, Text, TouchableOpacity, StyleSheet, ScrollView, RefreshControl,
} from 'react-native';
import { useAuth } from '../context/AuthContext';
import { useFocusEffect } from '@react-navigation/native';
import LevelBadge from '../components/LevelBadge';

export default function DashboardScreen({ navigation }) {
  const { user } = useAuth();
  const [stats, setStats] = useState({ exercises: 0, corrections: 0 });
  const [refreshing, setRefreshing] = useState(false);

  useFocusEffect(
    useCallback(() => {
      fetchStats();
    }, [])
  );

  const fetchStats = async () => {
    try {
      const res = await fetch('http://10.0.2.2:8000/dashboard', { redirect: 'follow' });
      const text = await res.text();
      const exMatch = text.match(/(\d+)\s*Exercícios/);
      const corMatch = text.match(/(\d+)\s*Correções/);
      setStats({
        exercises: exMatch ? parseInt(exMatch[1]) : 0,
        corrections: corMatch ? parseInt(corMatch[1]) : 0,
      });
    } catch {}
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await fetchStats();
    setRefreshing(false);
  };

  const cards = [
    { icon: '💬', title: 'Chat com Luna', desc: 'Converse e pratique espanhol naturalmente.', route: 'Chat', color: '#8b2635' },
    { icon: '✏️', title: 'Exercícios', desc: 'Gere exercícios personalizados.', route: 'Exercícios', color: '#8b2635' },
    { icon: '🔄', title: 'Tradução', desc: 'Traduza textos com explicações.', route: 'Translate', color: '#8b2635' },
    { icon: '📖', title: 'Dicionário', desc: 'Busque palavras em espanhol.', route: 'Dictionary', color: '#8b2635' },
  ];

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.scroll}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} colors={['#8b2635']} />}
    >
      <View style={styles.header}>
        <Text style={styles.greeting}>¡Hola, {user?.username}! 🌟</Text>
        <Text style={styles.subtitle}>Bem-vindo à sua jornada com o espanhol</Text>
      </View>

      <View style={styles.statsRow}>
        <View style={styles.statCard}>
          <Text style={styles.statValue}>{stats.exercises}</Text>
          <Text style={styles.statLabel}>Exercícios</Text>
        </View>
        <View style={styles.statCard}>
          <Text style={styles.statValue}>{stats.corrections}</Text>
          <Text style={styles.statLabel}>Correções</Text>
        </View>
        <View style={styles.statCard}>
          <LevelBadge level={user?.level || 'iniciante'} size="lg" />
          <Text style={styles.statLabel}>Nível</Text>
        </View>
      </View>

      <View style={styles.grid}>
        {cards.map((card, i) => (
          <TouchableOpacity key={i} style={styles.card}
            onPress={() => {
              if (card.route === 'Chat' || card.route === 'Exercícios') {
                navigation.navigate(card.route);
              } else {
                navigation.navigate(card.route);
              }
            }}
          >
            <Text style={styles.cardIcon}>{card.icon}</Text>
            <Text style={styles.cardTitle}>{card.title}</Text>
            <Text style={styles.cardDesc}>{card.desc}</Text>
          </TouchableOpacity>
        ))}
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#fdf6ec' },
  scroll: { padding: 16, paddingBottom: 32 },
  header: { marginBottom: 20, marginTop: 8 },
  greeting: { fontSize: 24, fontWeight: '700', color: '#8b2635' },
  subtitle: { fontSize: 14, color: '#a07050', marginTop: 4, letterSpacing: 0.5 },
  statsRow: { flexDirection: 'row', gap: 10, marginBottom: 20 },
  statCard: {
    flex: 1, backgroundColor: 'rgba(255,255,255,0.7)', borderRadius: 12,
    padding: 12, alignItems: 'center', borderWidth: 1, borderColor: 'rgba(139,38,53,0.08)',
  },
  statValue: { fontSize: 22, fontWeight: '700', color: '#8b2635' },
  statLabel: { fontSize: 10, color: '#a07050', fontWeight: '700', letterSpacing: 0.8, textTransform: 'uppercase', marginTop: 4 },
  grid: { gap: 12 },
  card: {
    backgroundColor: 'rgba(255,255,255,0.8)', borderRadius: 16, padding: 18,
    borderWidth: 1, borderColor: 'rgba(139,38,53,0.1)',
    shadowColor: '#8b2635', shadowOpacity: 0.04, shadowRadius: 10, elevation: 2,
  },
  cardIcon: { fontSize: 28, marginBottom: 8 },
  cardTitle: { fontSize: 16, fontWeight: '700', color: '#8b2635', marginBottom: 4 },
  cardDesc: { fontSize: 13, color: '#5a3a2a', lineHeight: 18 },
});
