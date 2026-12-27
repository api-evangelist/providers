---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: API for Propely property marketplace, documented at https://propely.sg/en
  name: Propely API
  slug: propely-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/propely-sg/plans/propely-sg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propely-sg-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/propely-sg/llms/propely-sg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propely-sg-llms.txt
- group: other
  href: https://artifacts.apis.io/propely-sg/hosts/propely-sg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propely-sg-hosts.yml
- group: other
  href: https://artifacts.apis.io/propely-sg/vendors/propely-sg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propely-sg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/propely-sg/security/propely-sg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propely-sg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propely.sg/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propely.sg/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propely.sg/en/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://propely.sg/en/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://propely.sg/en/about
coverage:
  checked: '2026-11-22'
  detail: GraphQL and MCP endpoints return 401, indicating API requires authentication.
  evidence:
  - status: 401
    url: https://api.propely.sg/graphql
  - status: 401
    url: https://api.propely.sg/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Propely is Singapore’s first verified owner‑direct property marketplace, reimagining how Singaporeans buy and sell property. It enables verified owners to list their condos directly, while buyers can browse, contact, and negotiate without traditional agents. The platform offers transparent pricing, integrated calculators, and end‑to‑end support throughout the transaction journey, aiming to make property transactions open, efficient, and trustworthy.
image: https://propely.sg/images/og-home-v2.jpg
layout: provider
modified: '2026-11-22'
name: Propely
nav: Providers
network: true
overview: 'Propely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property, Marketplace, Singapore, Real Estate, and Fintech.


  Propely''s developer surface includes pricing, getting-started guide, and 8 more developer resources.'
plans:
- name: Propely Plans Pricing
  plan_count: 2
  slug: propely-sg-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Propely Domain Security
  slug: propely-sg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: propely-sg
tags:
- Property
- Marketplace
- Singapore
- Real Estate
- Fintech
website: https://propely.sg/
---
