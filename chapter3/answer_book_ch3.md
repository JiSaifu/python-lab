# 3章 ハンズオン問題集 解答

`exercise_ch3.md`の解答である。出力はすべてPython3の対話型インタープリタで実行して確認したものである。

---

## 3.1 リストとタプル

### A3-1

```python
>>> mutable_demo = [1, 2, 3]
>>> immutable_demo = (1, 2, 3)
>>> mutable_demo[0] = 99
>>> mutable_demo
[99, 2, 3]
>>> immutable_demo[0] = 99
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
```

- `list`はミュータブルなので、オフセットを指定した代入で中身を書き換えられる。
- `tuple`はイミュータブルなので、同じ操作をすると`TypeError`になる。値そのものが存在しないわけではない(`IndexError`ではない)ので、例外の種類の違いに注意する。

---

## 3.2 リスト

### A3-2

```python
>>> list()
[]
>>> list('xyz')
['x', 'y', 'z']
>>> a_tuple = (1, 2, 3)
>>> list(a_tuple)
[1, 2, 3]
```

- `list()`は引数なしなら空リストを作る。
- `list('xyz')`のように文字列を渡すと、1文字ずつ分解されてリストの要素になる(まとめて`'xyz'`という1要素にはならない)。
- タプルを渡した場合は各要素がそのままリストの要素になる。

### A3-3

```python
>>> months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
>>> months[0], months[-1], months[-2]
('Jan', 'May', 'Apr')
```

- 正のオフセット`0`は先頭、負のオフセット`-1`は末尾、`-2`は末尾から2番目を指す。

### A3-4

```python
>>> nested = [['a', 'b'], ['c', 'd', 'e'], 'f']
>>> nested[1]
['c', 'd', 'e']
>>> nested[1][2]
'e'
>>> nested[2][0]
'f'
```

- `nested[2]`はリストではなく文字列`'f'`である。`nested[1][2]`は「リストの中のリスト」から要素を取り出しているのに対し、`nested[2][0]`は「文字列に対する添字操作」であり、`str`もシーケンス型なので`[0]`で先頭文字を取り出せる。
- `'f'`は1文字しかないため、`nested[2][0]`はたまたま`nested[2]`自身と同じ`'f'`になる。仕組みが違う(リストの入れ子ではなく文字列の添字)点が重要である。

### A3-5

```python
>>> colors = ['red', 'green', 'blue']
>>> colors[1] = 'yellow'
>>> colors
['red', 'yellow', 'blue']
```

- `list`はミュータブルなので、`letters[0] = 'A'`のような`str`への代入とは違い例外にならない。

### A3-6

```python
>>> letters_list = ['a', 'b', 'c', 'd', 'e', 'f']
>>> letters_list[0:3]
['a', 'b', 'c']
>>> letters_list[::3]
['a', 'd']
>>> letters_list[::-2]
['f', 'd', 'b']
```

- `[0:3]`はオフセット0から2まで(3は含まない)。
- `[::3]`は先頭から末尾まで3つ飛びに取り出す。
- `[::-2]`はstepが負なので末尾から先頭方向へ2つ飛びで取り出す。

### A3-7

```python
>>> a = ['x']
>>> a.append(['y', 'z'])
>>> a
['x', ['y', 'z']]
>>> b = ['x']
>>> b.extend(['y', 'z'])
>>> b
['x', 'y', 'z']
```

- `a`の要素数は2(`'x'`と`['y', 'z']`というサブリスト)。
- `b`の要素数は3(`'x'`、`'y'`、`'z'`)。
- `append()`は引数を**1つの要素として**丸ごと追加するのに対し、`extend()`は引数の中身を1つずつ展開して追加する。

### A3-8

```python
>>> c = ['a', 'b']
>>> c.extend('cd')
>>> c
['a', 'b', 'c', 'd']
```

- `extend()`は引数をイテラブルとして扱い、その要素を1つずつ追加する。文字列`'cd'`は`'c'`と`'d'`という2文字のイテラブルなので、それぞれが別要素として追加され、`'cd'`という1つの文字列にはならない。

