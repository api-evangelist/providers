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
  href: https://artifacts.apis.io/freshplanet/security/freshplanet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshplanet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freshplanet.com
- group: operate
  title: ''
  type: Support
  url: https://songpop2.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freshplanet.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freshplanet.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/freshplanet/terms/freshplanet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freshplanet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freshplanet/privacy/freshplanet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freshplanet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freshplanet/eligibility/freshplanet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freshplanet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freshplanet/ai-preferences/freshplanet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freshplanet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/freshplanet/data-license/freshplanet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freshplanet-data-license.yml
created: '2026-07-17'
description: 'FreshPlanet Inc. is a New York City based mobile game developer, headquartered at 200 Hudson St, New York, NY 10013, best known for the music trivia franchise SongPop. The studio builds free-to-play mobile entertainment titles for iOS and Android, combining licensed music catalogs, social multiplayer play, and live events. FreshPlanet is a portfolio company of Uncork Capital. As a consumer game studio it does not operate a public developer program or API: it exposes only a marketing site, player support via a Zendesk help center, and standard legal surfaces (Terms of Use and Privacy Policy). This profile captures the studio''s real public web and legal footprint for the API Evangelist network; there is no OpenAPI, SDK, or agent surface to enrich because the company publishes none.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshplanet.png
layout: provider
modified: '2026-07-19'
name: FreshPlanet
nav: Providers
network: true
overview: 'FreshPlanet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile Games, Gaming, Entertainment, and Music.


  FreshPlanet''s developer surface includes support and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/freshplanet/freshplanet-2026-07-25T215209.png
security:
- kind: domain-security
  name: FreshPlanet Domain Security
  slug: freshplanet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: freshplanet
tags:
- Company
- Mobile Games
- Gaming
- Entertainment
- Music
- Consumer App
- New York
website: https://freshplanet.com
---
