#include <DHT.h>
#include <LiquidCrystal_I2C.h>

const int pinoBomba = 2;
const int pinoVentilador = 4;
const int pinoDHT = 3;
const int pinoHumidadeSolo = A1;
const int pinoPot = A0;
const int pinoSelenoide = 5;
const int pinoLDR = A2;
const int pinoLampada = 6;

DHT dht(pinoDHT, DHT11);
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  dht.begin();

  pinMode(pinoBomba, OUTPUT);
  pinMode(pinoVentilador, OUTPUT);
  pinMode(pinoSelenoide, OUTPUT);
  pinMode(pinoLampada, OUTPUT);

  digitalWrite(pinoBomba, LOW);
  digitalWrite(pinoVentilador, LOW);
  digitalWrite(pinoSelenoide, LOW);
  digitalWrite(pinoLampada, LOW);

  lcd.init();
  lcd.backlight();

  lcd.setCursor(0, 0);
  lcd.print("Estufa Inteligente");
  delay(2000);
  lcd.clear();
}

void loop() {

  // ===== TEMPERATURA =====
  float temperatura = dht.readTemperature();

  if (isnan(temperatura)) {
    lcd.setCursor(0, 0);
    lcd.print("Erro no sensor");
    return;
  }

  // ===== HUMIDADE DO SOLO =====
  int valorPot = analogRead(pinoPot);
  int humidadeSolo = map(valorPot, 0, 1023, 0, 100);

  // ===== LDR =====
  int valorLDR = analogRead(pinoLDR);

  // ===== DISPLAY =====
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("T:");
  lcd.print(temperatura);
  lcd.print("C ");

  lcd.print("S:");
  lcd.print(humidadeSolo);
  lcd.print("%");

  // ===== CONTROLE VENTILADOR =====
  if (temperatura > 30) {
    digitalWrite(pinoVentilador, HIGH);
  } else {
    digitalWrite(pinoVentilador, LOW);
  }

  // ===== CONTROLE BOMBA + SOLENOIDE =====
  if (humidadeSolo < 30) { // Solo seco
    digitalWrite(pinoBomba, HIGH);
    digitalWrite(pinoSelenoide, HIGH);
  } else {
    digitalWrite(pinoBomba, LOW);
    digitalWrite(pinoSelenoide, LOW);
  }

  // ===== CONTROLE LUZ =====
  if (valorLDR < 130) {
    digitalWrite(pinoLampada, HIGH);
  } else {
    digitalWrite(pinoLampada, LOW);
  }

  // ===== STATUS =====
  lcd.setCursor(0, 1);
  
  if (temperatura > 30) {
    lcd.print("Vent:ON ");
  } else {
    lcd.print("Vent:OFF ");
  }

  if (humidadeSolo < 30) {
    lcd.print("B:ON ");
  } else {
    lcd.print("B:OFF ");
  }

  if (valorLDR < 130) {
    lcd.print("L:ON");
  } else {
    lcd.print("L:OFF");
  }

  delay(1000);
}