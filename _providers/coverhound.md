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
  href: https://artifacts.apis.io/coverhound/security/coverhound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverhound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coverhound.com
- group: company
  title: ''
  type: Blog
  url: https://www.coverhound.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.coverhound.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coverhound.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bbinsurance.com/privacy-statement/
created: '2026-07-17'
description: 'CoverHound is an InsurTech marketplace, now part of Brown & Brown, Inc. (NYSE: BRO), that lets consumers and small businesses compare and buy insurance online from A-rated carriers across all 50 states. Its platform covers personal lines — auto, homeowners, and renters — alongside business insurance including general liability, workers'' compensation, professional liability, commercial auto, cyber, and directors & officers coverage. Founded in 2010 and headquartered in Carpinteria, California, CoverHound provides digital quote comparison, agent-assisted purchasing, and an insurance learning center. It operates as a consumer/SMB web marketplace and publishes no public developer program, API, or technical documentation surface.'
image: https://cdn.prod.website-files.com/5fb811e2d3b0e2c2b1d7b5da/609e9448a6dda5d103c85afb_seoCityImage.png
layout: provider
modified: '2026-07-18'
name: CoverHound
nav: Providers
network: true
overview: 'CoverHound is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Insurance Marketplace.


  CoverHound''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 16.6
      score: 4.3
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coverhound/coverhound-2026-07-25T210553.png
security:
- kind: domain-security
  name: CoverHound Domain Security
  slug: coverhound-domain-security
  summary_line: TLSv1.3 · HSTS
slug: coverhound
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Insurance Marketplace
- Comparison Shopping
- Small Business Insurance
website: https://coverhound.com
---
