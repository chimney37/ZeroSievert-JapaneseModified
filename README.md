# Modについて

このModは非公式な日本語翻訳修正、テキストの読みやすさ向上や、UIに適切なフォントサイズに調整した変更を含みます。
弾丸種類の名前の改善、その他修正テキストを今後もアップデートしていくつもりです。

この翻訳は、『Zero Sievert 日本語WIKI』([https://wiki3.jp/zero_sievert](https://wiki3.jp/zero_sievert)) の内容を大いに参考にさせていただきました。

言語設定から「日本語（改）」を選択してご利用ください。

最新版ではRounded M+フォントを採用しています（詳細・配布条件は公式サイトを参照してください：[http://jikasei.me/font/rounded-mplus/about.html](http://jikasei.me/font/rounded-mplus/about.html)）。

同梱のフォントはM+ FONT LICENSEで提供されており、本Modではルーブル記号（₽, U+20BD）のグリフを追加しています（詳細は`LICENSE`を参照）。

「日本語」（ゲーム本来の日本語訳）の選択肢では、ゲーム同梱のSilverフォント（© 2019 Poppy Works、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)、[https://poppyworks.itch.io/silver](https://poppyworks.itch.io/silver)）を使用しています。同梱のファイルはZERO Sievert開発元がグリフを追加した改変版で、`make deploy`時にゲームのフォルダからコピーされます。

また、このModはCabo Studio によって開発され、Modern Wolf によって公開された「Zero Sievert」に基づいています。
本MODは独立したプロジェクトであり、公式の開発者とは関係ありません。

- 開発者: Cabo Studio
- パブリッシャー: Modern Wolf

今後も引き続き更新して行きたいと思いますので、Modコミュニティや応援してくださる方々に引き続きよろしくお願いいたします。

chimney37

![Steam Badge](https://img.shields.io/badge/-Steam-000000.svg?logo=steam&style=plastic)
![Windows Badge](https://img.shields.io/badge/-Windows-0078D6.svg?logo=windows&style=flat-square)
![Catspeak Badge](https://img.shields.io/badge/-catspeak-008373.svg?logo=catspeak&style=social)
![Rounded M+ Badge](https://img.shields.io/badge/-%E8%87%AA%E5%AE%B6%E8%A3%BD%20Rounded%20M+-CC0000.svg?logo=%E8%87%AA%E5%AE%B6%E8%A3%BD%20Rounded%20M+&style=popout)

## Applying Patches

Steam Libraryを使用している場合は[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3475700880)経由でModを導入してください。

著作権保護の観点からModに使うjapanese.csvを載せることを避けていて、その代わりに差分となるpatch fileを使用しています。

Steam Workshop以外での導入方法は、patchをvanilla版japanese.csvファイルに当て、`JapaneseModified`Modディレクトリに`japanese.csv`としてコピーして使用してください。

`patch /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/ZS_vanilla/languages/japanese/japanese.csv japanese.patch -o japanese_patched.csv`

`cp japanese_patched.csv /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/Mods/JapaneseModified/japanese.csv`

## Generating Patches

翻訳した行を追加する例：

```bash
sed -i '185i "Afanasiy Ozerov","NPCs","15","アファナシー・オゼロフ"' japanese.csv
echo '"To open the map","Tutorial text","128","マップを開くには"' >> japanese.csv
```

Patch を生成するには、vanilla 版 japanese.csv と修正版を diff で比較します：

```bash
diff -u /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/ZS_vanilla/languages/japanese/japanese.csv ./japanese.csv > japanese.patch
```

> 注：`./japanese.csv` は暫定的にローカルスペースに持ってきたモッドファイルです

## Files

```text
.
├── LICENSE
├── README.md
├── icon.png
├── init.script
├── japanese.patch
├── meta.ini
└── rounded-mplus-1c-medium.ttf

```
