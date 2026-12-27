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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Zacatrus e‑commerce platform, providing product listings and store information.
  name: Zacatrus API
  slug: zacatrus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/zacatrus-es/llms/zacatrus-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zacatrus-es-llms.txt
- group: agent
  href: https://artifacts.apis.io/zacatrus-es/well-known/zacatrus-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zacatrus-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/zacatrus-es/hosts/zacatrus-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zacatrus-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/zacatrus-es/vendors/zacatrus-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zacatrus-es-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zacatrus.es/privacy-policy-cookie-restriction-mode
- group: start
  title: ''
  type: Login
  url: https://zacatrus.es/customer/account/login/
- group: company
  title: ''
  type: Blog
  url: https://zacatrus.es/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zacatrus
- group: auth
  href: https://artifacts.apis.io/zacatrus-es/security/zacatrus-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zacatrus-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zacatrus.es/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing the API host and docs pages.
  evidence:
  - status: 200
    url: https://zacatrus.es/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Zacatrus is a Spanish online retailer specializing in board games, card games, role‑playing games and related accessories. Founded in Spain, it operates physical stores in several cities and offers free home delivery for orders over €50. The site provides detailed product listings, customer reviews, and a community hub for hobby enthusiasts.
layout: provider
modified: '2026-11-28'
name: Zacatrus
nav: Providers
network: true
overview: 'Zacatrus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Board Games, Retail, E-Commerce, Spanish, and Hobby.


  Zacatrus'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zacatrus Domain Security
  slug: zacatrus-es-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zacatrus-es
tags:
- Board Games
- Retail
- E-Commerce
- Spanish
- Hobby
website: https://zacatrus.es/
---
