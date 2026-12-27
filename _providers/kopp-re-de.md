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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Kopp Real Estate services, referenced in the website documentation.
  name: Kopp Real Estate API
  slug: real-estate
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kopp-re-de/llms/kopp-re-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kopp-re-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/kopp-re-de/well-known/kopp-re-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kopp-re-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/kopp-re-de/hosts/kopp-re-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kopp-re-de-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://kopp-re.de/blog/
- group: auth
  href: https://artifacts.apis.io/kopp-re-de/security/kopp-re-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kopp-re-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kopp-re.de/
- group: docs
  title: ''
  type: Documentation
  url: https://kopp-re.de/immobilienkompass/
- group: company
  title: ''
  type: About
  url: https://kopp-re.de/unternehmen/
- group: operate
  title: ''
  type: Contact
  url: https://kopp-re.de/kontakt/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kopp-re.de/datenschutz/
- group: other
  title: ''
  type: Imprint
  url: https://kopp-re.de/impressum/
created: '2026-11-13'
description: Kopp Real Estate GmbH is an owner‑operated boutique real‑estate agency based in Unterhaching near Munich, Germany. They offer comprehensive services for buying, selling, renting, and valuing residential and commercial properties across Munich and its surrounding region. The firm emphasizes personal client relationships, transparent fees, and utilizes modern tools including AI‑assisted market data analysis to support decision‑making for investors, families, and businesses.
image: https://kopp-re.de/wp-content/uploads/2026/08/2026-08-21_startseite_og_martin_mona_1200.webp
layout: provider
modified: '2026-11-13'
name: Kopp Real Estate GmbH
nav: Providers
network: true
overview: 'Kopp Real Estate GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Brokerage, Munich, Germany, and Property Services.


  Kopp Real Estate GmbH''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.4
      facet: regulatory
      mean: 20.6
      score: 4.6
      weight: 0.15
    base: 10.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kopp-re-de/kopp-re-de-2026-12-08T223341.png
security:
- kind: domain-security
  name: Kopp Real Estate GmbH Domain Security
  slug: kopp-re-de-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kopp-re-de
tags:
- Real Estate
- Brokerage
- Munich
- Germany
- Property Services
website: https://kopp-re.de/
---
