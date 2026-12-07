---
title: "比特币 12 月初闪崩复盘：流动性怎么退潮，杠杆怎么踩踏"
date: 2026-12-07
lastmod: 2026-12-07
draft: false
author: "mantou"
description: "比特币不到两天回撤近 30%。从 ETF、机构风控、利率预期和杠杆清算四层复盘，再用一个算例检视仓位。"
summary: "比特币不到两天回撤近 30%。从 ETF、机构风控、利率预期和杠杆清算四层复盘，再用一个算例检视仓位。"
tags: ["比特币", "加密货币", "ETF", "市场复盘"]
categories: ["essays"]
slug: "bitcoin-december-2026-flash-crash-review"
aliases: ["/posts/2026-12-07-bitcoin-december-2026-flash-crash-review/"]
toc:
  enable: true
  auto: true
---

12 月 3 日，比特币在 Binance 现货还一度报 5.96 万 USDT。不到 48 小时，它跌到 4.2 万，回撤约 29.6%。12 月 5 日又下探至 4.08 万，7 日盘中重新站上 4.8 万。安全警告、社交媒体传言和早期钱包异动在这几天交织在一起。 [Binance 行情](https://www.binance.com/en/trade/BTC_USDT) · [CoinDesk 复盘](https://www.coindesk.com/markets/2026/12/07/bitcoin-jumps-2-after-steepest-weekly-slide-since-three-arrows-collapse)

加密市场每次暴跌，盘面上最先流传的往往都是“鬼故事”。可就算知道了大家在怕什么，还是得解释两个问题：近 30% 的跌幅怎么在不到两天里形成？价格反弹以后，原来的资金压力缓解了多少？

我把这次行情拆成两段看。11 月的资金流出已经让市场承压，科技股下挫和加息预期又压低了风险偏好。到了 12 月初，安全消息让卖盘加速，杠杆清算把它变成踩踏。反弹可以先发生，承接买盘是否恢复，要回到资金数据上找答案。

<!--more-->

![比特币小时收盘价及 12 月 3、4、5、7 日的四个盘中关键价位](btc-december-price-wechat.png)

| 时间（UTC） | Binance BTC/USDT 现货 | 盘中走势 |
| --- | ---: | --- |
| 12 月 3 日 02:00–02:59 | 59,639.82 | 下跌前的小时高点 |
| 12 月 4 日 23:00–23:59 | 42,000.00 | 较上述高点回撤约 29.6% |
| 12 月 5 日 13:00–13:59 | 40,832.87 | 周末进一步下探 |
| 12 月 7 日 09:00–09:59 | 48,766.96 | 从周末低点反弹约 19.4% |

[下载 Binance BTC/USDT 小时行情 CSV（UTC）](btc-usdt-hourly-utc.csv)

## 1. 输血管道逆转：ETF 净流出、稳定币收缩与加密财库融资承压

11 月比特币已经跌了约 23%。按 SoSoValue 的统计，美国现货比特币 ETF 当月净流出约 **62 亿美元**，超过 6 月约 45.1 亿美元的前纪录。12 月 3 日和 4 日，Farside 又分别录得约 **7.16 亿和 5.36 亿美元**净流出。合规渠道的买盘进入 12 月仍在承压。 [Coinbase 仓位报告](https://www.coinbase.com/en-gb/institutional/research-insights/research/trading-insights/crypto-market-positioning-december-2026) · [The Block 援引 SoSoValue](https://www.theblock.co/news/markets/2026-12-01-spot-bitcoin-etfs-report-worst-month-on-record-november-447656) · [Farside ETF 资金流](https://farside.co.uk/btc/)

链上资金也有收缩迹象。12 月 7 日，DefiLlama 追踪的稳定币总市值约 **2,765 亿美元**，比 30 天前少约 **4%**。ETF 申赎和稳定币规模反映不同的资金渠道。两项同时走弱，说明美国 ETF 和链上资金这两条渠道都承压。暴跌当时究竟有多少买单来接，还得看交易所盘口。 [DefiLlama 稳定币数据](https://defillama.com/stablecoins)

另一条买盘来自上市公司加密财库（Digital Asset Treasury，DAT）。MSCI 在 11 月 11 日宣布调整，Strategy 和 Metaplanet 在 11 月 30 日收盘后被移出 MSCI ACWI IMI。跟踪该指数的基金调仓直接涉及公司股票。对靠发行股票买币的公司来说，股价如果走弱，筹到同样多的钱就需要发更多股票，融资买币会更难。与此同时，Strategy 的 8-K 披露，公司在调整前一周动用约 **4,870 万美元**现金买币。后续买盘规模要看它还能拿出多少现金，以及能以什么条件融资。 [MSCI 指数审议](https://www.msci.com/downloads/web/msci-com/indexes/quarterly-index-review/insights-from-msci-november-2026-index-review.pdf#page=2) · [Strategy 8-K](https://www.sec.gov/Archives/edgar/data/1050446/000119312526480940/mstr-20261130.htm)

## 2. 机构化加深后，比特币也会跟着科技股一起承压

贝莱德拿传统 60/40 股债组合做过一个测算。只配置 **1%–2%** 的比特币，对整个组合风险的贡献就可能接近配置一只典型的美股七巨头股票。也就是说，持仓比例很小，波动影响仍然可能很大。 [贝莱德仓位研究](https://www.blackrock.com/institutions/en-us/insights/thought-leadership/portfolio-design/sizing-bitcoin-in-portfolios)

12 月 4 日，纳斯达克综合指数下跌 **2.4%**，AI 科技股跌幅突出。如果机构同时持有科技股和比特币，并且需要把组合波动降回限额以内，高波动的头寸就可能一起被减掉。这是一条可能的传导路径。当天同跌能说明我们需要考虑跨市场风险，至于有多少卖单来自机构减仓，得靠持仓和成交数据来判断。 [美联社市场报道](https://apnews.com/article/241e864d287230b0b68d809d508db46d)

这也影响我怎么理解比特币的避险属性。银行信用受质疑时，投资者可能看重它无需银行兑付的特性。遇到科技股杀估值、利率预期上行时，我会把它当作可能与科技股同跌的高波动头寸来做压力测试。

## 3. 比特币不生息，美元现金的吸引力会上升

10 月，美联储将联邦基金利率目标区间维持在 **3.75%–4.00%**。到了 12 月初，市场在交易再次加息的预期，利率决议定于 12 月 9 日公布。12 月 4 日公布的美国 11 月非农就业人数减少 **6,000 人**，当天 10 年期美债收益率在 **5% 附近**。这里的 5% 是长端利率，不能直接当作美元现金的收益率。 [美联储 10 月决议](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm) · [12 月议息日程](https://www.federalreserve.gov/newsevents/2026-December.htm) · [美国劳工统计局](https://www.bls.gov/news.release/archives/empsit_12042026.htm) · [美联社](https://apnews.com/article/241e864d287230b0b68d809d508db46d)

很多人会问，为什么利率在高位，有时比特币照样能涨？我更关注的是利率预期的方向。当市场押注利率见顶、未来下调时，投资者有理由提前配置风险资产。当投资者开始预期利率还会上行，短债和货币市场工具能提供的利息就更有吸引力。比特币本身不付息，资金愿不愿意从现金转回来，会直接影响它能得到多少新增买盘。 [Coinbase 对 11 月加息预期的跟踪](https://www.coinbase.com/institutional/research-insights/research/weekly-market-commentary/weekly-2026-11-13)

## 4. 全天交易与高杠杆，如何把恐慌放大成踩踏

12 月 2 日，美国国家安全局等机构建议加快向后量子密码迁移。联合声明对近期 AI 进展的判断是，相关风险尚未达到迫在眉睫、广泛存在的程度。12 月 5 日，OpenAI 和 Anthropic 进一步说明，研究发现涉及部分现有密码技术，后量子标准未受这项发现影响。早期钱包的链上转账也引起关注。转账能确认币发生了移动，要判断有没有形成卖压，还需查流向和成交。 [美国政府联合声明](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) · [OpenAI 与 Anthropic 联合声明](https://openai.com/index/joint-statement-recent-advances-cryptography/) · [CoinDesk 复盘](https://www.coindesk.com/markets/2026/12/07/bitcoin-jumps-2-after-steepest-weekly-slide-since-three-arrows-collapse)

市场进 12 月时，杠杆也没有清得像美元金额看起来那么彻底。Coinbase 的数据显示，11 月比特币永续合约未平仓量按币计只下降约 **2%**，当月资金费率一直为正。价格继续往下走时，多头仓位仍可能被迫平仓。 [Coinbase 仓位报告](https://www.coinbase.com/en-gb/institutional/research-insights/research/trading-insights/crypto-market-positioning-december-2026)

过程很简单。币价下跌，保证金不足的多单被强平。盘口越薄，新增卖单越容易压到下一批仓位的强平线。加密市场周末还在交易，这个过程可以继续。CryptoSlate 援引 Alphractal 统计，**12 月 3 日和 4 日，加密合约清算额合计超过 70 亿美元，约 84% 来自多头**。这是多个币种的合约名义金额，反映了那两天去杠杆的规模。 [CryptoSlate 清算报道](https://cryptoslate.com/bitcoin-drops-below-42000-as-two-days-of-crypto-liquidations-top-7-billion/) · [CoinDesk 追加保证金报道](https://www.coindesk.com/business/2026/12/04/margin-calls-are-going-out-across-the-industry-as-bitcoin-nosedives-maple-finance-says)

当强平卖单减少，价格可以很快弹起来。12 月 7 日盘中回到 4.8 万上方，说明低位有人愿意接。要判断这段反弹能不能延续，我还会回到前面三个问题：ETF 和链上资金有没有回来？科技股压力有没有缓和？利率预期有没有变？

## 那么，我们该怎么办？

**第一步，重做资产归类。** 如果担心的是加息预期升温、科技股估值下修，我会把比特币放到组合里高波动的那一部分，跟科技股一起做压力测试。

**第二步，超配仓位先退回安全线。** 假设比特币从手上的价格再跌 40%–50%，总资产会被拖累多少？比特币现货占总资产 10%，再跌一半，单这一笔就拖累总资产约 5 个百分点。再想一步，这会不会影响生活开支，或让自己在凌晨忍不住割肉？如果眼下的仓位超过承受范围，就先算清楚要降多少。实际成交时，再看盘口深度和滑点。

**第三步，用资金信号决定何时重看加仓。** 我会观察美国现货比特币 ETF 的周度净流出有没有收窄，以及稳定币总规模有没有止跌回升。等到这些信号改善，价格可能已经离开最低点。我愿意接受这段价差，换取对资金面变化多一点把握。

*附：如果出现可验证的证据，表明比特币签名安全已受到实际破坏，就要重新评估持有前提。届时，ETF 资金和杠杆清算只能解释部分价格变化。*
