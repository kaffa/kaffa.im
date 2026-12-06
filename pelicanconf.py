#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

import inspect
import urllib.parse
import os
import sys
from datetime import datetime
from functools import partial
sys.path.append(os.curdir)
import projects
import friends
import comments


AUTHOR = 'Kaffa'
AUTHOR_NAME = 'Kaffa'
GENERATOR = 'EverEdit, Emacs, PyCharm Community Edition'
SITENAME = '<span class="is-italic author_name">Kaffa</span>.im'

# 1.0: 'Keep Agile & Free'
# 2.0: 'Kunnect Adventures & Fun',
# 3.0: 'Kultivate A Forest',
SITESUBTITLE = ''
MANTRA = ('<span class="has-text-grey is-size-6">'
          '  <span class="is-italic author_name">K</span>ultivate'
          '</span>'
          '<sup class="has-text-grey is-size-7">'
          '  <span class="is-italic author_name">a </span>'
          '  <span class="is-italic author_name">F</span>orest'
          '</sup>')
AUTHOR_INTRO = '探索人生，分享意趣。'
SITEURL = 'https://kaffa.im'
TIMEZONE = 'Asia/Shanghai'
GITHUB_URL = 'http://github.com/kaffa/'

PATH = 'content'
OUTPUT_PATH = 'docs/'

DEFAULT_DATE_FORMAT = '%Y-%m-%d %a'
DEFAULT_LANG = 'zh-CN'

# Feed generation is usually not desired when developing
FEED_ALL_RSS = 'feed.xml'
FEED_ALL_ATOM = 'feeds/all.atom.xml'
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
RSS_FEED_SUMMARY_ONLY = True

# Blogroll
LINKS = [
    {'group': '数字花园', 'items': (
        ('按钮与磁带', 'https://jefftay.com/'),
        ('MemEX', 'https://justgoidea.com/'),
        ('蓝星梦寻', 'https://coffee.kaffa.im/'),
        ('欧雷流', 'https://ourai.ws/'),)},
    {'group': '园艺先驱', 'items': (
        ('EastGate Garden', 'https://www.eastgate.com/garden/Enter.html'),
        ('Evergreen Notes', 'http://andymatuschak.org'),
        ('Maggie Appleton', 'https://maggieappleton.com/'),)},
    {'group': '收录', 'items': (
        ('十年之约', 'https://www.foreverblog.cn'),
        ('BlogFinder', 'https://bf.zzxworld.com'),
        ('个站商店', 'https://storeweb.cn/'),
        ('博客志', 'http://www.jetli.com.cn'),
        ('积薪', 'https://firewood.news'),
        ('博客圈', 'https://bkq.net.cn/'),
        ('博友圈', 'https://www.boyouquan.com/home'),)},
    {'group': '链接', 'items': (
        ('Guido van Rossum', 'https://gvanrossum.github.io/'),
        ('danluu.com', 'https://danluu.com/'),
        ('Hacker News', 'https://news.ycombinator.com/'),
        ('论道', 'https://lundao.pub/'),)},
]
# 20261206 添加：系列（人工策展的内容组），series 插件生成 /series/ 页面，页脚展示入口
SERIES = [
    {
        'name': '软件世界海',
        'slug': 'software-world-sea',
        'intro': '记录用过、折腾过的软件与工具。',
        'articles': (
            'alaunch-your-first-productivity-software',
            'emacs',
            'feeddemon',
            'caffeine',
            'everedit',
            'db-service',
            'solution-to-obsidian-black-background-window-problem',
            'solution-to-obsidian-advanced-tables-not-display-problem',
            'clear-the-301-automatic-redirection-to-https-cache-of-microsoft-edge',
            'nextcloud-one-stop-personal-data-sync',
        ),
    },
]

CATEGORY_LINKS = {
    'project': [],
    'development': [],
    'programming': [],

    'website': [],
    'reading': [],
    'digital': [],
    'words': [],

    'article': [],
    'software': [],
    'book-list': [],
    'weekly': [],

    'book': [],
    'movie': [
        {'group': '影片库', 'items': (
            ('IMDB', 'https://www.imdb.com/'),)},
        {'group': '评论', 'items': (
            ('豆瓣', 'https://www.douban.com/'),)},
    ],
    'music': [],
    'things': [],
}

