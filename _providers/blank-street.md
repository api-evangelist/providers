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
- group: company
  title: ''
  type: Website
  url: https://www.blankstreet.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blankstreet.com/en-US/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blankstreet.com/en-US/tos
- group: operate
  title: ''
  type: Support
  url: https://help.blankstreet.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/blank-street/security/blank-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blank-street-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/blank-street/terms/blank-street-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blank-street-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blank-street/privacy/blank-street-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blank-street-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blank-street/eligibility/blank-street-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blank-street-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blank-street/ai-preferences/blank-street-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blank-street-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blank-street/data-license/blank-street-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blank-street-data-license.yml
created: '2026-07-17'
description: Blank Street is a consumer coffee and beverage retailer that began in 2020 as a single 5x10 coffee cart in Brooklyn and has grown into a global brand operating roughly 90+ locations across the United States and the United Kingdom, serving seasonal specialty drinks such as matcha and espresso beverages. The company emphasizes convenience through mobile ordering and a loyalty rewards program via its consumer app, alongside merchandise and gifting. It is backed by General Catalyst and Tiger Global and was added to the API Evangelist network as a portfolio company. Blank Street publishes a consumer web and mobile experience (rewards, ordering, shop, locations, help center) but exposes no public developer API, SDK, or specification surface at this time; this profile captures its public web properties and domain-security posture.
image: https://res.cloudinary.com/blank-street/image/upload/v1687957456/web/BlankStreet_Favicon_ihzdxu.png
layout: provider
modified: '2026-07-18'
name: Blank Street
nav: Providers
network: true
overview: 'Blank Street is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Coffee, Retail, and Food and Beverage.


  Blank Street''s developer surface includes support and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blank-street/blank-street-2026-07-25T203256.png
security:
- kind: domain-security
  name: Blank Street Domain Security
  slug: blank-street-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blank-street
tags:
- Company
- Consumer
- Coffee
- Retail
- Food and Beverage
- Loyalty
- Mobile Ordering
website: https://www.blankstreet.com
---
