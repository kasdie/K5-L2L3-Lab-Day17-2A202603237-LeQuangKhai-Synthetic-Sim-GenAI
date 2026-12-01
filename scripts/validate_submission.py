"""Validate Day 17 artifacts without changing instructor labels or AI images."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml
from simkit.labels import ROAD


def main():
    paths = sorted((ROOT / 'ai_images').glob('*.png'))
    assert 20 <= len(paths) <= 30, 'Expected 20–30 PNG images'
    groups = Counter(p.stem.split('_')[0] for p in paths)
    assert set(groups) == {f'g{i}' for i in range(1, 6)}
    assert all(n >= 4 for n in groups.values())
    sizes, hashes = {}, {}
    for p in paths:
        assert re.fullmatch(r'g[1-5]_\d{2}\.png', p.name)
        with Image.open(p) as image:
            image.verify()
        with Image.open(p) as image:
            sizes[p.name] = image.size
        hashes[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
    assert len(set(hashes.values())) == len(paths), 'Duplicate image bytes'
    prompts = json.loads((ROOT / 'report/prompts.json').read_text())
    assert set(prompts) == {p.stem for p in paths}, 'Prompt/image mismatch'
    assert all(isinstance(p, str) and p.strip() for p in prompts.values())
    found = parse_xml(ROOT / 'ai_images/boxes.xml', 'Day17-ai-images', sizes, ROAD)
    counts = Counter()
    per_image = {}
    for name, boxes in found.items():
        assert boxes, f'Empty annotations: {name}'
        seen = set()
        for box in boxes:
            x1, y1, x2, y2 = box['bounds']
            assert x2-x1 >= 20 and y2-y1 >= 20, f'Small box: {name}'
            key = (box['label'], *box['bounds'])
            assert key not in seen, f'Duplicate box: {name}'
            seen.add(key)
            counts[box['label']] += 1
        per_image[name] = dict(Counter(b['label'] for b in boxes))
    review = (ROOT / 'report/carla_review.md').read_text()
    sections = re.split(r'^## \d+\. ', review, flags=re.M)[1:]
    assert len(sections) == 30
    names = []
    for section in sections:
        names.append(section.splitlines()[0])
        for field in ['Hiện trạng', 'Nhận xét nhãn', 'Cần cải thiện kịch bản']:
            assert re.search(rf'\*\*{field}:\*\*\s+\S', section), field
    labels = json.loads((ROOT / 'labels_carla/objects.json').read_text())
    assert set(names) == set(labels)
    carla = Counter()
    small = null = 0
    for name, objects in labels.items():
        with Image.open(ROOT / 'labels_carla/instance' / name) as im:
            instance = np.array(im)
        with Image.open(ROOT / 'labels_carla/class' / name) as im:
            semantic = np.array(im)
        for obj in objects:
            mask = instance == obj['instance_id']
            yy, xx = np.where(mask)
            actual = ([int(xx.min()), int(yy.min()), int(xx.max()-xx.min()+1),
                       int(yy.max()-yy.min()+1)] if len(xx) else None)
            assert actual == obj['bbox_xywh'], (name, obj['instance_id'], 'bbox')
            assert int(mask.sum()) == obj['visible_pixels']
            if actual:
                assert np.all(semantic[mask] == {'person': 1, 'car': 2, 'bus': 3}[obj['class']])
                carla[obj['class']] += 1
                small += int(actual[2] < 20 or actual[3] < 20)
            else:
                null += 1
    result = {'status': 'PASS', 'ai_images': len(paths), 'groups': dict(groups),
              'ai_boxes': dict(counts), 'total_ai_boxes': sum(counts.values()),
              'occluded_ai_boxes': sum(b['occluded'] == '1' for bs in found.values() for b in bs),
              'per_image': per_image, 'carla_reviews': len(sections),
              'carla_visible_objects': dict(carla), 'carla_small_boxes': small,
              'carla_null_boxes': null, 'sha256': hashes,
              'scope': 'Structural checks and CARLA mask consistency; visual annotation quality is reviewed separately.'}
    (ROOT / 'report/validation.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in {'per_image', 'sha256'}}, indent=2))


if __name__ == '__main__':
    main()
