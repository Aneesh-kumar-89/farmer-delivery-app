import React, { useState } from 'react';
import { View, StyleSheet, ScrollView, Alert } from 'react-native';
import { TextInput, Button, Title, Paragraph, Card } from 'react-native-paper';
import { useNavigation, useRoute } from '@react-navigation/native';
import { useDispatch, useSelector } from 'react-redux';
import { login } from '../../store/slices/authSlice';
import { RootState, AppDispatch } from '../../store/store';
import apiClient from '../../services/apiClient';

const LoginScreen: React.FC = () => {
  const navigation = useNavigation();
  const route = useRoute();
  const dispatch = useDispatch<AppDispatch>();
  const { isLoading, error } = useSelector((state: RootState) => state.auth);

  const [email, setEmail] = useState('farmer@test.com'); // Pre-filled for testing
  const [password, setPassword] = useState('farmer123'); // Pre-filled for testing
  const [showPassword, setShowPassword] = useState(false);
  const [isConnecting, setIsConnecting] = useState(false);

  const role = (route.params as any)?.role || 'customer';

  const handleLogin = async () => {
    if (!email || !password) {
      Alert.alert('Error', 'Please fill in all fields');
      return;
    }

    setIsConnecting(true);
    try {
      // Test API connection first
      const healthCheck = await apiClient.healthCheck();
      console.log('API Health:', healthCheck);

      // Attempt login with your working backend
      const loginResult = await apiClient.login(email, password);
      console.log('Login successful:', loginResult);

      // Get user data
      const userData = await apiClient.getCurrentUser();
      console.log('User data:', userData);

      // Dispatch to Redux store
      await dispatch(login({ email, password })).unwrap();
      
      Alert.alert('Success', `Welcome ${userData.first_name}! Connected to backend successfully.`);
    } catch (error: any) {
      console.error('Login error:', error);
      const errorMessage = error.response?.data?.detail || error.message || 'Login failed';
      Alert.alert('Login Failed', `Backend connection error: ${errorMessage}`);
    } finally {
      setIsConnecting(false);
    }
  };

  const getRoleTitle = () => {
    switch (role) {
      case 'farmer':
        return 'Farmer Login';
      case 'delivery_agent':
        return 'Delivery Agent Login';
      default:
        return 'Customer Login';
    }
  };

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Title style={styles.title}>{getRoleTitle()}</Title>
        <Paragraph style={styles.subtitle}>
          Sign in to your account
        </Paragraph>
      </View>

      <Card style={styles.card}>
        <Card.Content style={styles.cardContent}>
          <TextInput
            label="Email"
            value={email}
            onChangeText={setEmail}
            mode="outlined"
            keyboardType="email-address"
            autoCapitalize="none"
            style={styles.input}
          />

          <TextInput
            label="Password"
            value={password}
            onChangeText={setPassword}
            mode="outlined"
            secureTextEntry={!showPassword}
            right={
              <TextInput.Icon
                icon={showPassword ? 'eye-off' : 'eye'}
                onPress={() => setShowPassword(!showPassword)}
              />
            }
            style={styles.input}
          />

          <Button
            mode="contained"
            onPress={handleLogin}
            loading={isLoading}
            disabled={isLoading}
            style={styles.loginButton}
            contentStyle={styles.buttonContent}
          >
            Sign In
          </Button>

          <View style={styles.linkContainer}>
            <Button
              mode="text"
              onPress={() => navigation.navigate('ForgotPassword' as never)}
              style={styles.linkButton}
            >
              Forgot Password?
            </Button>
          </View>

          <View style={styles.divider}>
            <Paragraph style={styles.dividerText}>Don't have an account?</Paragraph>
          </View>

          <Button
            mode="outlined"
            onPress={() => navigation.navigate('Register' as never, { role } as never)}
            style={styles.registerButton}
            contentStyle={styles.buttonContent}
          >
            Create Account
          </Button>
        </Card.Content>
      </Card>

      <View style={styles.footer}>
        <Button
          mode="text"
          onPress={() => navigation.goBack()}
          style={styles.backButton}
        >
          Back to Role Selection
        </Button>
      </View>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  header: {
    padding: 24,
    alignItems: 'center',
    marginTop: 60,
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#2E7D32',
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 16,
    color: '#666',
    textAlign: 'center',
  },
  card: {
    margin: 16,
    elevation: 4,
  },
  cardContent: {
    padding: 24,
  },
  input: {
    marginBottom: 16,
  },
  loginButton: {
    marginTop: 8,
    backgroundColor: '#4CAF50',
  },
  buttonContent: {
    paddingVertical: 8,
  },
  linkContainer: {
    alignItems: 'center',
    marginTop: 16,
  },
  linkButton: {
    marginTop: 8,
  },
  divider: {
    alignItems: 'center',
    marginVertical: 24,
  },
  dividerText: {
    color: '#666',
  },
  registerButton: {
    borderColor: '#4CAF50',
  },
  footer: {
    alignItems: 'center',
    padding: 24,
  },
  backButton: {
    marginTop: 16,
  },
});

export default LoginScreen;