### A3-9

```python
>>> base1 = ['a', 'b']
>>> base2 = ['a', 'b']
>>> base1.append(['c', 'd'])
>>> base1
['a', 'b', ['c', 'd']]
>>> base2.extend(['c', 'd'])
>>> base2
['a', 'b', 'c', 'd']
```

- `append()`は引数をそのまま1つの要素(サブリスト)として追加する。
- `extend()`は引数の要素を展開して追加するので、`'c'`と`'d'`が別々の要素になる。

### A3-10

```python
>>> nums = [1, 2, 3]
>>> nums.insert(100, 4)
>>> nums
[1, 2, 3, 4]
>>> nums.insert(-1, 99)
>>> nums
[1, 2, 3, 99, 4]
```

- `insert(オフセット, 値)`はオフセットがリストの範囲を超えていても例外を出さず、末尾に追加するだけである(`list[100]`のような読み取りと違い、書き込み系のメソッドは範囲外を許容する)。
- `insert(-1, 99)`の`-1`は「末尾の要素」を指すオフセットであり、`insert`は「そのオフセットの要素の**直前**」に挿入するので、`99`は末尾の`4`の直前に入り、末尾そのものにはならない。

### A3-11

```python
>>> base = ['a', 'b', 'c', 'd']
>>> del base[1]
>>> base
['a', 'c', 'd']
>>> base.insert(1, 'z')
>>> base
['a', 'z', 'c', 'd']
```

- 空欄は`1`、`1`、`'z'`である。

### A3-12

```python
>>> vals = [1, 2, 3, 2, 1]
>>> vals.remove(2)
>>> vals
[1, 3, 2, 1]
>>> vals.remove(99)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: list.remove(x): x not in list
```

- `remove(99)`は`vals`に`99`という値が存在しないため`ValueError`になる。

### A3-13

```python
>>> queue = ['a', 'b', 'c']
>>> queue.pop(0)
'a'
>>> queue
['b', 'c']
>>> stack = ['a', 'b', 'c']
>>> stack.pop()
'c'
>>> stack
['a', 'b']
```

- `queue`は先頭から取り出す使い方なのでFIFO(先入れ先出し)。
- `stack`は末尾から取り出す使い方なのでLIFO(後入れ先出し)。

### A3-14

```python
>>> vals2 = ['x', 'y', 'x', 'z']
>>> vals2.index('x')
0
>>> vals2.index('q')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: 'q' is not in list
```

- `index()`は**最初に見つかった**要素のオフセットしか返さない仕様であり、複数該当しても1つしか返さない。すべてのオフセットを知りたい場合は自分でループするか、リスト内包表記で走査する必要がある。

### A3-15

```python
>>> data = [1, [2, 3], 4]
>>> [2, 3] in data
True
>>> 2 in data
False
```

- `data`の要素は`1`、`[2, 3]`(1つのサブリスト)、`4`の3つである。`2`はその中の要素ではなく、サブリストの中の要素なので、`data`直下には存在しない。
- `[2, 3] in data`は「サブリストとまったく同じ内容の要素があるか」を調べており、`data[1]`と一致するので`True`になる。

### A3-16

```python
>>> nums2 = [1, 1, 2, 3, 1]
>>> nums2.count(1)
3
>>> len(nums2)
5
>>> nums2.count()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: list.count() takes exactly one argument (0 given)
```

- `count()`は「検索対象の値」を引数として要求するメソッドであり、引数なしでは呼べないので`TypeError`になる。
- `count(値)`は「指定した値がいくつあるか」を数え、`len()`は「リスト全体の要素数」を数える。役割が異なるので`len(nums2)`のような使い方を`count()`に期待してはいけない。

### A3-17

```python
>>> mixed = ['a', 1, 'b']
>>> '-'.join(mixed)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: sequence item 1: expected str instance, int found
```

- `join()`は文字列のメソッドであり、結合対象のリストの要素は**すべて`str`**でなければならない。`mixed`には`int`の`1`が混ざっているため`TypeError`になる。
- `'-'.join(['a', str(1), 'b'])`のように、事前に`str()`で変換すれば動く。

