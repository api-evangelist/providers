---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/getcourse/conformance/getcourse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcourse-conformance.yml
- group: other
  href: https://artifacts.apis.io/getcourse/hosts/getcourse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcourse-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getcourse.ru/
- group: start
  title: ''
  type: Login
  url: https://getcourse.ru/cms/system/login
- group: auth
  href: https://artifacts.apis.io/getcourse/security/getcourse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcourse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcourse.ru
- group: docs
  title: ''
  type: Documentation
  url: https://getcourse.ru/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcourse.ru/privacy_policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcourse.ru/oferta
- group: commercial
  title: ''
  type: Pricing
  url: https://getcourse.ru/prices
- group: company
  title: ''
  type: Blog
  url: https://getcourse.ru/main_blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://getcourse.ru
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GetCourse – платформа для запуска онлайн‑курсов и школ, предоставляющая комплексный набор инструментов для создания и продажи образовательных программ. Сервис объединяет конструктор курсов, систему приёма платежей, автоматизацию маркетинга, аналитику и поддержку учеников. По данным компании, более 50 000 клиентов используют платформу, а совокупный доход онлайн‑школ на GetCourse в 2025 году превысил 158 млрд руб. Платформа позиционируется как «всё в одном» решение для преподавателей и бизнесов, желающих быстро выйти на рынок онлайн‑образования.
layout: provider
modified: '2026-12-02'
name: GetCourse
nav: Providers
network: true
overview: 'GetCourse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include LMS and CRM.


  GetCourse''s developer surface includes documentation, pricing, engineering blog, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 35.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getcourse/getcourse-2026-12-08T212027.png
security:
- kind: domain-security
  name: GetCourse Domain Security
  slug: getcourse-domain-security
  summary_line: TLSv1.2 · DMARC
slug: getcourse
tags:
- LMS
- CRM
website: https://getcourse.ru
---
