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
api_count: 1
apis:
- description: Zaif API provides cryptocurrency exchange functionalities as documented.
  name: Zaif API
  slug: zaif-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zaif.jp/policy/privacy
- group: other
  href: https://artifacts.apis.io/zaif/hosts/zaif-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zaif-hosts.yml
- group: other
  href: https://artifacts.apis.io/zaif/vendors/zaif-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zaif-vendors.yml
- group: build
  href: https://artifacts.apis.io/zaif/packages/zaif-packages.yml
  title: ''
  type: SDKs
  url: packages/zaif-packages.yml
- group: build
  href: https://artifacts.apis.io/zaif/packages/zaif-packages.yml
  title: ''
  type: Packages
  url: packages/zaif-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://zaif.jp/news
- group: start
  title: ''
  type: Login
  url: https://zaif.jp/login
- group: auth
  href: https://artifacts.apis.io/zaif/security/zaif-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaif-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaif.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://zaif.jp/doc_reserve
- group: docs
  title: ''
  type: APIReference
  url: https://zaif.jp/api
- group: start
  title: ''
  type: GettingStarted
  url: https://zaif.jp/sp/signup/email
- group: operate
  title: ''
  type: Support
  url: https://support.zaif.jp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zaif.jp/terms
coverage:
  checked: '2026-11-16'
  detail: The API documentation is hosted on Read the Docs and rendered via JavaScript, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://zaif-api-document.readthedocs.io/ja/latest/index.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Zaif株式会社は日本の暗号資産交換業者で、暗号資産の販売所、取引所、ステーキング、カードサービスなど多様な金融サービスを提供しています。個人投資家向けに少額からの取引を可能にし、手数料無料の販売所や自動取引ツールを備え、初心者でも利用しやすいプラットフォームを目指しています。公式サイトではサービス概要、利用規約、プライバシーポリシー等が掲載されています。
image: https://d2p8taqyjofgrq.cloudfront.net/images/index/ogp-logo.png
layout: provider
modified: '2026-11-16'
name: Zaif
nav: Providers
network: true
overview: 'Zaif is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automatic Trading, Staking, and Payment Card.


  Zaif''s developer surface includes documentation, API reference, getting-started guide, support, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 16.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zaif Domain Security
  slug: zaif-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: zaif
tags:
- Automatic Trading
- Staking
- Payment Card
website: https://zaif.jp/
---
