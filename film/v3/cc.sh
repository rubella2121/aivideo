set -e
python3 v3/compile.py
g++ -std=c++17 -fPIC -ffast-math -O3 -march=native -shared v3/stage.cpp -o v3/rig.so
