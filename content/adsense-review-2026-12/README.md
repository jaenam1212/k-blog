# AdSense 재심사 대비 콘텐츠 보강 (2026-12-10)

2026-12-03 반려 사유 "가치가 별로 없는 콘텐츠" 대응으로, 본문이 100~160단어 수준이던
초기 11월 글 20건에 편집 섹션(`sections`)과 FAQ(`faq`)를 4개 언어로 추가한 원본 데이터입니다.

- 적용 스크립트: `apply_content.py` (루트)
- 적용 대상: Supabase `posts.data.i18n.<lang>.sections` / `.faq`
- 기존 필드(description, tasteReview, tips, images, exampleItems)는 건드리지 않습니다.
- 되돌리기: 각 글의 `sections`/`faq` 키를 삭제하면 보강 이전 상태로 돌아갑니다.

    python3 apply_content.py content/adsense-review-2026-12/content_batch1.json --dry-run