### A3-18

```python
>>> vals3 = [3, 1, 2]
>>> sorted_vals = sorted(vals3, reverse=True)
>>> sorted_vals
[3, 2, 1]
>>> vals3
[3, 1, 2]
>>> vals3.sort()
>>> vals3
[1, 2, 3]
```

- `sort()`(リストのメソッド)は元のリストを直接変更する。
- `sorted()`(汎用関数)は元のリストを変更せず、ソート済みの新しいリストを返す。

### A3-19

```python
>>> original = [1, 2, 3]
>>> alias = original
>>> shallow_copy = original.copy()
>>> original.append(4)
>>> alias
[1, 2, 3, 4]
>>> shallow_copy
[1, 2, 3]
```

- `alias = original`は同じオブジェクトに別の**名前**を付けただけなので、`original`への変更は`alias`からも同じオブジェクトとして見える。
- `shallow_copy = original.copy()`は値をコピーした**別のオブジェクト**を作るので、`original`を変更しても影響を受けない。

### A3-20

```python
>>> base = [1, 2, 3]
>>> copy_a = list(base)
>>> copy_b = base[:]
>>> base.append(99)
>>> base
[1, 2, 3, 99]
>>> copy_a
[1, 2, 3]
>>> copy_b
[1, 2, 3]
```

- `list(base)`と`base[:]`(スライスで全体を取り出す)は、いずれも`copy()`と同じく新しいリストオブジェクトを作るので、`base`への変更の影響を受けない。

---

## 3.3 タプル

### A3-21

```python
>>> point = 3, 4, 5
>>> point
(3, 4, 5)
>>> x, y, z = point
>>> x, y, z
(3, 4, 5)
>>> x, y, z = z, x, y
>>> x, y, z
(5, 3, 4)
```

- カンマで複数の値を並べるだけでタプルになる、というのがPythonの構文規則である。丸括弧はタプルを作るために必須ではなく、可読性のための飾りにすぎない(空タプル`()`だけは例外で丸括弧が必要)。
- `x, y, z = z, x, y`は右辺のタプルを先にすべて評価してから左辺に代入するため、一時変数を使わずに値を入れ替えられる。

### A3-22

```python
>>> t = tuple([1, 2, 3])
>>> t
(1, 2, 3)
>>> t.append(4)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'tuple' object has no attribute 'append'
```

- `append()`は`AttributeError`になる。`tuple`型そのものにこのメソッドが定義されていないためである。
- タプルはイミュータブルなので、要素を追加・変更・削除するメソッド自体が存在しない。存在しても呼べば必ず失敗するだけなので、設計上用意されていない。

### A3-23

```python
>>> bad = {[1, 2]: 'x'}
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
```

- 例外は`TypeError`である。

```python
>>> good = {(1, 2): 'x'}
>>> good
{(1, 2): 'x'}
```

- 辞書のキーには**イミュータブル**な値しか使えない(内部的にハッシュ値を計算して管理しているため)。`list`はミュータブルでハッシュ化できないので`unhashable type`になる。
- `tuple`はイミュータブルなのでハッシュ化でき、辞書のキーとして使える。

---

## 3.4 辞書

### A3-24

```python
>>> d = {'x': 1, 'y': 2, 'z': 3}
>>> d
{'x': 1, 'y': 2, 'z': 3}
```

### A3-25

```python
>>> pairs = [('a', 1), ('b', 2), ('c', 3)]
>>> dict(pairs)
{'a': 1, 'b': 2, 'c': 3}
```

- 1つ目の空欄はキー`'a'`に対応する値`1`、2つ目の空欄は値`3`に対応するキー`'c'`である。

### A3-26

```python
>>> scores = {'Alice': 90}
>>> scores['Bob'] = 80
>>> scores['Alice'] = 95
>>> scores
{'Alice': 95, 'Bob': 80}
```

- 同じキー`'Alice'`に2回代入すると、後の代入で値が上書きされる。キーは一意である。

### A3-27

