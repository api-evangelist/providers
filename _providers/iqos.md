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
  href: https://artifacts.apis.io/iqos/hosts/iqos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iqos-hosts.yml
- group: other
  href: https://artifacts.apis.io/iqos/vendors/iqos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iqos-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iqos.com/us/en/terms-of-use.html
- group: operate
  title: ''
  type: Support
  url: https://www.iqos.com/us/en/support/contact.html
- group: auth
  href: https://artifacts.apis.io/iqos/security/iqos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iqos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iqos.com
coverage:
  checked: '2026-12-04'
  detail: The public website presents only a login page and no machine‑readable API documentation or spec.
  evidence:
  - status: 200
    url: https://www.iqos.com/us/en/welcome-to-iqos-usa.html
  reason: partner-login
  state: gated
created: '2026-12-04'
description: IQOS is a heated tobacco product brand owned by Philip Morris International (PMI). It offers a range of electronic devices that heat tobacco sticks to deliver nicotine without combustion. The IQOS ecosystem includes devices, accessories, a mobile app, and a web portal for users to manage their accounts, find stores, and access support resources. The brand operates primarily in the United States and other markets, focusing on adult smokers seeking alternatives to traditional cigarettes.
layout: provider
modified: '2026-12-04'
name: Iqos
nav: Providers
network: true
overview: 'Iqos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Heated Tobacco, Nicotine Products, Retail, and Customer Service.


  Iqos'' developer surface includes support and 5 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/iqos/iqos-2026-12-08T221251.png
security:
- kind: domain-security
  name: Iqos Domain Security
  slug: iqos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iqos
tags:
- Heated Tobacco
- Nicotine Products
- Retail
- Customer Service
website: https://www.iqos.com
---
