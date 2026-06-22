import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

export default function MessageBubble({ role, content }) {
  const isLuna = role === 'assistant';

  return (
    <View style={[styles.wrapper, isLuna ? styles.wrapperLuna : styles.wrapperUser]}>
      {isLuna && <View style={styles.avatar}><Text style={styles.avatarText}>🌙</Text></View>}
      <View style={[styles.bubble, isLuna ? styles.bubbleLuna : styles.bubbleUser]}>
        <Text style={[styles.text, isLuna ? styles.textLuna : styles.textUser]}>
          {content}
        </Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  wrapper: { flexDirection: 'row', marginVertical: 4, alignItems: 'flex-end' },
  wrapperLuna: { justifyContent: 'flex-start' },
  wrapperUser: { justifyContent: 'flex-end' },
  avatar: {
    width: 32, height: 32, borderRadius: 16,
    backgroundColor: '#f5d5a0', justifyContent: 'center', alignItems: 'center',
    marginRight: 8,
  },
  avatarText: { fontSize: 16 },
  bubble: { maxWidth: '80%', padding: 12, borderRadius: 16 },
  bubbleLuna: {
    backgroundColor: '#8b2635', borderBottomLeftRadius: 4,
    shadowColor: '#8b2635', shadowOpacity: 0.2, shadowRadius: 6, elevation: 3,
  },
  bubbleUser: {
    backgroundColor: 'rgba(255,255,255,0.95)', borderBottomRightRadius: 4,
    borderWidth: 1, borderColor: 'rgba(139,38,53,0.15)',
    shadowColor: '#000', shadowOpacity: 0.06, shadowRadius: 4, elevation: 2,
  },
  text: { lineHeight: 22, fontSize: 14 },
  textLuna: { color: '#fff' },
  textUser: { color: '#3d2010' },
});
