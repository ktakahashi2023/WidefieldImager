#include <digitalWriteFast.h>
#define OUT_BLUE A5  //

void setup() {
  // put your setup code here, to run once:
  pinMode(OUT_BLUE, OUTPUT); // signal for blue LED

}

void loop() {
  // put your main code here, to run repeatedly:
    digitalWriteFast(OUT_BLUE,LOW);
   // delay(2000);
    //digitalWriteFast(OUT_BLUE,HIGH);
    //delay(2000);

}
