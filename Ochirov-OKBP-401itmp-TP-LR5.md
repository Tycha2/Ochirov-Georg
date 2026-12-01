# Отчёт: Лабораторный практикум 5 Технология программирования


## Задание 1. Пропускная способность записи

```python
networks = {
    "Ethereum": 30,
    "Binance Smart Chain": 160,
    "Solana": 50000
}

def transactions_per_hour(networks):
    result = {}

    for name, tps in networks.items():
        result[name] = tps * 3600

    leader = max(result, key=result.get)
    return result, leader

result, leader = transactions_per_hour(networks)

for name, tph in result.items():
    print(f"{name}: {tph:,} транзакций/час")

print(f"Лидер: {leader}")
```

**Результат:**

```text
Ethereum: 108,000 транзакций/час
Binance Smart Chain: 576,000 транзакций/час
Solana: 180,000,000 транзакций/час
Лидер: Solana
```

## Задание 2. Соотношение операций чтения к записи

```python
def read_operations(writes):
    minimum = writes * 100
    maximum = writes * 10000
    return minimum, maximum

writes = 500
minimum, maximum = read_operations(writes)

print(f"Записей в секунду: {writes}")
print(f"Минимум чтений/с: {minimum:,}")
print(f"Максимум чтений/с: {maximum:,}")
```

**Результат:**

```text
Записей в секунду: 500
Минимум чтений/с: 50,000
Максимум чтений/с: 5,000,000
```

## Задание 3. Простейший блокчейн из блоков

```python
import hashlib

class Block:
    def __init__(self, index, data, prev_hash):
        self.index = index
        self.data = data
        self.prev_hash = prev_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        value = str(self.index) + self.data + self.prev_hash
        return hashlib.sha256(value.encode()).hexdigest()

chain = []

genesis_block = Block(0, "Genesis block", "0")
chain.append(genesis_block)

block1 = Block(1, "Transaction 1", chain[-1].hash)
chain.append(block1)

block2 = Block(2, "Transaction 2", chain[-1].hash)
chain.append(block2)

for block in chain:
    print(
        f"Блок {block.index}: "
        f"hash={block.hash} "
        f"prev={block.prev_hash}"
    )
```

**Результат:**

```text
Блок 0: hash=3cd096038960c2d77357f1d7782c000999b4227c03a4de9def954267a633986e prev=0
Блок 1: hash=5c84cdd8cbfbd5cabdf132a9259f0245fa0efc81977b564a98bd027256cca779 prev=3cd096038960c2d77357f1d7782c000999b4227c03a4de9def954267a633986e
Блок 2: hash=0bb85a1e6fa071ac3584fd324f7b11a3a2ed4c56333433320320aa50bf9616ae prev=5c84cdd8cbfbd5cabdf132a9259f0245fa0efc81977b564a98bd027256cca779
```

## Задание 4. Хеширование SHA-256

```python
import hashlib

def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

text = "blockchain"
hash_value = sha256_hash(text)

print(f"SHA-256('{text}') =")
print(hash_value)
```

**Результат:**

```text
SHA-256('blockchain') =
ef7797e13d3a75526946a3bcf00daec9fc9c9c4d51ddc7cc5df888f74dd434d1
```

## Задание 5. Proof-of-Work

```python
import hashlib

def mine_block(data, difficulty):
    prefix = "0" * difficulty
    nonce = 0

    while True:
        hash_value = hashlib.sha256((data + str(nonce)).encode()).hexdigest()

        if hash_value.startswith(prefix):
            return nonce, hash_value

        nonce += 1

data = "block1"
difficulty = 4
nonce, hash_value = mine_block(data, difficulty)

print(f"difficulty={difficulty}, nonce={nonce}")
print(f"hash={hash_value}")
```

**Результат:**

```text
difficulty=4, nonce=52533
hash=00005d679a4732611132fb28f8cbc90cc513f51a35efca8a6a25bfdab2bf7e69
```

## Задание 6. Корень дерева Меркла

```python
import hashlib

def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()

def merkle_root(transactions):
    level = [sha256(transaction) for transaction in transactions]

    while len(level) > 1:
        if len(level) % 2 != 0:
            level.append(level[-1])

        next_level = []

        for i in range(0, len(level), 2):
            combined = level[i] + level[i + 1]
            next_level.append(sha256(combined))

        level = next_level

    return level

transactions = ["tx1", "tx2", "tx3", "tx4"]
root = merkle_root(transactions)

print(f"Merkle root: {root}")
```

