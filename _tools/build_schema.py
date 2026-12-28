#!/usr/bin/env python3
"""検索エンジン・AI向けの構造化データ(JSON-LD)を、画面に出ている文章から作り直す。
FAQ・料金・記事を直したら実行する:  python3 _tools/build_schema.py
FAQは各ページの <details> からそのまま取るので、画面とデータが食い違わない。
料金は下の offer() に数字で書いてある。画面の料金を変えたら、ここも変える。
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
B = 'https://orvincia.com/'
G = B + 'guide/'
ORG, PER, WEB = B + '#organization', B + '#honda', B + '#website'


def ref(i):
    return {'@id': i}


def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def faq(s):
    qa = re.findall(r'<details[^>]*>\s*<summary>(.*?)</summary>\s*<div class="a">(.*?)</div>\s*</details>', s, re.S)
    assert qa, 'FAQが見つからない'
    return {'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': text(q), 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}} for q, a in qa]}


def crumbs(*items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': n, 'name': k, 'item': u} for n, (k, u) in enumerate(items, 1)]}


def offer(name, price, monthly=False):
    spec = {'@type': 'UnitPriceSpecification', 'minPrice': price, 'priceCurrency': 'JPY', 'valueAddedTaxIncluded': False}
    if monthly:
        spec['unitCode'] = 'MON'
    return {'@type': 'Offer', 'name': name, 'priceSpecification': spec}


def service(url, name, desc, offers):
    return {'@type': 'Service', '@id': url + '#service', 'name': name, 'serviceType': 'フランチャイズ本部の支援', 'url': url,
            'description': desc, 'provider': ref(ORG), 'areaServed': {'@type': 'Country', 'name': '日本'},
            'audience': {'@type': 'BusinessAudience', 'audienceType': '1〜数店舗を運営し、フランチャイズ化を考えている事業者'},
            'offers': offers}


org = {'@type': 'Organization', '@id': ORG, 'name': '株式会社ORVINCIA', 'alternateName': 'ORVINCIA', 'url': B,
       'logo': B + 'logo.png', 'image': B + 'og-image.png',
       'description': '1〜数店舗を運営する事業者のフランチャイズ本部づくりと、加盟開発・SVなどの本部運営を実働で支援する会社。',
       'foundingDate': '2026-02-02', 'founder': ref(PER),
       'address': {'@type': 'PostalAddress', 'addressCountry': 'JP', 'addressRegion': '東京都', 'addressLocality': '渋谷区',
                   'streetAddress': '道玄坂1丁目10-8 渋谷道玄坂東急ビル 2F-C'},
       'contactPoint': {'@type': 'ContactPoint', 'url': B + '#contact', 'contactType': 'customer support', 'availableLanguage': 'ja'},
       'knowsAbout': ['フランチャイズ本部構築', '加盟開発', 'スーパーバイジング', 'フランチャイズ契約の設計', '加盟店募集']}
person = {'@type': 'Person', '@id': PER, 'name': '本多 亮也', 'jobTitle': '代表取締役', 'worksFor': ref(ORG), 'url': B + '#rep',
          'description': '教育ベンチャーのFC本部責任者として7店舗から21店舗までの拡大を本部側で担当。現在は自ら店舗を運営しながら、支援先のFC本部で加盟開発・SV・契約書設計を担当。'}
website = {'@type': 'WebSite', '@id': WEB, 'url': B, 'name': '株式会社ORVINCIA', 'inLanguage': 'ja', 'publisher': ref(ORG)}
media = {'@type': 'WebSite', 'url': 'https://fcnavi.orvincia.com/', 'name': '新興フランチャイズナビ', 'inLanguage': 'ja', 'publisher': ref(ORG),
         'description': 'フランチャイズの加盟条件を業種別に比較するメディア。'}


def page(path, s):
    if path == 'index.html':
        return [org, person, website, media, faq(s)]
    if path == 'fc-package/index.html':
        return [service(B + 'fc-package/', 'FC本部構築パッケージ',
                        '加盟店の募集を始めるまでに必要な5つ（数字・契約書一式・募集資料・募集LP・面談の型）を、標準3ヶ月でつくる。',
                        [offer('準備フェーズ一式（標準3ヶ月）', 1050000), offer('本部設計のみ', 200000, True),
                         offer('加盟店募集資料一式', 300000), offer('加盟店募集LP', 150000)]),
                org, person, crumbs(('トップ', B), ('構築パッケージ', B + 'fc-package/')), faq(s)]
    if path == 'fc-support/index.html':
        return [service(B + 'fc-support/', 'FC本部運営支援',
                        '加盟開発・SV・既存加盟店の立て直しまで、FC本部の現場に実働で入る継続支援。',
                        [offer('加盟開発支援（別に成果報酬）', 100000, True), offer('店舗支援（SV）', 150000, True),
                         offer('本部実働（別に成果報酬）', 300000, True)]),
                org, person, crumbs(('トップ', B), ('運営支援', B + 'fc-support/')), faq(s)]
    if path == 'fc-lp/index.html':
        return [service(B + 'fc-lp/', 'フランチャイズ加盟店募集のLP制作',
                        'フランチャイズの加盟店を募集するためのLPを、構成と原稿から制作する。LPだけの依頼のほか、広告運用や本部構築とあわせた依頼もできる。',
                        [offer('LP制作のみ', 150000), offer('LP制作＋広告運用（LP制作費0円・最低契約期間6か月・広告費は別）', 50000, True),
                         {'@type': 'Offer', 'name': 'LP制作＋本部構築（要問合せ）'}]),
                org, person, crumbs(('トップ', B), ('募集LP制作', B + 'fc-lp/')), faq(s)]
    if path == 'guide/index.html':
        return [{'@type': 'CollectionPage', 'url': G, 'name': 'FC本部構築ガイド', 'inLanguage': 'ja',
                 'isPartOf': ref(WEB), 'publisher': ref(ORG)},
                org, crumbs(('ホーム', B), ('FC本部構築ガイド', G))]
    if path.startswith('guide/'):  # 記事
        A = B + path.removesuffix('index.html')
        h = text(re.search(r'<h1>(.*?)</h1>', s, re.S)[1])
        d = html.unescape(re.search(r'<meta name="description" content="(.*?)"', s)[1])
        t = re.findall(r'<time datetime="(.*?)"', s[:s.index('<h1')])  # 関連記事の日付は拾わない
        return [{'@type': 'Article', 'headline': h, 'description': d, 'datePublished': t[0], 'dateModified': t[-1], 'inLanguage': 'ja',
                 'image': B + 'og-image.png', 'mainEntityOfPage': A, 'author': ref(PER), 'publisher': ref(ORG)},
                org, person, crumbs(('ホーム', B), ('FC本部構築ガイド', G), (h, A)), faq(s)]
    if path == 'works/index.html':
        names = [text(x) for x in re.findall(r'<article class="work".*?<h3>(.*?)</h3>', s, re.S)]
        return [{'@type': 'CollectionPage', 'url': B + 'works/', 'name': '制作実績', 'inLanguage': 'ja',
                 'isPartOf': ref(WEB), 'publisher': ref(ORG),
                 'mainEntity': {'@type': 'ItemList', 'itemListElement': [
                     {'@type': 'ListItem', 'position': n, 'name': k} for n, k in enumerate(names, 1)]}},
                org, crumbs(('トップ', B), ('制作実績', B + 'works/'))]
    raise ValueError(path)


ARTICLES = sorted(str(f.relative_to(ROOT)) for f in ROOT.glob('guide/*/index.html'))
for p in ['index.html', 'fc-package/index.html', 'fc-support/index.html', 'fc-lp/index.html', 'guide/index.html', 'works/index.html', *ARTICLES]:
    f = ROOT / p
    s = f.read_text(encoding='utf-8')
    data = json.dumps({'@context': 'https://schema.org', '@graph': page(p, s)}, ensure_ascii=False, indent=1).replace('<', '\\u003c')
    s = re.sub(r'[ \t]*<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', f'<script type="application/ld+json">\n{data}\n</script>\n</head>', 1)
    f.write_text(s, encoding='utf-8')
    print('OK', p)
