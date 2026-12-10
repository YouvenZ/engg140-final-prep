// Echoes every character read by cin, marking typed tokens with \x01 ... \x02
// so the site generator can show a real console transcript with the input in bold.
#include <iostream>
#include <cstdio>
#include <cctype>
struct EchoBuf : std::streambuf {
    char c; std::streambuf* out; bool inTok = false;
    explicit EchoBuf(std::streambuf* o) : out(o) {}
    int underflow() override {
        int ch = std::getchar();
        if (ch == EOF) { if (inTok) { out->sputc('\x02'); inTok = false; } return traits_type::eof(); }
        c = (char)ch;
        if (std::isspace((unsigned char)c)) { if (inTok) { out->sputc('\x02'); inTok = false; } }
        else if (!inTok) { out->sputc('\x01'); inTok = true; }
        out->sputc(c);
        setg(&c, &c, &c + 1);
        return traits_type::to_int_type(c);
    }
};
static struct EchoInit { EchoInit() { std::cin.rdbuf(new EchoBuf(std::cout.rdbuf())); } } echo_init_instance;
