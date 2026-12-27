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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 9.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Seller Center provides APIs for sellers to manage listings, orders, and payouts. Documentation requires authentication via login.
  name: Seller Center
  slug: seller-center
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sasom/llms/sasom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sasom-llms.txt
- group: agent
  href: https://artifacts.apis.io/sasom/well-known/sasom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sasom-well-known.yml
- group: other
  href: https://artifacts.apis.io/sasom/hosts/sasom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sasom-hosts.yml
- group: other
  href: https://artifacts.apis.io/sasom/vendors/sasom-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sasom-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.sasom.co.th/
- group: start
  href: https://portal.sasom.co.th/
  title: ''
  type: DeveloperPortal
  url: https://portal.sasom.co.th/?utm_source=website&utm_medium=banner-top-nav-button&utm_id=banner
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sasom.co.th/
- group: auth
  href: https://artifacts.apis.io/sasom/security/sasom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sasom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sasom.co.th
created: '2026-12-21'
description: Sasom (สสม) is a Thai mobile application and platform that aggregates authentic streetwear and brand‑name sneakers from major labels such as Nike, Jordan, adidas, New Balance and more. Users can collect, trade, and purchase limited‑edition items, with verified authenticity guarantees. The service offers a curated marketplace, personalized deals, and a community‑driven discovery experience, supporting both Thai and English languages.
image: https://d2cva83hdk3bwc.cloudfront.net/SASOM_Profile.png
layout: provider
modified: '2026-12-21'
name: Sasom
nav: Providers
network: true
overview: 'Sasom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile App, Streetwear, Marketplace, and Thailand.


  Sasom''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sasom Domain Security
  slug: sasom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sasom
tags:
- Company
- Mobile App
- Streetwear
- Marketplace
- Thailand
website: https://sasom.co.th
---
