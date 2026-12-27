---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/booster-fuels/security/booster-fuels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booster-fuels-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boosterusa.com/
- group: start
  title: ''
  type: SignUp
  url: https://fleet.trybooster.com/login
- group: start
  title: ''
  type: Login
  url: https://fleet.trybooster.com/login
- group: company
  title: ''
  type: Blog
  url: https://boosterusa.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://boosterusa.com/about/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://boosterusa.com/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boosterusa.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boosterusa.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boosterfuels
- group: commercial
  href: https://artifacts.apis.io/booster-fuels/terms/booster-fuels-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/booster-fuels-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/booster-fuels/privacy/booster-fuels-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/booster-fuels-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/booster-fuels/eligibility/booster-fuels-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/booster-fuels-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/booster-fuels/ai-preferences/booster-fuels-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/booster-fuels-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/booster-fuels/data-license/booster-fuels-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/booster-fuels-data-license.yml
created: '2026-07-17'
description: Booster (Booster Fuels, Inc.) is a mobile energy delivery company that brings gasoline, diesel, diesel exhaust fluid (DEF), and renewable fuel alternatives directly to vehicles, fleets, and on-site fuel tanks using a fleet of Smart Tankers, removing the need for drivers to visit gas stations. The company serves enterprise fleets and local businesses across the United States, pairing on-demand fueling with a proprietary technology platform (BoosterOS / the Fleet dashboard at fleet.trybooster.com) for real-time fleet management, fuel-usage reporting, invoicing automation, fraud prevention, and emissions reduction. Booster offers custom enterprise integrations (ERP, CRM, and telematics such as Geotab and Samsara) but does not publish a public developer API portal, OpenAPI definition, or SDKs. This profile is a company/lead entry in the API Evangelist network; no public API surface was found during enrichment.
image: https://boosterusa.com/wp-content/uploads/2024/12/social_share_mobile_fueling.jpg
layout: provider
modified: '2026-07-18'
name: Booster Fuels
nav: Providers
network: true
overview: 'Booster Fuels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Fuel Delivery, Fleet Management, and Mobile Fueling.


  Booster Fuels'' developer surface includes signup flow, engineering blog, support, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/booster-fuels/booster-fuels-2026-07-25T203630.png
security:
- kind: domain-security
  name: Booster Fuels Domain Security
  slug: booster-fuels-domain-security
  summary_line: TLSv1.3 · HSTS
slug: booster-fuels
tags:
- Company
- Energy
- Fuel Delivery
- Fleet Management
- Mobile Fueling
- Logistics
- Transportation
- Sustainability
website: https://boosterusa.com/
---
