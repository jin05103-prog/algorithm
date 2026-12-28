countries = input().split()

country_dict = {
    name: i for i, name in enumerate(countries)
}

matches = []

for _ in range(6):
    a, b, w, d, l = input().split()

    matches.append((
        country_dict[a],
        country_dict[b],
        float(w),
        float(d),
        float(l)
    ))

points = [0] * 4
answer = [0.0] * 4


def dfs(idx, prob):
    # 발생할 수 없는 경기 결과는 탐색하지 않음
    if prob == 0:
        return

    # 6경기가 모두 끝난 경우
    if idx == 6:
        for i in range(4):
            higher = 0
            equal = 0

            for j in range(4):
                if points[j] > points[i]:
                    higher += 1
                elif points[j] == points[i]:
                    equal += 1

            # 자신보다 높은 팀이 2개 이상이면 탈락
            if higher >= 2:
                continue

            # 공동 순위를 고려한 진출 확률
            chance = min(1, (2 - higher) / equal)

            answer[i] += prob * chance

        return

    a, b, w, d, l = matches[idx]

    # 1. A 승리
    points[a] += 3
    dfs(idx + 1, prob * w)
    points[a] -= 3

    # 2. 무승부
    points[a] += 1
    points[b] += 1
    dfs(idx + 1, prob * d)
    points[a] -= 1
    points[b] -= 1

    # 3. B 승리
    points[b] += 3
    dfs(idx + 1, prob * l)
    points[b] -= 3


dfs(0, 1.0)

for p in answer:
    print(f"{p:.10f}")