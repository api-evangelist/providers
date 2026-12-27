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
  href: https://artifacts.apis.io/oneniceapp-com/hosts/oneniceapp-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oneniceapp-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/oneniceapp-com/security/oneniceapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneniceapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oneniceapp.com/
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.oneniceapp.com/sneaker/index
coverage:
  checked: '2026-12-23'
  detail: nice ships a consumer sneaker-resale app; its rendered site (www.oneniceapp.com/sneaker/*) links only about, contact, careers, seller-onboarding and a niceChain page that describes an enterprise-developer blockchain service with no docs, API reference or signup, and api.oneniceapp.com answers 404 at its root.
  evidence:
  - status: 200
    url: https://www.oneniceapp.com/sneaker/index
  - status: 200
    url: https://www.oneniceapp.com/sneaker/niceChain
  - status: 404
    url: https://api.oneniceapp.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: nice (nice-潮流玩艺) is a Chinese sneaker, streetwear and fashion-lifestyle community and resale marketplace app operated by Beijing Jizan Technology Co., Ltd. (北京极赞科技有限公司), with a professional authentication center for resold goods and a seller onboarding program. Its site also describes "nice链" (niceChain), a consortium blockchain network offered to enterprise developers for on-chain data, points and file storage, but publishes no developer documentation, API reference or access path for it. Backed by Coatue.
layout: provider
modified: '2026-12-23'
name: nice
nav: Providers
network: true
overview: nice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sneakers, Streetwear, Resale Marketplace, and E-Commerce.
random_paper: 22
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: nice Domain Security
  slug: oneniceapp-com-domain-security
  summary_line: TLSv1.2
slug: oneniceapp-com
tags:
- Company
- Sneakers
- Streetwear
- Resale Marketplace
- E-Commerce
- Mobile App
- China
- Blockchain
website: https://www.oneniceapp.com/
---
