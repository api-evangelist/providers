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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://sweepsouth.com
- group: company
  title: ''
  type: Blog
  url: https://sweepsouth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.sweepsouth.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sweepsouth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sweepsouth.com/privacy/
- group: auth
  href: https://artifacts.apis.io/shiftsouth/security/shiftsouth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiftsouth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shiftsouth/terms/shiftsouth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shiftsouth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shiftsouth/privacy/shiftsouth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shiftsouth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shiftsouth/eligibility/shiftsouth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shiftsouth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shiftsouth/ai-preferences/shiftsouth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shiftsouth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shiftsouth/data-license/shiftsouth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shiftsouth-data-license.yml
created: '2026-07-17'
description: ShiftSouth (Pty) Ltd operates SweepSouth, South Africa's first on-demand home services marketplace, launched in 2014. The platform connects roughly 250,000 customers with about 6,500 vetted home-services professionals ("SweepStars") across Cape Town, Johannesburg, Sandton, Centurion, Pretoria, Durban, Umhlanga, Stellenbosch, Paarl and other South African cities. Services span on-demand and express indoor cleaning, office and Airbnb turnover cleaning, laundry and ironing, elder care, Mom's Helper and childcare, dog walking, gardening and pool maintenance, plus full-time placements of housekeepers, nannies and carers and a MyHome Hub subscription for managing private domestic workers. Professionals are background-checked, reference-verified and insured. SweepSouth is a 500 Global portfolio company and has won the Forbes Africa Women Innovation Award (2020) and the World Economic Forum Breakthrough Female Innovators Award (2017). It is a consumer marketplace with mobile apps for
  iOS and Android and does not publish a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shiftsouth.png
layout: provider
mcp_servers:
- description: Remote MCP server at sweepsouth.com over HTTP.
  name: ShiftSouth MCP Server
  slug: shiftsouth
modified: '2026-07-21'
name: ShiftSouth
nav: Providers
network: true
overview: 'ShiftSouth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Marketplace, On-Demand, and Cleaning.


  ShiftSouth''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 12.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shiftsouth/shiftsouth-2026-09-02T155207.png
security:
- kind: domain-security
  name: ShiftSouth Domain Security
  slug: shiftsouth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shiftsouth
tags:
- Company
- Home Services
- Marketplace
- On-Demand
- Cleaning
- South Africa
- Consumer
- Gig Economy
website: https://sweepsouth.com
---
