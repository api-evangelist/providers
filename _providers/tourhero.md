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
  type: BlogRSS
  url: https://www.tourhero.com/en/magazine/feed/
- group: company
  title: ''
  type: Website
  url: https://www.tourhero.com
- group: company
  title: ''
  type: Blog
  url: https://www.tourhero.com/en/magazine/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tourhero.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tourhero.com/en/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.tourhero.com/users/sign_in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tourhero
- group: agent
  href: https://artifacts.apis.io/tourhero/llms/tourhero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tourhero-llms.txt
- group: agent
  href: https://artifacts.apis.io/tourhero/well-known/tourhero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tourhero-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tourhero/security/tourhero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tourhero-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tourhero/terms/tourhero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tourhero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tourhero/privacy/tourhero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tourhero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tourhero/eligibility/tourhero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tourhero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tourhero/ai-preferences/tourhero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tourhero-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tourhero/data-license/tourhero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tourhero-data-license.yml
created: '2026-07-17'
description: TourHero is a social travel platform and end-to-end group trip operations partner that lets creators, coaches, and community leaders host fully customized group trips in 50+ countries, with itinerary design, vetted local operators, payments, and on-the-ground logistics handled by TourHero. Travelers can browse and book public trips on its Explore page, and hosts plan for free while TourHero earns commission from local suppliers. Backed by 500 Global and Lightspeed Venture Partners, it is a consumer platform with no publicly documented developer API surface at this time, though it publishes an llms.txt profile for AI agents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tourhero.png
layout: provider
modified: '2026-10-06'
name: TourHero
nav: Providers
network: true
overview: 'TourHero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Group Travel, Retreats, and Booking.


  TourHero''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.66
  coverage:
    artifact_dirs: 13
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tourhero/tourhero-2026-09-02T163951.png
security:
- kind: domain-security
  name: TourHero Domain Security
  slug: tourhero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tourhero
tags:
- Company
- Travel
- Group Travel
- Retreats
- Booking
- Creator Economy
- Consumer
website: https://www.tourhero.com
---
