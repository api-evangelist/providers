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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Goodmoney financial services (no public spec discovered)
  name: Goodmoney API
  slug: goodmoney-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/goodmoney/llms/goodmoney-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodmoney-llms.txt
- group: agent
  href: https://artifacts.apis.io/goodmoney/well-known/goodmoney-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodmoney-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodmoney/hosts/goodmoney-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodmoney-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodmoney/vendors/goodmoney-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodmoney-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goodmoney/security/goodmoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodmoney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodmoney.co
created: '2026-12-02'
description: Goodmoney is a fintech platform that aims to simplify personal finance management and investment for its users. It offers tools for budgeting, automated savings, and access to diversified investment portfolios, targeting both novice and experienced investors. The service emphasizes transparency, low fees, and user-friendly interfaces across web and mobile applications, striving to empower individuals to take control of their financial future.
layout: provider
modified: '2026-12-02'
name: Goodmoney
nav: Providers
network: true
overview: Goodmoney is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 17
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 4.0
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
screenshot: https://apis.io/screenshots/goodmoney/goodmoney-2026-12-08T212903.png
security:
- kind: domain-security
  name: Goodmoney Domain Security
  slug: goodmoney-domain-security
  summary_line: TLSv1.3 · HSTS
slug: goodmoney
tags:
- Company
website: https://www.goodmoney.co
---
