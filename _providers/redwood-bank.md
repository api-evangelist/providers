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
api_count: 1
apis:
- description: 'The OpenID Connect member-authentication surface (OpenIddict) behind the Umbraco headless-CMS "Content Delivery API" that powers redwoodbank.co.uk. This is the only live, machine-readable API surface '
  name: Redwood Bank Website Member Authentication (Umbraco Delivery API)
  slug: redwood-bank-website-member-authentication-umbraco-delivery-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/redwood-bank/security/redwood-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redwood-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/redwood-bank/well-known/redwood-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redwood-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/redwood-bank/authentication/redwood-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redwood-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/redwood-bank/conformance/redwood-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redwood-bank-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.redwoodbank.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://redwoodbank.co.uk/news
- group: operate
  title: ''
  type: Support
  url: https://redwoodbank.co.uk/contact-us/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redwoodbank.co.uk/legal/website-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redwoodbank.co.uk/legal/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://redwoodbank.co.uk/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redwoodbank/
- group: commercial
  href: https://artifacts.apis.io/redwood-bank/terms/redwood-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/redwood-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/redwood-bank/privacy/redwood-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redwood-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/redwood-bank/eligibility/redwood-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/redwood-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/redwood-bank/data-license/redwood-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/redwood-bank-data-license.yml
created: '2026-07-23'
description: Redwood Bank is a specialist UK challenger bank for small and medium-sized businesses, headquartered in Letchworth Garden City, Hertfordshire. Launched in 2017 after receiving its banking licence from the Prudential Regulation Authority and Financial Conduct Authority (Financial Services Register firm reference 755924, company number 09872265), it is wholly owned by Redwood Financial Partners Ltd — a vehicle controlled by Jonathan and David Rowland, with Warrington Borough Council holding a roughly one-third stake. Redwood focuses narrowly on business and charity savings accounts and individually underwritten commercial and buy-to-let mortgages, and is not one of the CMA9 mandated banks. Because its product range is deposit- and lending-only (it does not offer a payment / business current account), it falls outside the PSD2 scope that compels UK Open Banking, and as of this review it publishes no public developer portal, no OBIE Read/Write (AIS/PIS/CBPII) APIs, and no confirmed
  Open Banking Open Data endpoint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Redwood Bank
nav: Providers
network: true
overview: 'Redwood Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Business Banking, Small Business, and Savings.


  Redwood Bank''s developer surface includes authentication, engineering blog, support, legal docs, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 20.4
      score: 21.5
      weight: 0.15
    base: 16.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redwood-bank/redwood-bank-2026-09-02T153204.png
security:
- kind: authentication
  name: Redwood Bank Authentication
  slug: redwood-bank-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Redwood Bank Domain Security
  slug: redwood-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: redwood-bank
tags:
- Financial Services
- Banking
- Business Banking
- Small Business
- Savings
- Commercial Mortgages
- Open Banking
- PSD2
- OBIE
- United Kingdom
website: https://www.redwoodbank.co.uk/
---