# Social widget
SOCIAL = (('My GitHub', 'https://github.com/kaffa'),)

DEFAULT_PAGINATION = 12

# 20261206 添加：构建时刻，统计页据此计算本年/本月更新数与年更均量
BUILD_NOW = datetime.now()

# 20261206 添加：3.0 门厅改版，index 不再分页，时间流由 /timeline.html 承接
# 20261206 修改：直出模板增加 stats 统计页
DIRECT_TEMPLATES = ['index', 'timeline', 'tags', 'categories', 'authors', 'archives', 'stats']
TIMELINE_SAVE_AS = 'timeline.html'
TIMELINE_URL = 'timeline.html'
# index 退出分页；tag/category/author 保持默认分页，历史分页 URL 不变
PAGINATED_TEMPLATES = {'timeline': None, 'tag': None, 'category': None, 'author': None}

# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

# 20190518 添加
DISPLAY_CATEGORIES_ON_MENU = False

# 20230913 添加
# 20231019 修改
DISPLAY_PAGES_ON_MENU = False

# THEME = "D:/code/github/kaffa/kaffa.github.io/theme/pelican-octopress-theme-cn"
THEME = "D:/code/github/kaffa/kaffa.github.io/theme/pelican-kaffa-theme"
THEME_STATIC_DIR = 'static'

STATIC_PATHS = ['static']
EXTRA_PATH_METADATA = {
    'static/favicon/favicon.ico': {'path': 'favicon.ico'},
    'static/CNAME': {'path': 'CNAME'},
    'static/robots.txt': {'path': 'robots.txt'},
    'static/tencent18389128716212478341.txt': {'path': 'tencent18389128716212478341.txt'},
}
PLUGIN_PATHS = ['plugins']
PLUGINS = [
    'sitemap',
    'plantuml',
    'featured_image',
    'kaffapod',
    'followclaim',
    'pager_stub',
    'series'
    # 'statics',
    # 'minify'
    # 'gravatar',
    # 'ace_editor'
]

# plugin: sitemap
SITEMAP = {
    'format': 'xml',
    'priorities': {
        'articles': 0.5,
        'indexes': 0.5,
        'pages': 0.5
    },
    'changefreqs': {
        'articles': 'monthly',
        'indexes': 'daily',
        'pages': 'monthly'
    },
    'exclude': [
        'tag/',
        'category/'
    ]
}

# plugin: pager_stub
# 20261206 添加：旧首页分页 index2..N 跳转到时间流对应页
PAGER_STUB = {
    'enabled': True,
    'target': '/timeline{n}.html',
}

# plugin: kaffapod
KAFFAPOD = {
    # SQLite 数据库相对 PATH 目录的路径
    'db_path': r'\db\0.db',
    # img 本地目录
    'img_folder': os.path.join(os.path.dirname(inspect.getfile(inspect.currentframe())), PATH, THEME_STATIC_DIR, 'img'),
    # img 相对目录，用于 web 拼接
    'img_relative_folder': '/static/img/'
}

JINJA_FILTERS = {
    'sort_by_article_count': partial(sorted, key=lambda tag: len(tag[1]), reverse=True)
}

# plugin: plantuml
PLANTUML = {
    'java_path': r'D:\Java\jdk-19\bin\java.exe',
    'plantuml_jar_path': r'D:\soft\plantuml-jar-gplv2-1.2023.7\plantuml.jar',
    'uml_image_folder': '/static/img/'
}

# plugin: ace_editor
ACE_EDITOR_PLUGIN = {
    'ACE_EDITOR_THEME': 'chrome',
    'ACE_EDITOR_SCROLL_TOP_MARGIN': 0,
    'ACE_EDITOR_MAXLINES': 50,
    'ACE_EDITOR_READONLY': True,
    'ACE_EDITOR_AUTOSCROLL': True,
    'ACE_EDITOR_SHOW_INVISIBLE': True
}

MARKDOWN = {
    'extension_configs': {
        'markdown.extensions.codehilite': {
            'css_class': 'highlight',
            'linenums': False,
            'use_pygments': True
        },
        'markdown.extensions.extra': {},
        'markdown.extensions.meta': {},
    },
    'output_format': 'html5',
}

