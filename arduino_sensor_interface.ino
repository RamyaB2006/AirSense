const int mq135 = A0;
const int uv = A1;

void setup()
{
  Serial.begin(9600);
}

void loop()
{
  int air = analogRead(mq135);
  int uvValue = analogRead(uv);

  Serial.print("Air:");
  Serial.print(air);

  Serial.print(",");

  Serial.print("UV:");
  Serial.println(uvValue);

  delay(1000);
}