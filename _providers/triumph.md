---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
- group: company
  title: ''
  type: Website
  url: https://www.triumphlabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.triumpharcade.com/triumph-sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.triumpharcade.com/triumph-sdk/install-triumph
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.triumpharcade.com
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.triumpharcade.com/games/allGames/stats
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/triumpharcade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.triumpharcade.com/terms-of-use-triumph-play-for-cash
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.triumpharcade.com/privacy-policy-multi-product
- group: agent
  href: https://artifacts.apis.io/triumph/llms/triumph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triumph-llms.txt
- group: build
  href: https://artifacts.apis.io/triumph/packages/triumph-packages.yml
  title: ''
  type: Packages
  url: packages/triumph-packages.yml
- group: build
  href: https://artifacts.apis.io/triumph/packages/triumph-packages.yml
  title: ''
  type: SDKs
  url: packages/triumph-packages.yml
- group: auth
  href: https://artifacts.apis.io/triumph/authentication/triumph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triumph-authentication.yml
- group: start
  href: https://artifacts.apis.io/triumph/sandbox/triumph-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/triumph-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/triumph/security/triumph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triumph-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/triumph/terms/triumph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/triumph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/triumph/privacy/triumph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/triumph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/triumph/eligibility/triumph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/triumph-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/triumph/ai-preferences/triumph-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/triumph-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/triumph/data-license/triumph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/triumph-data-license.yml
created: '2026-07-17'
description: 'Triumph (Triumph Labs, formerly Triumph Arcade) is a consumer entertainment and commerce company backed by General Catalyst, which led its $10.2M Series A — part of the $14.1M the company launched with in May 2023. Triumph began as an iOS/Unity SDK that let game developers add real-money tournaments to their games, handling payments, state-by-state regulatory eligibility (37 US states plus DC at launch), matchmaking, and payouts, and today operates two consumer apps: Triumph: Play for Cash (competitive cash gaming arcade) and Rips by Triumph (trading-card collectibles). The Triumph SDK for Swift and Unity remains documented at docs.triumpharcade.com and is distributed via CocoaPods and GitHub, with a developer dashboard at dashboard.triumpharcade.com; the company publishes no public REST API.'
image: https://github.com/triumpharcade.png
layout: provider
modified: '2026-07-21'
name: Triumph
nav: Providers
network: true
overview: 'Triumph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Real Money Gaming, Tournaments, and Mobile Games.


  Triumph''s developer surface includes documentation, getting-started guide, signup flow, authentication, sandbox, and 14 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 17.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.82
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/triumph/triumph-2026-09-02T164308.png
security:
- kind: authentication
  name: Triumph Authentication
  slug: triumph-authentication
  summary_line: sdk-credentials · 5 schemes
- kind: domain-security
  name: Triumph Domain Security
  slug: triumph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triumph
tags:
- Company
- Gaming
- Real Money Gaming
- Tournaments
- Mobile Games
- SDK
- Payments
- Collectibles
website: https://www.triumphlabs.com
---
