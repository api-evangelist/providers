---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Seated Artist API enables developers and artist teams to build custom integrations with the Seated platform. The API provides access to tour date listings and event data, supporting use cases such
  name: Seated Artist API
  slug: artist-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/seated/security/seated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seated-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seated.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.seated.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.seated.com/artists
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.seated.com/hc/en-us/articles/115006017267-Terms-Conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.seated.com/hc/en-us/articles/115006196728-Privacy-Policy
- group: company
  title: ''
  type: Blog
  url: https://blog.seated.com
- group: start
  title: ''
  type: FanPortal
  url: https://go.seated.com
- group: commercial
  href: https://artifacts.apis.io/seated/plans/seated-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seated-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seated/rate-limits/seated-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seated-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seated/finops/seated-finops.yml
  title: ''
  type: FinOps
  url: finops/seated-finops.yml
- group: commercial
  href: https://artifacts.apis.io/seated/terms/seated-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seated-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seated/privacy/seated-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seated-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seated/eligibility/seated-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seated-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/seated/ai-preferences/seated-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seated-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seated/data-license/seated-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seated-data-license.yml
created: '2026-06-13'
description: Seated is a live event discovery and direct ticketing platform that connects fans with artists through a frictionless ticketing experience. The platform enables artists to publish tour dates via a single embed line or a custom API integration, manage fan presales and waitlists, capture and sync fan data with marketing tools, and generate additional revenue through merchandise and digital content bundled into the ticket purchase flow. Fans can follow favorite artists to receive text or notification alerts for nearby shows, purchase tickets via mobile without downloading an app, and access live event information for music and entertainment. Seated serves independent artists and major touring acts including Noah Kahan, Shawn Mendes, Brandi Carlile, Post Malone, and Billie Eilish, operating as an independent founder-led company focused on direct artist-to-fan ticketing.
finops:
- has_sources: true
  method: generated
  name: Seated Finops
  primary_unit: ''
  service_category: ''
  slug: seated-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seated.png
layout: provider
modified: '2026-06-13'
name: Seated
nav: Providers
network: true
overview: 'Seated is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Live Events, Concerts, Ticketing, Artists, and Venues.


  Seated''s developer surface includes documentation, getting-started guide, engineering blog, and 13 more developer resources.'
plans:
- name: Seated Plans Pricing
  plan_count: 3
  slug: seated-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Seated Rate Limits
  slug: seated-rate-limits
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seated/seated-2026-06-20T193617.png
security:
- kind: domain-security
  name: Seated Domain Security
  slug: seated-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seated
tags:
- Live Events
- Concerts
- Ticketing
- Artists
- Venues
- tour dates
- fan notifications
- Presales
- Music
- Entertainment
website: https://www.seated.com/
---
