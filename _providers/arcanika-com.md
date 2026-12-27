---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/arcanika-com/llms/arcanika-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcanika-com-llms.txt
- group: other
  href: https://artifacts.apis.io/arcanika-com/hosts/arcanika-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcanika-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://arcanika.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcanika.com/ru/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://arcanika.com/ru/login
- group: auth
  href: https://artifacts.apis.io/arcanika-com/security/arcanika-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcanika-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcanika.com/
- group: company
  title: ''
  type: Blog
  url: https://arcanika.com/ru/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://arcanika.com/ru/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arcanika.com/ru/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://arcanika.com/ru/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://arcanika.com/ru/about
- group: other
  href: https://artifacts.apis.io/arcanika-com/privacy/arcanika-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcanika-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: The site provides tarot reading services with no public API or machine‑readable contract.
  evidence:
  - status: 200
    url: https://arcanika.com/
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: 'Авторский сервис онлайн-раскладов Таро и значений карт. Эксклюзивная авторская система толкования Arcanika. Любую страницу можно получить в Markdown: допиши `.md` к адресу или пришли заголовок `Accept: text/markdown`. ## Значения карт - Полный справочник Таро: 22 Старших Аркана и 56 Младших арканов по 4 мастям. Школы Уэйт-Смит, Марсельская, Тота. Поиск, фильтр по типам, переключатель колод, прямое и перевёрнутое значения. ## Расклады - Онлайн‑расклады Таро на любовь, карьеру, деньги, будущее и выбор. Первый расклад бесплатно. Тёплый, человечный подход без шаблонов.'
image: https://arcanika.com/og-image.png
layout: provider
modified: '2026-11-01'
name: Arcanika
nav: Providers
network: true
overview: 'Arcanika is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tarot, Divination, Astrology, Numerology, and Human Design.


  Arcanika''s developer surface includes support, engineering blog, pricing, documentation, getting-started guide, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 19.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcanika-com/arcanika-com-2026-12-08T192741.png
security:
- kind: authentication
  name: Arcanika Authentication
  slug: arcanika-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Arcanika Domain Security
  slug: arcanika-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arcanika-com
tags:
- Tarot
- Divination
- Astrology
- Numerology
- Human Design
website: https://arcanika.com/
---
