# -*- coding: utf-8 -*-
# 20261206 添加：3.0 门厅改版后，旧分页 URL（index2..N）保留为跳转桩，
# 跳转到时间流对应分页，保证外部收录与书签不失效。
import logging
import math
import os

from pelican import signals

logger = logging.getLogger(__name__)

STUB_TEMPLATE = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>页面已迁移 | Kaffa.im</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
</head>
<body style="font-family: sans-serif; padding: 2em;">
<p>此页已并入时间流：<a href="{target}">{target}</a></p>
</body>
</html>
'''


def generate_stubs(generator):
    conf = generator.settings.get('PAGER_STUB') or {}
    if not conf.get('enabled', False):
        return
    per_page = generator.settings.get('DEFAULT_PAGINATION') or 0
    if not per_page:
        return
    try:
        orphans = generator.settings.get('DEFAULT_ORPHANS', 0)
        count = len(generator.articles)
        pages = max(1, int(math.ceil(max(1, count - orphans) / float(per_page))))
        pattern = conf.get('target', '/timeline/{n}.html')
        out = generator.output_path
        for n in range(2, pages + 1):
            target = pattern.format(n=n)
            path = os.path.join(out, 'index%d.html' % n)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(STUB_TEMPLATE.format(target=target))
            logger.info('Writing stub %s -> %s', path, target)
    except Exception:
        logger.exception('pager_stub: 生成重定向桩失败')


def register():
    signals.article_generator_finalized.connect(generate_stubs)
