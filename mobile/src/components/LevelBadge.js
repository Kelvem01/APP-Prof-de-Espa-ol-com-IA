import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

const COLORS = {
  iniciante: { bg: '#d4edda', text: '#155724' },
  intermediario: { bg: '#fff3cd', text: '#856404' },
  avancado: { bg: '#f8d7da', text: '#721c24' },
};

export default function LevelBadge({ level, size = 'sm' }) {
  const colors = COLORS[level] || COLORS.iniciante;
  const isLg = size === 'lg';

  return (
    <View style={[styles.badge, { backgroundColor: colors.bg }, isLg && styles.badgeLg]}>
      <Text style={[styles.text, { color: colors.text }, isLg && styles.textLg]}>
        {level}
      </Text>
    </View>
  );
}

const styles = StyleSheet.create({
  badge: {
    paddingHorizontal: 10, paddingVertical: 3,
    borderRadius: 20, alignSelf: 'flex-start',
  },
  badgeLg: { paddingHorizontal: 16, paddingVertical: 6 },
  text: { fontSize: 11, fontWeight: '700', letterSpacing: 0.8, textTransform: 'uppercase' },
  textLg: { fontSize: 14 },
});
