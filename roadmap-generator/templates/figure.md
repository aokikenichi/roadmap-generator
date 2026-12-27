# 必要な図だけを組み込むためのHTML断片
二重波括弧を全て置換し、項目ごとに一意なIDを振る。図のない表形式ならfigureの中にcaption付きtableを使う。

```html
<figure aria-labelledby="caption-{{id}}">
  <svg viewBox="{{bounds}}" role="img" aria-labelledby="title-{{id}} desc-{{id}}">
    <title id="title-{{id}}">{{question}}</title>
    <desc id="desc-{{id}}">{{relation}}</desc>
    {{original_shapes}}
  </svg>
  <figcaption id="caption-{{id}}">{{legend}}　{{scope}}</figcaption>
</figure>
<details id="item-{{id}}">
  <summary>{{name}}</summary>
  <p>{{definition}}　{{relation}} <a href="#ref-{{source}}">{{citation}}</a></p>
</details>
```

対応する出典リスト項目のidをref-と出典識別子の連結にする。SVGに操作を増やす場合はroleをgroupに替え、各リンクにも名前を付ける。
