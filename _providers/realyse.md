---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: 'Data API delivering a constant feed of UK residential property data across Planning & Policy, Demographics, Market, Land & Ownership, and Amenities endpoints. Onboarded via the REalyse sales team; no '
  name: REalyse Data API
  slug: realyse-data-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/realyse/security/realyse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realyse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.realyse.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.realyse.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.realyse.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.realyse.com/api
- group: start
  title: ''
  type: SignUp
  url: https://www.realyse.com/trial-sign-up
- group: start
  title: ''
  type: Login
  url: https://platform.realyse.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/61acde1e4b656fb305b1f189/62babacbf04e59f387888359_REalyse%2B-%2BTerms%2Bof%2BUse%2B(API).pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/61acde1e4b656fb305b1f189/63edca4f3f550933ece5a0c9_REalyse%20-%20Privacy%20Policy.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/realyse-uk-/
- group: commercial
  href: https://artifacts.apis.io/realyse/terms/realyse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realyse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realyse/privacy/realyse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realyse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/realyse/eligibility/realyse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realyse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/realyse/data-license/realyse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/realyse-data-license.yml
created: '2026-07-17'
description: REalyse is a UK residential property data platform that aggregates more than 100 data sources into geospatial analysis and market-intelligence tools for developers, lenders, investors, consultants, and funds. Its data spans five domains — Planning & Policy, Demographics, Market (rental and sales pricing, yields, days on market, comparables), Land & Ownership, and Amenities. REalyse offers a data API for institutions that require a constant feed of property data, alongside the REalyse Core geospatial platform, the REalyse Pulse consumer AI valuation product, and downloadable Market Intelligence reports. The company is based in London and is backed by Anthemis. API access is onboarded through the sales team rather than a self-service developer portal, so no public OpenAPI, base URL, or authentication reference is published.
image: https://www.realyse.com
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.realyse.com over HTTP.
  name: REalyse MCP Server
  slug: realyse
modified: '2026-07-20'
name: REalyse
nav: Providers
network: true
overview: 'REalyse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property, Real Estate, Data, and Analytics.


  REalyse''s developer surface includes documentation, API reference, signup flow, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 19.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 19.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/realyse/realyse-2026-09-02T153018.png
security:
- kind: domain-security
  name: REalyse Domain Security
  slug: realyse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: realyse
tags:
- Company
- Property
- Real Estate
- Data
- Analytics
- Geospatial
- Market Intelligence
- Residential
- United Kingdom
- PropTech
website: https://www.realyse.com
---
