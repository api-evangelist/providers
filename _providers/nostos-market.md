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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to NOSTOS retro game guides and related content.
  name: NOSTOS Guides API
  slug: nostos-guides-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nostos-market/llms/nostos-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nostos-market-llms.txt
- group: agent
  href: https://artifacts.apis.io/nostos-market/well-known/nostos-market-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nostos-market-well-known.yml
- group: other
  href: https://artifacts.apis.io/nostos-market/hosts/nostos-market-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nostos-market-hosts.yml
- group: other
  href: https://artifacts.apis.io/nostos-market/vendors/nostos-market-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nostos-market-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nostos.market/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nostos.market/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://nostos.market/press
- group: docs
  title: ''
  type: Documentation
  url: https://nostos.market/guides
- group: auth
  href: https://artifacts.apis.io/nostos-market/security/nostos-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nostos-market-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nostos.market/
coverage:
  checked: '2026-11-19'
  detail: Documentation is HTML pages without machine‑readable OpenAPI/AsyncAPI specs.
  evidence:
  - status: 200
    url: https://nostos.market/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NOSTOS is a retro game and vintage apparel shop located in Duluth, GA, serving the Gwinnett area. It offers a curated selection of classic video games, consoles, imports, and vintage clothing. Customers can buy, sell, or trade items with transparent pricing displayed up front, fostering a community of collectors and enthusiasts. The store emphasizes local heritage and provides a physical storefront experience alongside online browsing.
image: https://nostos.market/assets/logo-square.png
layout: provider
modified: '2026-11-19'
name: NOSTOS
nav: Providers
network: true
overview: 'NOSTOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retro Gaming, Vintage Apparel, E-Commerce, and Duluth GA.


  NOSTOS''s developer surface includes documentation and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NOSTOS Domain Security
  slug: nostos-market-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nostos-market
tags:
- Company
- Retro Gaming
- Vintage Apparel
- E-Commerce
- Duluth GA
website: https://nostos.market/
---
