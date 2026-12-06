# -*- coding: utf-8 -*-
# 20261206 添加：系列插件，按 SERIES 配置生成 /series/ 总览与各系列列表页，
# 系列是人工策展的内容组，与分类、标签并列的作者维度。
import logging
import os

from pelican import signals

logger = logging.getLogger(__name__)


def generate_series(generator):
    conf = generator.settings.get('SERIES') or []
    if not conf:
        return
    try:
        by_slug = {article.slug: article for article in generator.articles}
        items = []
        for item in conf:
            slug = item.get('slug')
            if not slug:
                logger.warning('series: 缺少 slug，跳过 %r', item.get('name'))
                continue
            slugs = item.get('articles') or ()
            missing = [s for s in slugs if s not in by_slug]
            if missing:
                logger.warning('series: %s 未匹配到文章 %s', slug, missing)
            articles = [by_slug[s] for s in slugs if s in by_slug]
            articles.sort(key=lambda a: a.date, reverse=True)
            items.append((item, articles))

        env = generator.env
        context = generator.context
        out = generator.output_path
        series_dir = os.path.join(out, 'series')
        os.makedirs(series_dir, exist_ok=True)

        # 插件直出绕过了 writer 的相对 URL 处理，置空 SITEURL 改用根绝对路径，
        # 保证本地预览与线上一致
        page_context = dict(context, SITEURL='')

        tpl_item = env.get_template('series_item.html')
        for item, articles in items:
            html = tpl_item.render(
                dict(page_context, series_item=item, series_articles=articles))
            path = os.path.join(series_dir, '%s.html' % item['slug'])
            with open(path, 'w', encoding='utf-8') as f:
                f.write(html)
            logger.info('Writing series page %s (%d articles)', path, len(articles))

        tpl_index = env.get_template('series.html')
        html = tpl_index.render(dict(page_context, series_all=items))
        with open(os.path.join(out, 'series.html'), 'w', encoding='utf-8') as f:
            f.write(html)
        logger.info('Writing series index series.html (%d series)', len(items))
    except Exception:
        logger.exception('series: 生成系列页失败')


def register():
    signals.article_generator_finalized.connect(generate_series)
