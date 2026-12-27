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
- group: other
  href: https://artifacts.apis.io/arsagapartners/hosts/arsagapartners-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arsagapartners-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.arsaga.jp/news/
- group: auth
  href: https://artifacts.apis.io/arsagapartners/security/arsagapartners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arsagapartners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arsaga.jp
- group: company
  title: ''
  type: Blog
  url: https://www.arsaga.jp/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arsaga.jp/privacy-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.arsaga.jp/security-policy/
- group: other
  href: https://artifacts.apis.io/arsagapartners/privacy/arsagapartners-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arsagapartners-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/arsagapartners
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: Arsagapartners, operating as アルサーガパートナーズ株式会社, is a Japan‑based consulting and technology firm delivering end‑to‑end digital transformation (DX) solutions. It offers consulting, system development, AI services, and a suite of AI‑powered tools such as ARSAGA VIDEO CREATE and Chatty. The company combines a team of 100 consultants and 300 engineers to support clients across various industries, focusing on AI, web marketing, and custom software development.
image: https://www.arsaga.jp/wp/wp-content/uploads/2025/11/og-image.jpg
layout: provider
modified: '2026-09-26'
name: Arsagapartners
nav: Providers
network: true
overview: 'Arsagapartners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Artificial Intelligence, Software Development, and Japan.


  Arsagapartners'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 8.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arsagapartners/arsagapartners-2026-10-11T100400.png
security:
- kind: domain-security
  name: Arsagapartners Domain Security
  slug: arsagapartners-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arsagapartners
tags:
- Company
- Consulting
- Artificial Intelligence
- Software Development
- Japan
website: https://www.arsaga.jp
---
