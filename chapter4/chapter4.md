# 4章 プログラムの構造
## 4.3 if、elif、elseによる比較
- 条件分岐は`if` / `elif` / `else`で書く。C系言語の`else if`にあたるのが`elif`
- 条件式を囲む丸カッコは不要。条件式の後ろにコロン`:`を置く
- ブロックの範囲は波カッコ`{}`ではなく**インデント（字下げ）**で表現する。インデントは構文の一部であり、スタイルではない
- 慣習としてインデントは半角スペース4個。同一ブロック内でインデント幅を混在させると`IndentationError`になる

### 4.3.1 if文の基本
- 条件式がTrueならif節のブロック、Falseならelse節のブロックが実行される
- ブロックは1文でも複数文でもよく、同じインデントレベルの文がまとめて実行される
- インデントを戻した時点でブロックは終了する

```python
>>> disaster = True
>>> if disaster:
...     print("Woe!")
... else:
...     print("Whee")
...     print("Whee")
...
Woe!
>>> print("out of if block")
out of if block
```

- `print()`は画面にメッセージを表示する組み込み関数（importなしで使える）
- 上の例では`disaster`がTrueなのでif節だけが実行され、else節の2つの`print()`は実行されない
- 最後の`print("out of if block")`はインデントが0に戻っているためif文の外側であり、条件に関係なく必ず実行される
- 他言語のように「ブロックの終わり」を示すキーワード（`end`や`}`）は存在しないため、インデントミスがそのまま論理バグになる点に注意

### 4.3.2 elifによる複数分岐
- 3つ以上に分岐させたい場合は`elif`を並べる。個数に制限はない
- 上から順に評価され、最初にTrueになった節だけが実行される
- 以降の`elif` / `else`は評価すらされない（短絡評価）
- `else`は省略可能で、どの条件にも一致しなければ何も実行されない

```python
>>> color = "puce"
>>> if color == "red":
...     print("It's a tomato")
... elif color == "green":
...     print("It's a green pepper")
... elif color == "bee purple":
...     print("I don't know what it is, but only bees can see it")
... else:
...     print("I've never heard of the color", color)
...
I've never heard of the color puce
```

- `==`は値の等価比較。文字列同士でも`equals()`のようなメソッドではなく`==`で比較する
- `print()`にカンマ区切りで複数の値を渡すと、間に半角スペースを挟んで連結表示される（`"...color" + color`のような文字列連結は不要）
- 比較演算子は`==` `!=` `<` `<=` `>` `>=`、論理演算子は`and` `or` `not`（`&&` `||` `!`ではない）

### 4.3.3 チェーン比較
- 1つの変数に対する複数の比較は、`and`でつながずに数式のまま並べて書ける
- `a < x < b`は`a < x and x < b`と同じ意味で、中間の値は1度しか評価されない
- 比較はいくつでも連結でき、すべてTrueのときだけ結果がTrueになる

```python
>>> x = 7
>>> 5 < x < 10 < 999
True
```

- C系言語では`5 < x < 10`は「`(5 < x)`の結果(真偽値)と`10`を比較」となり意図しない結果になるが、Pythonでは数学記法どおりに解釈される
- 途中でFalseが確定すると残りの比較は評価されない

### 4.3.4 Falseと見なされるもの
- Pythonの条件式にはブール値以外の任意のオブジェクトを書ける
- 「空」「ゼロ」を表す値はFalse、それ以外はTrueと見なされる

値|型|意味
---|---|---
`False`|bool|ブール値のFalse
`None`|NoneType|null相当の値
`0`|int|整数のゼロ
`0.0`|float|浮動小数点のゼロ
`''`|str|空文字列
`[]`|list|空リスト
`()`|tuple|空タプル
`{}`|dict|空辞書
`set()`|set|空集合

- 上記以外（非ゼロの数値、非空のコレクションなど）はすべてTrueと見なされる

```python
>>> if 1:
...     print("Truthy")
...
Truthy
>>> if "text":
...     print("Truthy")
...
Truthy
>>> if [1, 2]:
...     print("Truthy")
...
Truthy
>>> if []:
...     print("Truthy")
... else:
...     print("Falsy")
...
Falsy
```

- `if my_list:`と書くだけで「リストが空でないか」を判定できるため、`if len(my_list) > 0:`と書く必要はない
- ただし`0`もFalseと評価されるため、「値が未設定(None)」と「値が0」を区別したい場合は`if x is not None:`のように明示的に比較する
- `None`との比較は`==`ではなく`is` / `is not`を使うのが慣習
