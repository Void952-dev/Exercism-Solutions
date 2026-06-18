static class SavingsAccount
{
    public static float InterestRate(decimal balance)
    {
        if (balance<0){return 3.213f;}
        else if (balance<1000){return 0.5f;}
        else if (balance<5000){return 1.621f;}
        else {return 2.475f;}
    }
    
    public static decimal Interest(decimal balance) => balance * (decimal)InterestRate(balance)/100m;

    public static decimal AnnualBalanceUpdate(decimal balance) => balance + balance * (decimal)InterestRate(balance)/100;

    public static int YearsBeforeDesiredBalance(decimal balance, decimal targetBalance)
    {
        int x= 0;
        while(balance< targetBalance)
        {
            balance= AnnualBalanceUpdate(balance);
            x+=1;
        }
        return x;
    }
}
