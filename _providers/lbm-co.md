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
- description: US LBM developer API providing access to product, order, and location data.
  name: US LBM API
  slug: us-lbm-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/lbm-co/hosts/lbm-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lbm-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/lbm-co/vendors/lbm-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lbm-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uslbm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uslbm.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://uslbm.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://uslbm.com/about/leadership/
- group: operate
  title: ''
  type: ChangeLog
  url: https://uslbm.com/news/releases/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.uslbm.com/
- group: auth
  href: https://artifacts.apis.io/lbm-co/security/lbm-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lbm-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uslbm.com/
coverage:
  checked: '2026-11-15'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.uslbm.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: US LBM is one of the largest building products distributors in the United States, operating over 450 locations nationwide under multiple brand names. The company provides a wide range of building materials to custom home builders, national builders, and specialty contractors, emphasizing local service, expertise, and a people‑first culture. It focuses on continuous improvement, sustainability, and community impact across its extensive network.
layout: provider
modified: '2026-11-15'
name: US LBM
nav: Providers
network: true
overview: 'US LBM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Building Materials Distribution, Specialty Building Materials, Home Builders, and Contractors.


  US LBM''s developer surface includes changelog, documentation, and 8 more developer resources.'
plans:
- name: US LBM Plans Pricing
  plan_count: 0
  slug: lbm-co-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lbm-co/lbm-co-2026-12-08T224104.png
security:
- kind: domain-security
  name: US LBM Domain Security
  slug: lbm-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lbm-co
tags:
- Building Materials Distribution
- Specialty Building Materials
- Home Builders
- Contractors
website: https://uslbm.com/
---
