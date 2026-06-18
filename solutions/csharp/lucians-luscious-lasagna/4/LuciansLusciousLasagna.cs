class Lasagna
{
    public int ExpectedMinutesInOven() => 40;
    public int RemainingMinutesInOven(int a) => 40-a;
    public int PreparationTimeInMinutes(int b) => b*2;
    public int ElapsedTimeInMinutes(int a,int b) => (a*2)+b;
}
