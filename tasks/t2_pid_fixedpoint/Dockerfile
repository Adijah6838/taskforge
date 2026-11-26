FROM gcc:13
WORKDIR /work
CMD ["bash", "-c", "g++ -std=c++17 -fsanitize=address,undefined -Wall -Werror -I/work/solution /work/solution/pid.cpp /work/tests/public/test_public.cpp /work/tests/hidden/test_hidden.cpp -o /tmp/test_runner && /tmp/test_runner"]
