import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { ActivityIndicator, View } from 'react-native';
import { useAuth } from '../context/AuthContext';

import LoginScreen from '../screens/LoginScreen';
import RegisterScreen from '../screens/RegisterScreen';
import DashboardScreen from '../screens/DashboardScreen';
import ChatScreen from '../screens/ChatScreen';
import ExerciseScreen from '../screens/ExerciseScreen';
import TranslateScreen from '../screens/TranslateScreen';
import DictionaryScreen from '../screens/DictionaryScreen';
import ProfileScreen from '../screens/ProfileScreen';

const Stack = createNativeStackNavigator();
const Tab = createBottomTabNavigator();

const screenOptions = {
  headerStyle: { backgroundColor: '#8b2635' },
  headerTintColor: '#fdf6ec',
  headerTitleStyle: { fontFamily: 'Playfair Display', fontWeight: '700' },
  contentStyle: { backgroundColor: '#fdf6ec' },
};

function TabIcon({ label }) {
  const icons = {
    Inicio: '📊',
    Chat: '💬',
    Exercícios: '✏️',
    Perfil: '⚙️',
  };
  return (
    <View style={{ alignItems: 'center' }}>
      <View style={{ fontSize: 20 }}>{icons[label] || '📄'}</View>
    </View>
  );
}

function MainTabs() {
  return (
    <Tab.Navigator
      screenOptions={({ route }) => ({
        ...screenOptions,
        tabBarIcon: () => <TabIcon label={route.name} />,
        tabBarActiveTintColor: '#8b2635',
        tabBarInactiveTintColor: '#a07050',
        tabBarStyle: {
          backgroundColor: '#fef9f2',
          borderTopColor: 'rgba(139,38,53,0.1)',
          paddingTop: 4,
          height: 60,
        },
        tabBarLabelStyle: {
          fontFamily: 'Lato',
          fontWeight: '700',
          fontSize: 11,
          letterSpacing: 0.05,
          marginBottom: 4,
        },
      })}
    >
      <Tab.Screen name="Inicio" component={DashboardScreen} />
      <Tab.Screen name="Chat" component={ChatScreen} />
      <Tab.Screen name="Exercícios" component={ExerciseScreen} />
      <Tab.Screen name="Perfil" component={ProfileScreen} />
    </Tab.Navigator>
  );
}

function AuthStack() {
  return (
    <Stack.Navigator screenOptions={{ ...screenOptions, headerShown: false }}>
      <Stack.Screen name="Login" component={LoginScreen} />
      <Stack.Screen name="Register" component={RegisterScreen} />
    </Stack.Navigator>
  );
}

export default function AppNavigator() {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center', backgroundColor: '#8b2635' }}>
        <ActivityIndicator size="large" color="#f5d5a0" />
      </View>
    );
  }

  return (
    <NavigationContainer>
      <Stack.Navigator screenOptions={{ headerShown: false }}>
        {user ? (
          <Stack.Screen name="Main" component={MainTabs} />
        ) : (
          <>
            <Stack.Screen name="Login" component={LoginScreen} />
            <Stack.Screen
              name="Register"
              component={RegisterScreen}
              options={{ headerShown: true, headerTitle: 'Criar Conta', ...screenOptions }}
            />
          </>
        )}
        <Stack.Screen
          name="Translate"
          component={TranslateScreen}
          options={{ headerShown: true, headerTitle: 'Tradução', ...screenOptions }}
        />
        <Stack.Screen
          name="Dictionary"
          component={DictionaryScreen}
          options={{ headerShown: true, headerTitle: 'Dicionário', ...screenOptions }}
        />
      </Stack.Navigator>
    </NavigationContainer>
  );
}
