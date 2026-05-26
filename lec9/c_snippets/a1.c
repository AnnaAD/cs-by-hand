long long func(long long x, long long y) {

    if(x < 14) {
        x -= 3;
        y = y - x;
    }

    return y;
}