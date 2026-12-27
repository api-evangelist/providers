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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Mokobara e‑commerce platform
  name: Mokobara GraphQL API
  slug: mokobara-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mokobara/llms/mokobara-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mokobara-llms.txt
- group: agent
  href: https://artifacts.apis.io/mokobara/well-known/mokobara-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mokobara-well-known.yml
- group: other
  href: https://artifacts.apis.io/mokobara/hosts/mokobara-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mokobara-hosts.yml
- group: other
  href: https://artifacts.apis.io/mokobara/vendors/mokobara-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mokobara-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mokobara.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/mokobara/security/mokobara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mokobara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mokobara.com
created: '2026-12-16'
description: Mokobara is an Indian e‑commerce brand specializing in luggage, suitcases, backpacks, and travel accessories. The company operates an online storefront at mokobara.com, offering a wide range of products across categories such as cabin luggage, check‑in bags, kids backpacks, and premium accessories. Their site provides product listings, store locator information for multiple Indian cities, and contact details for customer support.
image: http://mokobara.com/cdn/shop/files/LOGO_8ef2ed06-13ad-437e-b633-4e54c047d091.png?v=1690797159
layout: provider
modified: '2026-12-16'
name: Mokobara
nav: Providers
network: true
overview: Mokobara is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Luggage, Travel Accessories, and India.
random_paper: 4
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mokobara Domain Security
  slug: mokobara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mokobara
tags:
- Company
- E-Commerce
- Luggage
- Travel Accessories
- India
website: https://mokobara.com
---
