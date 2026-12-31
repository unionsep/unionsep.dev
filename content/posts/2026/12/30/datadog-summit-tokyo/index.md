---
title: "Datadog Summit Tokyoに参加してきました"
slug: "datadog-summit-tokyo"
date: 2026-12-30T00:07:26+09:00
draft: false
comments: false
featuredImg: ""
ImgCopyright: ""
images: []
description: ""
tags:
  - datadog
categories:
  - datadog
author: "unionsep"
authorLink: "https://unionsep.dev/"
scrolltotop: true
mathjax: false
toc: true
custom_css: []
custom_js: []
ShowLastmod: false
Lastmod: ""
pin: false
print: false
robots: true
noIndex: false
keywords: []
readTime: true
---

{{< lightbox src="datadog-summit.jpg" >}}

今年はセキュリティに関するニュースをよく耳にした1年でしたね。といっても、今年の後半頃から情報漏洩関連のニュースが多かった気がします。

私も日頃、セキュリティに関連して、S3に保存したAWS WAFのログをAmazon Athenaでクエリして調査する機会が増えました。Athenaは構造化されたCSVやJSONに対して、慣れ親しんだSQLでクエリ検索できるため、例えば意図しないリクエストに対してWAFがどのように応答（ALLOW or BLOCK）したのか、レスポンスはなにを返したのかなどをよく調べることが多かったです。

Athenaで調べたデータをアプリケーションログを集約しているDatadogのLog ManagementやAPMと突合しているのですが、Log Explorerを使ったログ探索をあまり使いこなせていないなぁと感じていたため、 [Datadog Summit Tokyo](https://events.datadoghq.com/ja/summits/datadog-summit-tokyo/) のワークショップで勉強したいと思い、参加してきました。

{{< cite url="https://events.datadoghq.com/ja/summits/datadog-summit-tokyo/" >}}

## GRAND HYATT Tokyo

残念ながら、開始時刻の10時には間に合わなかったので、基調講演の途中から参加しました。久しぶりの六本木で、ハイアットまでの道のりに迷ってしまったため、警備の方に会場までの道程を聞いたりしていました。

JR西日本さんの運用高度化や、タップルさんのAI活用方法などを聴講しました。

Bits AIを利用したアラート監視は、私たちも検討したのですが、コストとの折り合いがつかず、残念ながら見送った経緯があるので、とても興味深い内容でした。SKILLSを作ってオンコール対応の負荷軽減を進めていますが、AIを使った障害対応の高速化や自動化までには至っておらず、参考になる内容でした。オンコールは誤検知やinfoレベルのアラートも含まれるため、それを調べるだけでも大きなコストとなるので、Bits AIを使ったアラートの振り分けは私たちも取り入れたい内容でした。

その後、一緒に参加した [a1yama](https://x.com/xxx_a1_xxx) さんと合流し、昼食をいただいてきました。昼食はグランドハイアットのビュッフェがもてなされ、とても豪華なものとなりました。

{{< lightbox src="buffet.jpg" >}}

めちゃめちゃ豪華じゃないですか？

お腹いっぱいだったのですが、デザートも振る舞われていたため、せっかくなのでモンブランもいただきました。

午後からのブレイクアウトセッションに参加するつもりだったのですが、ブースを巡ってスタンプをもらって豪華景品が当たるガチャガチャをしていたので、ブース巡りすることにしました。ここでも、Bits AIを使ったオンコール運用の紹介を行っていて、ふむふむと聞いていると、いつの間にかワークショップの時間になってしまいました。

スタンプラリーをためて、ガチャガチャに挑戦したのですが、なんと1等賞のリュックが当たりました。なんて豪華なイベントなんだ。。

## ログのクエリと分析：初級から上級まで

今回のイベントの目的であるワークショップに参加しました。内容はDATADOG Learning Centerを進める形でワークショップが進行しました。

はじめの方は、Log Explorerに `service:webserver` や `status:error` などを指定してログをクエリする方法や、例題のFacetやMeasureを登録して `Min of` や `Sum of` などのQueryを使ってログを集計する実例を操作していましたが、複数のサブクエリを使ってGroupingやVisualizeを操作するところで混乱してしまい、かなり時間がかかってしまいました。

ECサイトのテストデータを使った演習のログから、カゴに入った時間から購入までに至った所要時間をグラフに表示するQueryやVisualizeなどの、かなり実践的な演習でした。どちらかというと、マーケティングで使われそうな集計内容が多かったと思います。私は日頃、障害や不具合分析でQueryを使うことが多いので、このような感じでLog Exploreを使ったことはなく、多機能さにびっくりしました。

ただ、いい感じにログ分析したいなら、出力するログが土台が大事になるので、現状のログ設計が目的の情報を出力できているのか再確認しようと思いました。

## おわりに

たまたまDatadog Summit Tokyoが目に止まったので参加させていただきましたが、思った以上に豪華で充実した内容のイベントでした。家の用事で17時ごろには帰路についたのですが、その後のネットワーキングでは、飲み物が振る舞われて情報交換されているようでした。

今年を締めくくりに良いイベントでした。自社のログ設計を見直すいいきっかけになったことと、AIによるオンコール運用の最前線に触れられて、良い機会となりました。

当選したリュックサックはこれです。めちゃめちゃ立派な鞄じゃないですか？

{{< lightbox src="bag.jpg" >}}

ありがとうございました。
