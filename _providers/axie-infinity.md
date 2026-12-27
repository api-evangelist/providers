---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only REST API for Axie Infinity: Origins community game data — list and fetch cards, runes, charms and items; list a user''s fighters and fighter configurations; read burned items; list seasons an'
  name: Axie Infinity Origins API
  slug: axie-infinity-origins-api
- description: REST API for Axie Experience Points, the ecosystem-wide off-chain progression system for Axies. Partner games and dApps read AXP balances for up to 24 Axies at a time, read AXP by game, check AXP gain
  name: Axie Experience Points (AXP) API
  slug: axie-experience-points-axp-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/axie-infinity/security/axie-infinity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axie-infinity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axieinfinity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.roninchain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skymavis.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skymavis.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skymavis.com/get-started
- group: start
  title: ''
  type: SignUp
  url: https://developers.roninchain.com/console/applications/
- group: operate
  title: ''
  type: Support
  url: https://support.axieinfinity.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.axieinfinity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axieinfinity
- group: other
  title: ''
  type: Whitepaper
  url: https://whitepaper.axieinfinity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.skymavis.com/files/skymavis-terms-of-use-09012025.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.skymavis.com/files/skymavis-privacypolicy-10122024.pdf
- group: auth
  href: https://artifacts.apis.io/axie-infinity/authentication/axie-infinity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axie-infinity-authentication.yml
- group: design
  href: https://artifacts.apis.io/axie-infinity/conventions/axie-infinity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/axie-infinity-conventions.yml
- group: design
  href: https://artifacts.apis.io/axie-infinity/errors/axie-infinity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axie-infinity-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/axie-infinity/rate-limits/axie-infinity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axie-infinity-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/axie-infinity/lifecycle/axie-infinity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/axie-infinity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/axie-infinity/conformance/axie-infinity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axie-infinity-conformance.yml
- group: build
  href: https://artifacts.apis.io/axie-infinity/packages/axie-infinity-packages.yml
  title: ''
  type: Packages
  url: packages/axie-infinity-packages.yml
- group: agent
  href: https://artifacts.apis.io/axie-infinity/llms/axie-infinity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axie-infinity-llms.txt
- group: commercial
  href: https://artifacts.apis.io/axie-infinity/terms/axie-infinity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axie-infinity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axie-infinity/privacy/axie-infinity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axie-infinity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axie-infinity/eligibility/axie-infinity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axie-infinity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/axie-infinity/ai-preferences/axie-infinity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/axie-infinity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/axie-infinity/data-license/axie-infinity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/axie-infinity-data-license.yml
created: '2026-08-06'
description: 'Axie Infinity is a blockchain game franchise built by Sky Mavis on the Ronin network, where players collect, breed and battle creatures called Axies across titles including Axie Infinity: Origins, Homeland and Classic. Its developer-facing surface is published through the Sky Mavis developer platform: the Axie Infinity Origins API exposes read-only community game data — cards, runes, charms, items, user fighter configurations, burned items, seasons, season leaderboards and paginated battle logs — while the Axie Experience Points (AXP) API lets partner games and dApps read and issue AXP, the off-chain progression token that maps to on-chain Axie levels. Both are REST products behind the api-gateway.skymavis.com gateway, authenticated with an X-API-Key issued per application from the Ronin Developer Console, and both require a per-service access grant requested in the console. Sky Mavis publishes a rendered API reference for these products but no downloadable OpenAPI description.'
layout: provider
modified: '2026-08-06'
name: Axie Infinity
nav: Providers
network: true
overview: 'Axie Infinity is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Blockchain, Web3, and NFT.


  Axie Infinity''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 19 more developer resources.'
random_paper: 22
rate_limits:
- limit_count: 0
  name: Axie Infinity Rate Limits
  slug: axie-infinity-rate-limits
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.51
  coverage:
    artifact_dirs: 20
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 28.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axie-infinity/axie-infinity-2026-08-07T162037.png
security:
- kind: authentication
  name: Axie Infinity Authentication
  slug: axie-infinity-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Axie Infinity Domain Security
  slug: axie-infinity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axie-infinity
tags:
- Company
- Gaming
- Blockchain
- Web3
- NFT
- Game Data
- Leaderboards
- Ronin
- Play-to-Earn
website: https://axieinfinity.com/
---
