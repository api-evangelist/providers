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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://graniteshares.com/institutional/us/en-us/
- group: company
  title: ''
  type: About
  url: https://graniteshares.com/about/
- group: operate
  title: ''
  type: Support
  url: https://graniteshares.com/about/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://graniteshares.com/faqs/
- group: other
  title: ''
  type: Research
  url: https://graniteshares.com/research/
- group: company
  title: ''
  type: Press
  url: https://graniteshares.com/press/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graniteshares.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graniteshares.com/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/graniteshares/well-known/graniteshares-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graniteshares-well-known.yml
- group: auth
  href: https://artifacts.apis.io/graniteshares/authentication/graniteshares-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graniteshares-authentication.yml
- group: auth
  href: https://artifacts.apis.io/graniteshares/security/graniteshares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graniteshares-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/graniteshares/terms/graniteshares-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/graniteshares-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/graniteshares/privacy/graniteshares-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graniteshares-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graniteshares/eligibility/graniteshares-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/graniteshares-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/graniteshares/ai-preferences/graniteshares-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/graniteshares-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/graniteshares/data-license/graniteshares-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/graniteshares-data-license.yml
created: '2026-07-17'
description: GraniteShares is an independent exchange-traded fund (ETF) issuer that builds alternative, single-stock and thematic investment products for investors who want differentiated exposure. Its lineup spans 2x leveraged and inverse single-stock ETFs (such as NVDL for NVIDIA and TSLR for Tesla), YieldBOOST options-income ETFs, autocallable ETFs, physically-backed gold and broad commodity ETFs, and diversified income and equity strategies across U.S. and European markets. GraniteShares publishes no public developer or data API program; this API Evangelist profile catalogs the company's public web surface and the machine-readable discovery documents (OpenID Connect / OAuth 2.0 member authentication for its Umbraco-powered site) that were probed from its domain. It was surfaced as a portfolio company of Bain Capital Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graniteshares.png
layout: provider
modified: '2026-07-19'
name: GraniteShares
nav: Providers
network: true
overview: 'GraniteShares is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, ETFs, Asset Management, and Investment.


  GraniteShares'' developer surface includes support, FAQ, authentication, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.6
      score: 19.6
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graniteshares/graniteshares-2026-07-25T220226.png
security:
- kind: authentication
  name: GraniteShares Authentication
  slug: graniteshares-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: GraniteShares Domain Security
  slug: graniteshares-domain-security
  summary_line: TLSv1.3 · DMARC
slug: graniteshares
tags:
- Company
- Fintech
- ETFs
- Asset Management
- Investment
- Leveraged ETFs
- Financial Services
website: https://graniteshares.com/institutional/us/en-us/
---
