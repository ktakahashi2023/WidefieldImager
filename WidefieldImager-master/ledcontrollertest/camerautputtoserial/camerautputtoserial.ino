#include <digitalWriteFast.h>
bool strobeOn = false;
#define IN_STROBE A2 
void setup() {
  Serial.begin(1000000);
  // put your setup code here, to run once:
 pinMode(IN_STROBE, INPUT); 
}

void loop() {
  // put your main code here, to run repeatedly:
strobeOn = digitalReadFast(IN_STROBE);
Serial.println(strobeOn);
}
