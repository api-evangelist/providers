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
  url: https://us.sulekha.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sulekha.com/collateral/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sulekha.com/collateral/terms
- group: operate
  title: ''
  type: Support
  url: https://www.sulekha.com/collateral/contactus
- group: auth
  href: https://artifacts.apis.io/sulekha/security/sulekha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sulekha-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sulekha/terms/sulekha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sulekha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sulekha/privacy/sulekha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sulekha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sulekha/eligibility/sulekha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sulekha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sulekha/ai-preferences/sulekha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sulekha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sulekha/data-license/sulekha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sulekha-data-license.yml
created: '2026-07-17'
description: Sulekha is an online local-services marketplace and classifieds platform serving Indian communities in the United States and Canada (us.sulekha.com) as well as its origin market in India (sulekha.com). It connects consumers with local service providers across housing and rentals, events and concert tickets, jobs, care services (nannies, eldercare, housekeeping), real estate, beauty, photography, immigration, astrology, travel and IT training. Sulekha operates as a consumer-facing web and mobile marketplace rather than an API producer; no public developer portal, API reference, or programmatic integration surface is published. It is tracked in the API Evangelist network as a portfolio company of Norwest Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sulekha.png
layout: provider
modified: '2026-07-21'
name: Sulekha
nav: Providers
network: true
overview: 'Sulekha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Classifieds, Local Services, and Consumer.


  Sulekha''s developer surface includes support and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/sulekha/sulekha-2026-09-02T161114.png
security:
- kind: domain-security
  name: Sulekha Domain Security
  slug: sulekha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sulekha
tags:
- Company
- Marketplace
- Classifieds
- Local Services
- Consumer
- India
- Directory
website: https://us.sulekha.com
---
