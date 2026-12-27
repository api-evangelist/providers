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
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/memorick/security/memorick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memorick-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/memorick/authentication/memorick-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memorick-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://memorick.com/register
- group: start
  title: ''
  type: Login
  url: https://memorick.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memorick.com/terms
- group: company
  title: ''
  type: Website
  url: https://memorick.com
- group: commercial
  href: https://artifacts.apis.io/memorick/terms/memorick-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/memorick-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/memorick/eligibility/memorick-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/memorick-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/memorick/ai-preferences/memorick-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/memorick-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/memorick/data-license/memorick-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/memorick-data-license.yml
created: '2026-07-17'
description: Memorick is a 500 Global-backed company operating a live web application at memorick.com. Based on its observable application surface, it is a destination photography booking platform connecting customers with photographers across destinations, handling packages, orders, reviews, coupons, and messaging. The product is built on Laravel (Inertia.js single-page front end) and exposes an OAuth2 authorization server via Laravel Passport (authorize/token/clients/scopes plus personal access tokens), Sanctum first-party session auth, and optional two-factor authentication. It publishes no public API documentation, OpenAPI definition, SDKs, or developer portal at this time; the /api/* routes back the first-party application and are authentication-gated. This profile was enriched from live probing of the public surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/memorick.png
layout: provider
modified: '2026-07-20'
name: Memorick
nav: Providers
network: true
overview: 'Memorick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photography, Booking, Marketplace, and Travel.


  Memorick''s developer surface includes authentication, signup flow, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memorick/memorick-2026-08-07T172501.png
security:
- kind: authentication
  name: Memorick Authentication
  slug: memorick-authentication
  summary_line: oauth2/http · 4 schemes
- kind: domain-security
  name: Memorick Domain Security
  slug: memorick-domain-security
  summary_line: TLSv1.3
slug: memorick
tags:
- Company
- Photography
- Booking
- Marketplace
- Travel
- Photographers
- OAuth
- Laravel
- Authentication
website: https://memorick.com
---
