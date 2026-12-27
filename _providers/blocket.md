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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://vend.com/responsible-disclosure-policy.txt
- group: auth
  href: https://artifacts.apis.io/blocket/well-known/blocket-vend-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blocket-vend-security.txt
- group: auth
  href: https://artifacts.apis.io/blocket/well-known/blocket-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blocket-security.txt
- group: auth
  href: https://artifacts.apis.io/blocket/well-known/blocket-blocket-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blocket-blocket-security.txt
- group: agent
  href: https://artifacts.apis.io/blocket/well-known/blocket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blocket-well-known.yml
- group: other
  href: https://artifacts.apis.io/blocket/hosts/blocket-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blocket-hosts.yml
- group: build
  href: https://artifacts.apis.io/blocket/packages/blocket-packages.yml
  title: ''
  type: SDKs
  url: packages/blocket-packages.yml
- group: build
  href: https://artifacts.apis.io/blocket/packages/blocket-packages.yml
  title: ''
  type: Packages
  url: packages/blocket-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.blocket.se/auth/login
- group: auth
  href: https://artifacts.apis.io/blocket/security/blocket-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blocket-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blocket/security/blocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocket-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blocket.se/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blocket.se/villkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vend.com/privacy/se-policy
- group: operate
  title: ''
  type: Support
  url: https://blocket.zendesk.com/hc/sv
- group: commercial
  href: https://artifacts.apis.io/blocket/terms/blocket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blocket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blocket/privacy/blocket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blocket-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/blocket/ai-preferences/blocket-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blocket-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blocket/data-license/blocket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blocket-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://blocket.zendesk.com/mcp
  - status: 200
    url: https://blocket.se/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Blocket is Sweden’s largest online marketplace for buying and selling new and used items, ranging from cars, furniture, electronics, to real estate and services. It connects millions of users across the country, offering a platform for classifieds, auctions, and business listings. The site provides search, messaging, and secure transaction features, serving both private individuals and companies.
layout: provider
modified: '2026-10-15'
name: Blocket
nav: Providers
network: true
overview: 'Blocket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Classifieds, E-Commerce, Sweden, and Online Ads.


  Blocket''s developer surface includes support and 18 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 17.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blocket/blocket-2026-11-03T121959.png
security:
- kind: domain-security
  name: Blocket Domain Security
  slug: blocket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blocket Vulnerability Disclosure
  slug: blocket-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blocket
tags:
- Marketplace
- Classifieds
- E-Commerce
- Sweden
- Online Ads
website: https://blocket.se/
---
