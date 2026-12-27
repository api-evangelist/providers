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
  href: https://artifacts.apis.io/osyva/security/osyva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osyva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osyva.com
created: '2026-07-17'
description: Osyva is a B2B commerce and procurement platform for the veterinary supply sector in Colombia and Latin America ("Gestiona tus compras veterinarias"), connecting veterinary clinics, distributors, and buyers to manage the ordering and purchasing of veterinary products and pharmaceuticals. Backed by 500 Global, Osyva runs a web and mobile application (osyva.com, osyva2go.com) and the related Hubu brand (hubu.com.co). Its platform is powered by internal API hosts (api.osyva.com, api.osyva2go.com), but as of this profile it publishes no public developer portal, documentation, or API specification, so its API surface is private.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osyva.png
layout: provider
modified: '2026-07-20'
name: Osyva
nav: Providers
network: true
overview: Osyva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, B2B Commerce, Procurement, and E-Commerce.
random_paper: 2
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/osyva/osyva-2026-08-07T191021.png
security:
- kind: domain-security
  name: Osyva Domain Security
  slug: osyva-domain-security
  summary_line: no transport/DNS hardening detected
slug: osyva
tags:
- Company
- Veterinary
- B2B Commerce
- Procurement
- E-Commerce
- Distribution
- AgTech
- Latin America
- Colombia
website: https://osyva.com
---
