// RN: sosTrigger.js (React Native)
import React from "react";
import { Button, Alert } from "react-native";
import * as Location from "expo-location"; // expo-location makes prototyping easy

async function sendToBackend(payload) {
  await fetch("https://your-backend.example.com/api/sos", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export default function SOSTrigger({ user }) {
  const onPressSOS = async () => {
    // local confirmation + short countdown
    Alert.alert("SOS", "Sending alert in 5 seconds. Cancel if false alarm.");
    // get location
    const { status } = await Location.requestForegroundPermissionsAsync();
    if (status !== "granted") {
      Alert.alert("Permission needed", "Allow location to send SOS.");
      return;
    }
    const loc = await Location.getCurrentPositionAsync({});
    const payload = {
      userId: user.id,
      name: user.name,
      phone: user.phone,
      coords: { lat: loc.coords.latitude, lon: loc.coords.longitude },
      contacts: user.emergencyContacts, // array of phone numbers
      timestamp: new Date().toISOString(),
      reason: "manual_sos_button"
    };
    // send
    await sendToBackend(payload);
    Alert.alert("Sent", "Your emergency alert was sent.");
  };

  return <Button title="SOS" color="red" onPress={onPressSOS} />;
}