```python
>>> base_d = {'a': 1, 'b': 2}
>>> extra_d = {'b': 20, 'c': 3}
>>> base_d.update(extra_d)
>>> base_d
{'a': 1, 'b': 20, 'c': 3}
```

- キー`'b'`の値は`update()`の**引数側**(`extra_d`)の値`20`が残る。`update()`は「呼び出し元を引数の内容で上書きする」メソッドである。

### A3-28

```python
>>> d2 = {'a': 1, 'b': 2, 'c': 3}
>>> del d2['b']
>>> d2
{'a': 1, 'c': 3}
>>> d2.clear()
>>> d2
{}
```

- `del`は指定したキーだけを削除し、`clear()`はすべてのキー/値ペアを削除して空の辞書にする。

### A3-29

```python
>>> prices = {'apple': 100, 'banana': 200}
>>> 'apple' in prices
True
>>> 100 in prices
False
```

- `in`は辞書に対しては**キーの集合**の中を検索する。値(`100`)がどこかにあっても、それはキーではないので`False`になる。値の中を探したい場合は`100 in prices.values()`のように明示する必要がある。

### A3-30

```python
>>> prices['apple']
100
>>> prices['grape']
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'grape'
>>> prices.get('grape')
>>> prices.get('grape', 0)
0
```

- `[]`はキーが存在しないと`KeyError`という例外を発生させる。
- `get()`はキーが存在しない場合に例外を出さず、デフォルトで`None`(第2引数を指定すればその値)を返す。存在しないかもしれないキーを安全に扱いたい場合は`get()`を使う。

### A3-31

```python
>>> prices.keys()
dict_keys(['apple', 'banana'])
>>> list(prices.values())
[100, 200]
>>> list(prices.items())
[('apple', 100), ('banana', 200)]
```

- `keys()`の戻り値の型名は`dict_keys`である。
- `list`ではなく`dict_keys`のような専用のビュー型を返すことで、辞書自体をコピーせずに参照するだけで済み、余計な時間とメモリを使わない。また、元の辞書が変更されるとビューにもその変更がすぐに反映される。

### A3-32

```python
>>> d3 = {'a': 1}
>>> alias_d = d3
>>> copy_d = d3.copy()
>>> d3['a'] = 99
>>> alias_d
{'a': 99}
>>> copy_d
{'a': 1}
```

- E3-19のリストと同じ性質を持つ。`alias_d = d3`は同じオブジェクトに名前を付けるだけなので変更の影響を受けるが、`copy()`で作った`copy_d`は別オブジェクトなので影響を受けない。

---

## 3.5 集合

### A3-33

```python
>>> type({})
<class 'dict'>
>>> type(set())
<class 'set'>
>>> s = {1, 2, 3}
>>> type(s)
<class 'set'>
```

- `{}`は歴史的経緯により**辞書**を作る記法として予約されている(集合の記法よりも辞書の記法が先に存在した)。空の集合を作るには`set()`と書く必要がある。

### A3-34

```python
>>> set([1, 1, 2, 2, 3])
{1, 2, 3}
>>> set('mississippi')
{'s', 'p', 'm', 'i'}
>>> set({'x': 1, 'y': 2})
{'y', 'x'}
```

- `set(辞書)`のように辞書を渡すと、**キーだけ**が使われて集合になる。値(`1`や`2`)は含まれない。イテラブルとして辞書を扱うと、キーの列として振る舞う仕様のためである。

### A3-35

```python
>>> sa = {1, 2, 3, 4}
>>> sb = {3, 4, 5, 6}
>>> sa & sb
{3, 4}
>>> sa | sb
{1, 2, 3, 4, 5, 6}
>>> sa - sb
{1, 2}
>>> sb - sa
{5, 6}
>>> sa ^ sb
{1, 2, 5, 6}
```

- `&`は積集合(両方に共通する要素)、`|`は和集合(いずれかに含まれる要素)、`-`は差集合(左側にはあるが右側にはない要素)、`^`は排他的OR(どちらか片方だけに含まれる要素)である。

### A3-36

