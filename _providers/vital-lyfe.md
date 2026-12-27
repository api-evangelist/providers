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
- group: auth
  href: https://artifacts.apis.io/vital-lyfe/security/vital-lyfe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vital-lyfe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vital-lyfe.com
- group: start
  title: ''
  type: SignUp
  url: https://vital-lyfe.com/shop
- group: company
  title: ''
  type: Blog
  url: https://vital-lyfe.com/journal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vital-lyfe.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vital-lyfe.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/vital-lyfe/terms/vital-lyfe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vital-lyfe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vital-lyfe/privacy/vital-lyfe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vital-lyfe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vital-lyfe/eligibility/vital-lyfe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vital-lyfe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vital-lyfe/ai-preferences/vital-lyfe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vital-lyfe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vital-lyfe/data-license/vital-lyfe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vital-lyfe-data-license.yml
created: '2026-07-17'
description: Vital Lyfe is a Torrance, California hardware company building portable water purification technology designed to scale where infrastructure cannot reach. Its flagship product, Access, is a portable watermaker that converts naturally occurring water, including saltwater, into clean drinking water through a simple place-a-hose, press-start, hydrate workflow. The company sells the Access device and branded gear through a direct-to-consumer Shopify storefront and publishes a mission, team, careers, and journal. It was surfaced as a General Catalyst portfolio company and added to the API Evangelist network. As of this enrichment pass, Vital Lyfe is a consumer-hardware and e-commerce brand with no public API, SDK, or developer program surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vital-lyfe.png
layout: provider
modified: '2026-07-21'
name: Vital Lyfe
nav: Providers
network: true
overview: 'Vital Lyfe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Purification, Hardware, Consumer Products, and Clean Water.


  Vital Lyfe''s developer surface includes signup flow, engineering blog, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.1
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
screenshot: https://apis.io/screenshots/vital-lyfe/vital-lyfe-2026-09-02T170114.png
security:
- kind: domain-security
  name: Vital Lyfe Domain Security
  slug: vital-lyfe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vital-lyfe
tags:
- Company
- Water Purification
- Hardware
- Consumer Products
- Clean Water
- Sustainability
- E-Commerce
website: https://vital-lyfe.com
---