# plugin: minify
CSS_MIN = True
HTML_MIN = True
INLINE_CSS_MIN = True
INLINE_JS_MIN = True

COLORFUL_SITENAME = '''<
    span style="color:#52A2C6">褪</span><
    span style="color:#6791BC">色</span><
    span style="color:#7C80B2">的</span><
    span style="color:#916FA8">抽</span><
    span style="color:#A65E9E">象</span>'''

# My Data
AVATAR_URL = 'https://kaffa.im/static/img/kaffa-avatar.png' #'https://avatars.githubusercontent.com/u/4386281?v=4'

# mailto
mailto_email = urllib.parse.quote('admin@kaffa.im')
mailto_subject = urllib.parse.quote('网站反馈')
mailto_body = urllib.parse.quote('提示：可反馈“在什么场景下，做什么操作时，遇到什么问题。”')
mailto = f'mailto:{mailto_email}?subject={mailto_subject}&body={mailto_body}'
# 20261206 添加：模板上下文只透传大写设置键，供页脚「网站反馈」使用
MAILTO = mailto

# menu
MENUITEMS = (
    ("专栏", "/", (
        ("项目", "/category/project.html"),
        ("-", ""),
        ("研发", "/category/development.html"),
        ("编程", "/category/programming.html"),
    )),
    ("笔记", "/", (
        ("网站", "/category/website.html"),
        ("-", ""),
        ("阅读", "/category/reading.html"),
        ("-", ""),
        ("数智", "/category/digital.html"),
        ("-", ""),
        ("言论", "/category/words.html")
    )),
    ("创作", "/", (
        ("文章", "/category/article.html"),
        ("-", ""),
        ("软件", "/category/software.html"),
        ("-", ""),
        ("书单", "/category/book-list.html"),
        ("-", ""),
        ("周报", "/category/weekly.html"),
    )),
    ("我的", "/", (
        ("书", "/category/book.html"),
        ("影", "/category/movie.html"),
        ("音", "/category/music.html"),
        # ("-", ""),
        # ("店", "/category/shop/"),
        # ("食", "/category/food/"),
        ("-", ""),
        ("物", "/category/things.html"),
    )),
    ("关于", "/", (
        ("站长", "/pages/about.html"),
        ("网站", "/pages/about-website.html"),
        ("联系我", "/pages/contact.html"),
        ("-", ""),
        ("网站反馈", mailto),
    )),
)

CATEGORY_DICT = {
    'project': {'name': '项目', 'moment': '启动一个项目'},
    'development': {'name': '研发', 'moment': '记录一篇随笔'},
    'programming': {'name': '编程', 'moment': '记录一篇随笔'},

    'website': {'name': '网站', 'moment': '记录一条笔记'},
    'reading': {'name': '读书', 'moment': '记录一条笔记'},
    'digital': {'name': '数智', 'moment': '记录一条笔记'},
    'words': {'name': '言论', 'moment': '记录一条言论'},

    'article': {'name': '文章', 'moment': '创作一篇文章'},
    'software': {'name': '软件', 'moment': '记录一个软件'},
    'book-list': {'name': '书单', 'moment': '精选一款书单'},
    'weekly': {'name': '周报', 'moment': '汇报一次周报'},

    'book': {'name': '书', 'moment': '阅读一本书籍'},
    'movie': {'name': '影', 'moment': '观赏一部电影'},
    'music': {'name': '音', 'moment': '收藏一首音乐'},
    'things': {'name': '物', 'moment': '标记一个物品'},
}

GROWTH_DICT = {
    '1': {'img': 'seedling.svg', 'title': '幼苗'},
    '3': {'img': 'budding.svg', 'title': '发育中...'},
    '5': {'img': 'evergreen.svg', 'title': '常青树'},
}

JAVASCRIPT_HEAD = ''
JAVASCRIPT_FOOT = ''

PROJECTS = projects.get_list()
FRIENDS = friends.get_list()
COMMENT_NODES = comments.get_list()
COMMENT_ALL_URL = 'https://github.com/kaffa/kaffa.im/discussions'