```python
>>> sx = {1, 2}
>>> sy = {1, 2, 3}
>>> sx <= sy
True
>>> sx < sy
True
>>> sy <= sy
True
>>> sy < sy
False
>>> sy >= sx
True
>>> sy > sx
True
```

- `<=`(部分集合)は「自分自身」も含めて判定するため、`sy <= sy`は`True`になる。
- `<`(真部分集合)は「相手が自分自身より真に大きい(別の要素を持つ)」ことを要求するため、`sy < sy`は`False`になる。この違いが、通常の数値の`<=`と`<`の関係と同じ発想である。

### A3-37

```python
>>> a = {1, 2, 3}
>>> a & b
{2, 3}
>>> a | b
{1, 2, 3, 4}
```

- 空欄は`&`(積集合)と`|`(和集合)である。

---

## 3.6 データ構造の比較

### A3-38

```python
>>> lst = [10, 20, 30]
>>> tup = (10, 20, 30)
>>> dic = {'a': 10, 'b': 20}
>>> lst[1]
20
>>> tup[1]
20
>>> dic['b']
20
>>> dic[1]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 1
```

- リスト・タプルの`[ ]`は**オフセット**(位置)を指定する。`1`は「2番目の要素」を意味する。
- 辞書の`[ ]`は**キー**を指定する。`dic`には`1`というキーが存在しない(キーは`'a'`と`'b'`という文字列)ので、位置としての`1`ではなくキーとしての`1`を探しにいき、見つからず`KeyError`になる。

---

## 3.7 もっと大きいデータ構造

### A3-39

```python
>>> spots = {
...     (35.68, 139.77): 'Tokyo Station',
...     (34.70, 135.50): 'Osaka Station',
... }
>>> spots
{(35.68, 139.77): 'Tokyo Station', (34.7, 135.5): 'Osaka Station'}
>>> spots[(35.68, 139.77)]
'Tokyo Station'
```

- タプルはイミュータブルなので辞書のキーとして使える。緯度・経度のような「複数の値をまとめて1つのキーにしたい」場合にタプルキーは有効である。

---

## 総合演習

### A3-40

```python
>>> fruits = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
>>> unique_fruits = set(fruits)
>>> unique_fruits
{'cherry', 'banana', 'apple'}
>>> fruit_counts = {
...     'apple': fruits.count('apple'),
...     'banana': fruits.count('banana'),
...     'cherry': fruits.count('cherry'),
... }
>>> fruit_counts
{'apple': 3, 'banana': 2, 'cherry': 1}
```

- `set(fruits)`はリストを集合に変換することで、自動的に重複が取り除かれる。
- `fruit_counts`は各果物名をキーにして、リストの`count()`メソッドで出現回数を値にした辞書である。集合の順序と同じく、辞書の表示順は元のリストの出現順と一致するとは限らない。

### A3-41

```python
>>> invited = {'Alice', 'Bob', 'Carol', 'Dave'}
>>> attended = {'Bob', 'Carol', 'Eve'}
>>> invited - attended
{'Dave', 'Alice'}
>>> attended - invited
{'Eve'}
>>> invited ^ attended
{'Alice', 'Dave', 'Eve'}
```

- 「招待したのに来なかった人」は`invited`にはあるが`attended`にはない要素なので、差集合`invited - attended`である。
- 「招待していないのに来た人」は`attended - invited`である。
- この2つを同時に求めたいなら、「どちらか片方だけに含まれる要素」を求める排他的OR`invited ^ attended`が使える。

### A3-42

```python
>>> settings_original = {'volume': 5, 'brightness': 8}
>>> settings_backup = settings_original.copy()
>>> settings_original.update({'volume': 10})
>>> settings_original
{'volume': 10, 'brightness': 8}
>>> settings_backup
{'volume': 5, 'brightness': 8}
```

- `settings_backup = settings_original`のように`=`で代入すると同じ辞書オブジェクトを指すだけになり、後の`update()`の影響を受けてしまう。`copy()`で別オブジェクトを作ることで、`settings_original`への変更から独立したバックアップになる。
