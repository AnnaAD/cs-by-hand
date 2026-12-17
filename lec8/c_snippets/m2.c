int XARRAY[] = {10,15,20,15,30};

long long func(long long x) {
    long long sum = 0;
    for(long long i = 0; i < x; i++) {
        sum += XARRAY[i];
    }
    return sum;
}