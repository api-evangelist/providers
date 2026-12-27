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
  href: https://artifacts.apis.io/watch-club/security/watch-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/watch-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://watchclubtv.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://watchclubtv.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://watchclubtv.com/terms
- group: start
  title: Download on the App Store
  type: SignUp
  url: https://apps.apple.com/us/app/watch-club-short-shows/id6502298875
- group: commercial
  href: https://artifacts.apis.io/watch-club/terms/watch-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/watch-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/watch-club/privacy/watch-club-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/watch-club-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/watch-club/eligibility/watch-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/watch-club-eligibility.yml
created: '2026-07-17'
description: Watch Club is a mobile streaming and social platform for young adults, built around original coming-of-age teen drama series that viewers watch and then discuss with other fans through polls, episode reactions, and community threads. Its first original series, RETURN OFFER, launches February 2026, with a slate of additional YA series in development. The app is available on iOS and is operated by Kino Technologies Inc. Watch Club is a GV (Google Ventures) portfolio company in the consumer sector; it publishes no public developer API surface as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/watch-club.png
layout: provider
modified: '2026-07-21'
name: Watch Club
nav: Providers
network: true
overview: 'Watch Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Streaming, Video, and Entertainment.


  Watch Club''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/watch-club/watch-club-2026-09-02T170448.png
security:
- kind: domain-security
  name: Watch Club Domain Security
  slug: watch-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: watch-club
tags:
- Company
- Consumer
- Streaming
- Video
- Entertainment
- Social
- Mobile
- Media
website: https://watchclubtv.com
---
