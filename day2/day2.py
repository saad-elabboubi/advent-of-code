from collections import Counter

INPUT = "bgoorobbooorrborgovoroggvvgvrrorbgrrrrrbgbbgovbgrrgrrrrovgbrrorrgbrrbvbogvrorggbbbvbogrggvrogbbgrrvrgbggrbbvrbggbbrbgrvrvbbrbrrvvrbbbrvbrvgrgrrvgbgggrvgorrvorgrorgobgrrbrvbgvvobgorrrbrggbgogvrrbgrogvgvbbrorggrbogbvvrrrvvrbbrgrbrgobvgroggoorvororvbgbgbbobgvbrgbrrvovrrogvvrgrgrborvbrvbgrbggvobrbggvgvvrvgrrrvgvrrrgvgvrggrobvbrororvvbgbbbrrgrrrbgrrrborobrvbrrovrbrgrrborbggvvrrbvrorgobggorgrrvrgvvgoggbggbgobbvrrrbvggvrboborbgoooovbobrrrorgbovogogvvrrvvvrbbgvvvgvrvvgogbggrvrrooovoogvggrvorrbvrvgrrrgbrggrrrrbgovbgvrvvgbbrorbbrbgrggvgrvbvvbrbvrbbrgrgbrbrvvgovvbvvgbgrbrggvrrvrborvgrgggrbgvgvbboborgrogvrvrgooovbovrgvggvrrbbborbrvgbbvbrrbbrbgrbrvbgorgbbovggoggbrovgvbrvvvggrrbbrbrgvgvvobrbgrgrrgbvboorbbobbrvvvrrgrrrrogvvrvvvrvobbogrvboorbrbggvovbbbobbbrrgvvrvbobgorrrorrvrovbggroorrgbrbggggvrbrgvorrogvrbrrrvrvgbvvovgvgrgvrgvrrboobrggvgvroovrobvgbbgrgggrrrbrvrovvbgrgvogvvggvvrrvorvvgrgbvogrgrrvgbrvrrgorgorobrrgbvrgvvvrgvrvvrrrvoobo"


def solve(input: str):
    distance = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    yi = 0
    res = 0
    new_input = rearange(input)
    for char in new_input:
        yj = distance[char]
        if yj > yi:
            res += yj - yi
        else:
            res += 6 - abs(yj - yi)
        yi = yj
    return res


def rearange(input: str) -> str:
    order = ["r", "v", "b", "g", "y", "o"]
    char_dict = Counter(input)
    out = ""
    for char in order:
        if char in char_dict:
            out += char * char_dict[char]
    return out


print(rearange("rybryb"))
print(rearange("vrvbvg"))
assert solve("vrvbvg") == 33
assert solve("groovyyoyo") == 55
assert solve("roygbvroygbvroygbv") == 103

print(solve(INPUT))
