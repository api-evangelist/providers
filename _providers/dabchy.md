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
- group: auth
  href: https://artifacts.apis.io/dabchy/security/dabchy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dabchy-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.dabchy.com/blog/
- group: company
  title: ''
  type: Website
  url: https://dabchy.com
created: '2026-07-17'
description: Dabchy is a Tunisia-based online marketplace for buying and selling pre-owned and new lifestyle goods including fashion and clothing, accessories, home decor, sporting equipment, and books. Serving the Tunisian market in French (fr_TN), it lets individuals list their own items and discover deals from other sellers, positioning itself as a simple, fast, and secure platform for giving everyday objects a second life. Backed by 500 Global. As of this enrichment pass Dabchy publishes no public developer API, API documentation, developer portal, or machine-readable discovery surface; api.dabchy.com is a locked-down (HTTP 403) application backend and the public site is a client-rendered single-page app with no exposed spec.
image: https://www.dabchy.com/assets/icons/icon-512.webp
layout: provider
modified: '2026-10-06'
name: Dabchy
nav: Providers
network: true
overview: 'Dabchy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, E-Commerce, Fashion, and Secondhand.


  Dabchy''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - tunisia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 3.2
  provenance: null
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
screenshot: https://apis.io/screenshots/dabchy/dabchy-2026-08-07T164022.png
security:
- kind: domain-security
  name: Dabchy Domain Security
  slug: dabchy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dabchy
tags:
- Company
- Marketplace
- E-Commerce
- Fashion
- Secondhand
- Resale
- Tunisia
- Consumer
website: https://dabchy.com
---
