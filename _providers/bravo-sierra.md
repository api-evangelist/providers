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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.bravosierra.com/
- group: company
  title: ''
  type: About
  url: https://www.bravosierra.com/pages/who-we-are
- group: operate
  title: ''
  type: Support
  url: https://www.bravosierra.com/pages/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.bravosierra.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.bravosierra.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bravosierra.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bravosierra.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/bravo-sierra/well-known/bravo-sierra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bravo-sierra-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bravo-sierra/security/bravo-sierra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bravo-sierra-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bravo-sierra/terms/bravo-sierra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bravo-sierra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bravo-sierra/privacy/bravo-sierra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bravo-sierra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bravo-sierra/eligibility/bravo-sierra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bravo-sierra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bravo-sierra/ai-preferences/bravo-sierra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bravo-sierra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bravo-sierra/data-license/bravo-sierra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bravo-sierra-data-license.yml
created: '2026-07-17'
description: Bravo Sierra is an American personal care company founded in New York City in 2018, building high-performance, clean body care for the most active people. Its "military-native" line — deodorant, body wash, cleansing bars, body fragrance, hair styling paste, and antibacterial body wipes — is designed and field-tested with U.S. Special Operations Forces (starting with the 75th Ranger Regiment's 2nd Battalion) and manufactured in the USA. The direct-to-consumer brand runs on Shopify, offers subscriptions, and gives back a portion of every sale to programs supporting active service members, veterans, and their families. It was added to the API Evangelist network as a portfolio company of Canaan Partners; it publishes a consumer e-commerce storefront rather than a public developer API, so this profile captures identity and the store's first-party well-known discovery and domain-security surface.
image: https://www.bravosierra.com/cdn/shop/files/Logo.svg?v=1771928335
layout: provider
modified: '2026-07-18'
name: Bravo Sierra
nav: Providers
network: true
overview: 'Bravo Sierra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Care, Consumer Packaged Goods, E-Commerce, and Direct to Consumer.


  Bravo Sierra''s developer surface includes support, signup flow, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.0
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
screenshot: https://apis.io/screenshots/bravo-sierra/bravo-sierra-2026-08-07T162755.png
security:
- kind: domain-security
  name: Bravo Sierra Domain Security
  slug: bravo-sierra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bravo-sierra
tags:
- Company
- Personal Care
- Consumer Packaged Goods
- E-Commerce
- Direct to Consumer
- Beauty and Grooming
- Military and Veterans
- Made in USA
- Shopify
website: https://www.bravosierra.com/
---
