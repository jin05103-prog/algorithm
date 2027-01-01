from collections import deque

m, n = map(int, input().split())

farm = []
last_grown_tomato = deque()
young_tomato = 0

for i in range(n):
    line = list(map(int, input().split()))
    farm.append(line)
    for j in range(len(line)):
        if line[j] == 1:
            last_grown_tomato.append((i, j))
        elif line[j] == 0:
            young_tomato += 1

day = 0
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while last_grown_tomato and young_tomato > 0:

    for _ in range(len(last_grown_tomato)):
        r, c = last_grown_tomato.popleft()

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            # 농장 범위 검사
            if not (0 <= nr < n and 0 <= nc < m):
                continue

            # 익지 않은 토마토인지 검사
            if farm[nr][nc] == 0:

            # 토마토 익히기
                farm[nr][nc] = 1
            # 큐에 좌표 추가
                last_grown_tomato.append((nr, nc))
            # 남은 토마토 개수 감소
                young_tomato -= 1

    day += 1

if young_tomato == 0:
    print(day)
else:
    print(-1)
