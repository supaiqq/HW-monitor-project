/*
Этот скетч получает данные в формате:
#data1;data2;data3 ... data[DATA_SIZE]*
и записывает их в String data[DATA_SIZE]
только в случае если данных >=нужное количество
и если они начинаюится на # и кончаюится на *
*/

#include <GyverOLED.h>
GyverOLED<SSD1306_128x64, OLED_NO_BUFFER> oled;

const int DATA_SIZE = 10;
const int MIN_DRAW_INTERVAL = 1000; //milliseconds
String data[DATA_SIZE] = {"1","1","1","1","1","1","1","1","1","1"};


void setup() {
  Serial.begin(9600);
  oled.init();
  oled.clear();  
}

unsigned long lastMillis = 0;
void draw_data(String data[DATA_SIZE])
{
  if((millis()-lastMillis)<MIN_DRAW_INTERVAL)
    return;
  lastMillis = millis();
  oled.clear();
  oled.setScale(2);

  oled.setCursor(0, 0);
  oled.print("CPU:");

  oled.setCursor(64, 0);
  oled.print("GPU:");

  oled.setScale(1);

  oled.setCursor(0, 2);
  oled.print(data[0]);

  oled.setCursor(64, 2);
  oled.print(data[4]);

  oled.setCursor(0, 3);
  oled.print(data[3]+"%");
  

  oled.setCursor(64, 3);
  oled.print(data[7]+"%");
  

  oled.setCursor(0, 4);
  oled.print(data[2]+" MHz");

  oled.setCursor(64, 4);
  oled.print(data[5]+" MHz");

  oled.setScale(2);
  oled.setCursor(0, 6);
  oled.print(data[1]+" C");

  oled.setCursor(64, 6);
  oled.print(data[6]+" C");
}

void loop() {
  static String rawdata[DATA_SIZE];
  static String elem = "";
  static int elem_count = 0;
  static bool isReading = false;

  while (Serial.available()) {
    char c = Serial.read();

    if(c=='$')
    {
      Serial.println("");
      for (int i = 0; i < DATA_SIZE; i++) {
        Serial.println(data[i]);
      }
    }

    if (c == '#') {
      isReading = true;
      elem = "";
      elem_count = 0;
      continue;
    }

    if (c == '*') {
      // записать последний элемент который не заканчивается на ;
      if (elem_count < DATA_SIZE) {
        rawdata[elem_count] = elem;
        elem_count++;
      }

      // если получили все 12 данных копируем
      if (elem_count == DATA_SIZE) {
        for (int i = 0; i < DATA_SIZE; i++) {
          data[i] = rawdata[i];
        }
      }

      isReading = false;
      break;
    }

    if (isReading) {
      if (c == ';') {
        if (elem_count < DATA_SIZE) {
          rawdata[elem_count] = elem;
          elem_count++;
        }
        elem = "";
      } else {
        elem += c;
      }
    }
  }
  draw_data(data);
}