**Результат:**

```text
Merkle root: 773bc304a3b0a626a520a8d6eacc36809ac18c0b174f3ff3cdaf0a4e9c64433d
```

## Задание 7. Вероятность «Атаки 51%»

```python
def is_51_attack_risk(share):
    return share > 0.5

shares = [0.3, 0.51, 0.49, 0.6]

for share in shares:
    if is_51_attack_risk(share):
        print(f"Доля мощности {share:.0%}: УГРОЗА (атака 51%)")
    else:
        print(f"Доля мощности {share:.0%}: безопасно")
```

**Результат:**

```text
Доля мощности 30%: безопасно
Доля мощности 51%: УГРОЗА (атака 51%)
Доля мощности 49%: безопасно
Доля мощности 60%: УГРОЗА (атака 51%)
```

## Задание 8. Tangle (DAG)

```python
import random

random.seed(42)

def create_tangle(number_of_transactions):
    tangle = []

    for i in range(number_of_transactions):
        if i < 2:
            approvals = []
        else:
            approvals = random.sample(range(i), 2)

        tangle.append(approvals)

    return tangle

tangle = create_tangle(6)

for i, approvals in enumerate(tangle):
    if not approvals:
        print(f"Транзакция {i} подтверждает: — (начальная)")
    else:
        print(f"Транзакция {i} подтверждает: {approvals}")
```

**Результат:**

```text
Транзакция 0 подтверждает: — (начальная)
Транзакция 1 подтверждает: — (начальная)
Транзакция 2 подтверждает:[0][1]
Транзакция 3 подтверждает:[1][2]
Транзакция 4 подтверждает:[0][1]
Транзакция 5 подтверждает:[0][1]
```

## Задание 9. Время подтверждения в IOTA

```python
def confirmation_time(k, n):
    return k / n

k = 1000
transactions = [1000][10][100]

for n in transactions:
    time_value = confirmation_time(k, n)
    print(f"n={n} транзакций -> время подтверждения = {time_value:.2f} усл.ед.")
```

**Результат:**

```text
n= 10 транзакций -> время подтверждения = 100.00 усл.ед.
n= 100 транзакций -> время подтверждения = 10.00 усл.ед.
n=1000 транзакций -> время подтверждения = 1.00 усл.ед.
```

## Задание 10. Мини-индексатор

```python
def get_address_data(transactions, address):
    address_transactions = [
        transaction
        for transaction in transactions
        if transaction == address or transaction == address[1]
    ]

    balance = 0

    for sender, receiver, amount in address_transactions:
        if receiver == address:
            balance += amount

        if sender == address:
            balance -= amount

    return address_transactions, balance

transactions = [
    ("Alice", "Bob", 50),
    ("Bob", "Alice", 20),
    ("Alice", "Carol", 10)
]

address = "Alice"
address_transactions, balance = get_address_data(transactions, address)

print(f"Транзакции {address} ({len(address_transactions)}):")

for sender, receiver, amount in address_transactions:
    print(f"{sender} -> {receiver}: {amount}")

print(f"Баланс {address}: {balance}")
```

**Результат:**

```text
Транзакции Alice (3):
Alice -> Bob: 50
Bob -> Alice: 20
Alice -> Carol: 10
Баланс Alice: -40
```

## Задание 11. Статистика запросов по сабграфам

```python
def analyze_subgraph_queries(logs):
    statistics = {}

    for subgraph, count in logs:
        statistics[subgraph] = statistics.get(subgraph, 0) + count

    busiest = max(statistics, key=statistics.get)
    total = sum(statistics.values())

    return statistics, busiest, total

logs = [
    ("uniswap", 5000),
    ("aave", 3000),
    ("uniswap", 7500),
    ("compound", 4500),
    ("aave", 5500)
]

statistics, busiest, total = analyze_subgraph_queries(logs)

for subgraph, count in statistics.items():
    print(f"{subgraph}: {count:,} запросов")

print(f"Самый нагруженный: {busiest}")
print(f"Всего запросов: {total:,}")
```

**Результат:**

```text
uniswap: 12,500 запросов
aave: 8,500 запросов
compound: 4,500 запросов
Самый нагруженный: uniswap
Всего запросов: 25,500
```

## Задание 12. Цифровая подпись

