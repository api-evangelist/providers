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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/oda/security/oda-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oda-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/oda/llms/oda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oda-llms.txt
- group: auth
  href: https://artifacts.apis.io/oda/well-known/oda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oda-security.txt
- group: agent
  href: https://artifacts.apis.io/oda/well-known/oda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oda-well-known.yml
- group: other
  href: https://artifacts.apis.io/oda/hosts/oda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oda-hosts.yml
- group: other
  href: https://artifacts.apis.io/oda/vendors/oda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oda-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oda.com/no/legal/personvern/
- group: company
  title: ''
  type: Newsroom
  url: https://oda.com/no/products/news/
- group: start
  title: ''
  type: Login
  url: https://oda.com/no/user/login/
- group: auth
  href: https://artifacts.apis.io/oda/security/oda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oda/security/oda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oda.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://oda.com/mcp
  - status: 200
    url: https://oda.com
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Oda is a Norwegian online grocery retailer offering home delivery of food, beverages, and household items. The platform provides a wide selection of fresh produce, pantry staples, ready‑made meals, and everyday essentials, delivered to customers’ doors at low prices. Oda focuses on sustainability, efficient logistics, and a user‑friendly shopping experience across Norway.
image: https://cdn.sanity.io/images/1teetjp9/production/3fdb280d91ffa91f844131ffa1b013bc7720156f-1920x1603.png?w=1200&h=630&fit=crop
layout: provider
modified: '2026-12-17'
name: Oda
nav: Providers
network: true
overview: Oda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Retail, Delivery, and Norway.
random_paper: 28
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oda Domain Security
  slug: oda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Oda Vulnerability Disclosure
  slug: oda-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oda
tags:
- Company
- Grocery
- Retail
- Delivery
- Norway
website: https://oda.com
---
