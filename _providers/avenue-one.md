---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/avenue-one/security/avenue-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avenue-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avenueone.com/
- group: operate
  title: ''
  type: Support
  url: https://avenueone.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avenueone.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avenueone.com/terms
- group: start
  title: ''
  type: Login
  url: https://partners.avenueone.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avenue1/
- group: company
  title: ''
  type: Careers
  url: https://avenueone.com/careers
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/avenue-one_stock/
- group: agent
  href: https://artifacts.apis.io/avenue-one/llms/avenue-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avenue-one-llms.txt
- group: agent
  href: https://artifacts.apis.io/avenue-one/well-known/avenue-one-well-known.yml
  title: ''
  type: WellKnownIndex
  url: well-known/avenue-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/avenue-one/authentication/avenue-one-authentication.yml
  title: ''
  type: IdentityProvider
  url: authentication/avenue-one-authentication.yml
coverage:
  checked: '2026-08-06'
  detail: Avenue One ships AvenueOS only as a login-gated product to institutional clients and vetted partners — partners.avenueone.com 302s straight to an Auth0 universal login, and the AvenueOS backend at api.credit.avenueone.com answers every docs path (/docs, /redoc, /openapi.json, /api/openapi.json) identically to a control path, so no OpenAPI, SDK, webhook or developer portal exists to profile.
  evidence:
  - status: 404
    url: https://api.credit.avenueone.com/api/openapi.json
  - status: 404
    url: https://api.credit.avenueone.com/openapi.json
  - status: 302
    url: https://partners.avenueone.com/
  - status: 403
    url: https://avenueone.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Avenue One is a New York-based technology service platform and investment marketplace for institutional owners, buyers, sellers, lenders and borrowers of residential rental real estate. Founded in 2020, it connects institutional debt and equity capital to local operating partners and property owners across 21+ U.S. markets, combining proprietary property data, automated valuation, and a vetted partner network to find, finance, buy, renovate, lease, manage and sell single-family rental homes at scale. Its service lines span lending (bridge and SFR portfolio loans), strategy development, acquisitions, renovations, asset management, title and brokerage or dispositions. The company reports $2.2B+ of capital deployed. Its software runs as a private, login-gated product suite ("AvenueOS") for internal, builder, investor and partner users; no public developer program, API reference, or machine-readable contract is published.
image: https://avenueone.com/_assets/Avenue_One_Horizontal_Logo_Digital_FullColor_1-b0ddb1c50f.svg
layout: provider
modified: '2026-08-06'
name: Avenue One
nav: Providers
network: true
overview: 'Avenue One is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Single-Family Rental, PropTech, and Institutional Investing.


  Avenue One''s developer surface includes support and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avenue-one/avenue-one-2026-08-07T162022.png
security:
- kind: authentication
  name: Avenue One Authentication
  slug: avenue-one-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Avenue One Domain Security
  slug: avenue-one-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avenue-one
tags:
- Company
- Real Estate
- Single-Family Rental
- PropTech
- Institutional Investing
- Lending
- Asset Management
- Property Data
- Marketplace
website: https://avenueone.com/
---
