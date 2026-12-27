---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/transkriba-ru/plans/transkriba-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transkriba-ru-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/transkriba-ru/llms/transkriba-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transkriba-ru-llms.txt
- group: other
  href: https://artifacts.apis.io/transkriba-ru/hosts/transkriba-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transkriba-ru-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://transkriba.ru/login
- group: auth
  href: https://artifacts.apis.io/transkriba-ru/security/transkriba-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transkriba-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transkriba.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://transkriba.ru/razrabotchikam
- group: docs
  title: ''
  type: APIReference
  url: https://transkriba.ru/mcp
- group: operate
  title: ''
  type: Support
  url: https://transkriba.ru/kontakty
- group: company
  title: ''
  type: Blog
  url: https://transkriba.ru/stati
- group: commercial
  title: ''
  type: Pricing
  url: https://transkriba.ru/pricing
coverage:
  checked: '2026-11-27'
  detail: Only an MCP endpoint is available, no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 405
    url: https://transkriba.ru/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Транскриба предоставляет онлайн‑сервис автоматической расшифровки аудио и видео в текст на русском языке. Сервис превращает русскую речь в читаемый текст, поддерживает форматы TXT, DOCX, SRT, VTT, работает с файлами до 10 часов и 8 ГБ. Технологический стек включает модели GigaAM, Whisper, pyannote и OpenRouter, обеспечивая высокую точность распознавания. Пользователи могут бесплатно попробовать первые 60 секунд, а далее оплачивают по тарифам, указанным на странице цен. Сервис ориентирован на бизнес‑клиентов, журналистов, подкастеров и образовательные учреждения.
image: https://transkriba.ru/icon-512.png
layout: provider
modified: '2026-11-26'
name: Транскриба
nav: Providers
network: true
overview: 'Транскриба is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Transcription, Russian, and Software-as-a-Service.


  Транскриба''s developer surface includes documentation, API reference, support, engineering blog, pricing, and 6 more developer resources.'
plans:
- name: Транскриба Plans Pricing
  plan_count: 4
  slug: transkriba-ru-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Транскриба Domain Security
  slug: transkriba-ru-domain-security
  summary_line: TLSv1.3 · DMARC
slug: transkriba-ru
tags:
- Audio
- Transcription
- Russian
- Software-as-a-Service
website: https://transkriba.ru/
---