```python
import hashlib

def sign(message, private_key):
    value = message + private_key
    return hashlib.sha256(value.encode()).hexdigest()

def verify(message, signature, private_key):
    expected_signature = sign(message, private_key)
    return signature == expected_signature

message = "Transfer 100 coins"
private_key = "secret_key"

signature = sign(message, private_key)
valid = verify(message, signature, private_key)

changed_message = "Transfer 1000 coins"
invalid = verify(changed_message, signature, private_key)

print(f"Подпись: {signature}")
print(f"Проверка верной подписи: {valid}")
print(f"Проверка при подмене сообщения: {invalid}")
```

**Результат:**

```text
Подпись: a42fc0a5497a9e3e354b515b764202a7a127983625c0dfc11a457259eac086aa
Проверка верной подписи: True
Проверка при подмене сообщения: False
```

## Задание 13. Кубиты: число состояний

```python
def quantum_states(qubits):
    return 2 ** qubits

def classical_states(bits):
    return bits

qubit_counts =[1][2][8][127]

for n in qubit_counts:
    quantum = quantum_states(n)
    classical = classical_states(n)

    print(
        f"{n} кубит(ов): {quantum:,} состояний одновременно | "
        f"классика: {classical} состояний"
    )
```

**Результат:**

```text
1 кубит(ов): 2 состояний одновременно | классика: 1 состояний
2 кубит(ов): 4 состояний одновременно | классика: 2 состояний
8 кубит(ов): 256 состояний одновременно | классика: 8 состояний
127 кубит(ов): 170,141,183,460,469,231,731,687,303,715,884,105,728 состояний одновременно | классика: 127 состояний
```

## Задание 14. Факторизация числа

```python
def factorize(number):
    factors = []
    divisor = 2

    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor

        divisor += 1

    if number > 1:
        factors.append(number)

    return factors

numbers =[15][21][91]

for number in numbers:
    factors = factorize(number)
    print(f"{number} = {' x '.join(map(str, factors))}")
```

**Результат:**

```text
15 = 3 x 5
21 = 3 x 7
91 = 7 x 13
```

## Задание 15. Дорожная карта кубитов

```python
def analyze_qubit_roadmap(generations):
    growth_factors = []

    for i in range(len(generations) - 1):
        growth_factor = generations[i + 1] / generations[i]
        growth_factors.append(growth_factor)

    average_growth = sum(growth_factors) / len(growth_factors)
    forecast = round(generations[-1] * average_growth)

    return growth_factors, average_growth, forecast

generations = [1121][127][433]
growth_factors, average_growth, forecast = analyze_qubit_roadmap(generations)

print(f"Поколения кубитов: {generations}")
print(f"Коэффициенты роста: {[round(factor, 2) for factor in growth_factors]}")
print(f"Средний темп роста: x{average_growth:.2f}")
print(f"Прогноз следующего поколения: ~{forecast} кубитов")
```

**Результат:**

```text
Поколения кубитов: [1121][127][433]
Коэффициенты роста: [3.41, 2.59]
Средний темп роста: x3.00
Прогноз следующего поколения: ~3362 кубитов
```

## Итоговые результаты

| № | Задание | Ключевой результат |
|---:|---|---|
| 1 | Пропускная способность | Solana — 180 000 000 транзакций/час |
| 2 | Чтение и запись | От 50 000 до 5 000 000 чтений/с |
| 3 | Блокчейн | Цепочка из трёх блоков с SHA-256-хэшами |
| 4 | SHA-256 | `ef7797e13d3a75526946a3bcf00daec9fc9c9c4d51ddc7cc5df888f74dd434d1` |
| 5 | Proof-of-Work | Nonce `52533` |
| 6 | Дерево Меркла | `773bc304a3b0a626a520a8d6eacc36809ac18c0b174f3ff3cdaf0a4e9c64433d` |
| 7 | Атака 51% | Угроза при доле более 50% |
| 8 | Tangle | Транзакции 2–5 подтверждают по две предыдущие |
| 9 | IOTA | Время подтверждения снижается с 100 до 1 усл. ед. |
| 10 | Индексатор | Баланс Alice: `-40` |
| 11 | Сабграфы | uniswap — самый нагруженный; всего 25 500 запросов |
| 12 | Подпись | Подмена сообщения делает подпись недействительной |
| 13 | Кубиты | 127 кубитов — более `1.7 × 10^38` состояний |
| 14 | Факторизация | `15 = 3 × 5`, `21 = 3 × 7`, `91 = 7 × 13` |
| 15 | Кубиты IBM | Прогноз следующего поколения — 3 362 кубита |

