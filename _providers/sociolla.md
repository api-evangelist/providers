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
  href: https://artifacts.apis.io/sociolla/hosts/sociolla-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sociolla-hosts.yml
- group: other
  href: https://artifacts.apis.io/sociolla/vendors/sociolla-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sociolla-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sociolla/security/sociolla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sociolla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sociolla.com
created: '2026-12-22'
description: Sociolla is the Indonesian beauty retail brand of PT Social Bella Indonesia, a Jakarta company founded in 2015 by Christopher Madiam, John Marco Rasjid and Chrisanti Indiana. It began as a beauty e-commerce site and grew into an omnichannel beauty ecosystem with physical stores in Indonesia, Vietnam and Singapore, alongside the SOCO community platform, the Beauty Journal online media, Lilla by Sociolla for mothers, and a brand distribution and development business. No public developer API or documentation was found; the company website refuses automated access.
layout: provider
modified: '2026-12-24'
name: Sociolla
nav: Providers
network: true
overview: Sociolla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, E-Commerce, Retail, and Cosmetics.
random_paper: 14
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 8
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sociolla Domain Security
  slug: sociolla-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sociolla
tags:
- Company
- Beauty
- E-Commerce
- Retail
- Cosmetics
- Indonesia
- Southeast Asia
website: https://sociolla.com
---
