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
  href: https://artifacts.apis.io/good-job-games/security/good-job-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-job-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodjobgames.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodjobgames.com/terms/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodjobgames.com/privacy/en
- group: commercial
  href: https://artifacts.apis.io/good-job-games/terms/good-job-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/good-job-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/good-job-games/privacy/good-job-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/good-job-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/good-job-games/eligibility/good-job-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/good-job-games-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/good-job-games/data-license/good-job-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/good-job-games-data-license.yml
created: '2026-07-17'
description: Good Job Games is a global mobile gaming company founded in 2017 that designs, develops, and operates puzzle and match-3 titles for iOS and Android, including Wonder Blast and Match Villains. The studio publishes its games through the Apple App Store and Google Play rather than a developer API program, and its public web surface is limited to its marketing site, games catalog, careers ("Life at Good Job Games") pages, and legal policies. It was surfaced as a portfolio company of Menlo Ventures and profiled in the API Evangelist network. No public developer API, SDK, documentation, or API reference was found during enrichment; the artifacts captured here reflect its domain security posture and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/good-job-games.png
layout: provider
modified: '2026-07-19'
name: Good Job Games
nav: Providers
network: true
overview: Good Job Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile Games, Gaming, Mobile, and Puzzle Games.
random_paper: 35
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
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
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/good-job-games/good-job-games-2026-07-25T220038.png
security:
- kind: domain-security
  name: Good Job Games Domain Security
  slug: good-job-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: good-job-games
tags:
- Company
- Mobile Games
- Gaming
- Mobile
- Puzzle Games
- Entertainment
- Consumer
website: https://goodjobgames.com
---
