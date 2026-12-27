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
  href: https://artifacts.apis.io/baller-league/security/baller-league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baller-league-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ballerleague.de/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ballerleague.de/c/terms-of-participation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ballerleague.de/c/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://ballerleague.de/c/imprint
- group: commercial
  href: https://artifacts.apis.io/baller-league/terms/baller-league-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baller-league-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baller-league/privacy/baller-league-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baller-league-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baller-league/eligibility/baller-league-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baller-league-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/baller-league/data-license/baller-league-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baller-league-data-license.yml
created: '2026-07-17'
description: Baller League is a small-sided (six-a-side) football entertainment league and media format founded in Germany that bills itself as "a new era of football, created for the streets by the streets." Teams are captained by professional footballers, influencers, and streamers, with matches played under a fast-paced ruleset and distributed primarily through live streaming and social video (Twitch, YouTube, TikTok, Instagram) rather than traditional broadcast. The organization has expanded from Germany into the United Kingdom and United States and is running its fourth season. It is a consumer sports-media and entertainment brand; as of this profile it publishes no public developer API, documentation, or developer program. Backed by EQT Ventures and tracked in the API Evangelist network as a portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/baller-league.png
layout: provider
modified: '2026-07-18'
name: Baller League
nav: Providers
network: true
overview: Baller League is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sport, Football, Soccer, and Media.
random_paper: 18
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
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
screenshot: https://apis.io/screenshots/baller-league/baller-league-2026-07-25T202308.png
security:
- kind: domain-security
  name: Baller League Domain Security
  slug: baller-league-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baller-league
tags:
- Company
- Sport
- Football
- Soccer
- Media
- Entertainment
- Live Streaming
- League
website: https://ballerleague.de/
---
