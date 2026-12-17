long long func(long long x, long long y) {

    x = -5;

    while(x < 3) {
        x+=2;
        y-=1;
        x = x+y;
    }

    return x;
}