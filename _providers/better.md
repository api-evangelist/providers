---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://better.com
- group: company
  title: ''
  type: AboutUs
  url: https://better.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://better.com/content
- group: operate
  title: ''
  type: Support
  url: https://better.com/about-us/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://better.com/mortgage-rates
- group: commercial
  title: ''
  type: TermsOfService
  url: https://better.com/about-us/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://better.com/about-us/privacy-policy
- group: agent
  href: https://artifacts.apis.io/better/well-known/better-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/better-well-known.yml
- group: auth
  href: https://artifacts.apis.io/better/authentication/better-authentication.yml
  title: ''
  type: Authentication
  url: authentication/better-authentication.yml
- group: auth
  href: https://artifacts.apis.io/better/scopes/better-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/better-scopes.yml
- group: design
  href: https://artifacts.apis.io/better/conformance/better-conformance.yml
  title: ''
  type: Conformance
  url: conformance/better-conformance.yml
- group: auth
  href: https://artifacts.apis.io/better/security/better-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/better-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/better/terms/better-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/better-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/better/privacy/better-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/better-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/better/eligibility/better-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/better-eligibility.yml
created: '2026-07-17'
description: 'Better (Better Home & Finance Company, NASDAQ: BETR) is a New York-based digital homeownership company founded in 2014 by Vishal Garg. Its Tinman-powered platform delivers an end-to-end online mortgage experience - purchase loans, refinancing, cash-out refinancing, HELOCs, VA loans, and crypto-backed mortgages - alongside real estate agent matching, title and closing services, and homeowners insurance through Better+. Better became a Fannie Mae-approved seller/servicer in 2016, has funded over $100B in mortgages, and launched One Day Mortgage in 2023. It is backed by SoftBank Vision Fund, Bond Capital, Ally, Citi, Ping An, Goldman Sachs, KPCB, and American Express. Better publishes no public developer API; this profile captures its public web, consumer identity (AWS Cognito OIDC), and domain-security surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/better.png
layout: provider
modified: '2026-07-18'
name: Better
nav: Providers
network: true
overview: 'Better is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, Fintech, and Real Estate.


  Better''s developer surface includes engineering blog, support, pricing, authentication, and 11 more developer resources.'
random_paper: 6
scopes:
- name: Better Scopes
  scope_count: 4
  slug: better-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 16.6
      score: 27.9
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/better/better-2026-07-25T202802.png
security:
- kind: authentication
  name: Better Authentication
  slug: better-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Better Domain Security
  slug: better-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: better
tags:
- Company
- Mortgage
- Lending
- Fintech
- Real Estate
- Home Equity
- Insurance
- Financial Services
- HELOC
- Home Finance
website: https://better.com
---
