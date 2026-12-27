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
- group: company
  title: ''
  type: BlogRSS
  url: https://carma.com.au/rss.xml
- group: auth
  href: https://artifacts.apis.io/carma/security/carma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/carma-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://carma.com.au/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/carma/security/carma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carma.com.au/
- group: operate
  title: ''
  type: Support
  url: https://carma.com.au/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.carma.com.au
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carma.com.au/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carma.com.au/privacy-policy
- group: company
  title: ''
  type: About
  url: https://carma.com.au/our-story
- group: auth
  href: https://artifacts.apis.io/carma/well-known/carma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carma-security.txt
- group: agent
  href: https://artifacts.apis.io/carma/well-known/carma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carma-well-known.yml
- group: agent
  href: https://artifacts.apis.io/carma/llms/carma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carma-llms.txt
- group: commercial
  href: https://artifacts.apis.io/carma/terms/carma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carma/privacy/carma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carma/eligibility/carma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carma/ai-preferences/carma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carma/data-license/carma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carma-data-license.yml
created: '2026-07-17'
description: Carma is an Australian online used-car retailer that lets consumers buy, sell, and trade in pre-owned vehicles entirely online. Every car is inspected and reconditioned, and the platform bundles financing through partner lenders, home delivery, trade-in valuations, a 7-day money-back guarantee, a 3-month warranty, and NRMA roadside assistance as an alternative to the traditional dealership experience. Backed by General Catalyst since 2022, Carma is headquartered in Sydney, Australia. This API Evangelist profile was surfaced as a General Catalyst portfolio company and enriched from Carma's public web surface; Carma publishes no public developer API at this time.
image: https://carma.com.au/icon.png
layout: provider
modified: '2026-10-06'
name: Carma
nav: Providers
network: true
overview: 'Carma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Automotive, Used Cars, and Marketplace.


  Carma''s developer surface includes support and 17 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carma/carma-2026-07-25T204623.png
security:
- kind: domain-security
  name: Carma Domain Security
  slug: carma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Carma Vulnerability Disclosure
  slug: carma-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: carma
tags:
- Company
- Consumer
- Automotive
- Used Cars
- Marketplace
- E-Commerce
- Car Finance
- Australia
website: https://carma.com.au/
---
