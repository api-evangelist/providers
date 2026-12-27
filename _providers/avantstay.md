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
  url: https://avantstay.com
- group: company
  title: ''
  type: Blog
  url: https://avantstay.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.avantstay.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://avantstay.com/membership
- group: start
  title: ''
  type: Login
  url: https://lighthouse.avantstay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avantstay.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.avantstay.com/
- group: auth
  href: https://artifacts.apis.io/avantstay/security/avantstay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avantstay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/avantstay/well-known/avantstay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avantstay-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/avantstay/terms/avantstay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avantstay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avantstay/privacy/avantstay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avantstay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avantstay/eligibility/avantstay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avantstay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avantstay/ai-preferences/avantstay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avantstay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avantstay/data-license/avantstay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avantstay-data-license.yml
created: '2026-07-17'
description: AvantStay is a technology-enabled luxury vacation rental management and hospitality company operating professionally designed short-term rental homes built for group travel across premium destinations throughout the United States. Beyond curated beachfront villas, desert estates, and mountain cabins, AvantStay runs a full-service homeowner property-management program through its Lighthouse owner portal, a 24-hour guest concierge, and a real-estate brokerage for buyers acquiring investment vacation homes. It is a portfolio company of Bullpen Capital tracked in the API Evangelist network. As of this enrichment pass AvantStay publishes a consumer booking website and homeowner portal but no public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avantstay.png
layout: provider
modified: '2026-07-18'
name: AvantStay
nav: Providers
network: true
overview: 'AvantStay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vacation Rentals, Short-Term Rental, Hospitality, and Property Management.


  AvantStay''s developer surface includes engineering blog, support, pricing, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avantstay/avantstay-2026-07-25T201909.png
security:
- kind: domain-security
  name: AvantStay Domain Security
  slug: avantstay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avantstay
tags:
- Company
- Vacation Rentals
- Short-Term Rental
- Hospitality
- Property Management
- Travel
- Real Estate
website: https://avantstay.com
---
