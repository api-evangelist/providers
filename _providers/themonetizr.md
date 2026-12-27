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
api_count: 1
apis:
- description: Serves active branded campaigns/missions to games and lets a game reset campaign progress and claim rewards. Consumed by the official Monetizr Unity SDK with a per-game HTTP Bearer API key.
  name: Monetizr Campaigns API
  slug: monetizr-campaigns-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://monetizr.com/press
- group: auth
  href: https://artifacts.apis.io/themonetizr/security/themonetizr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/themonetizr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monetizr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/themonetizr/The-Monetizr-Campaigns-Unity-SDK/wiki/Unity-Campaigns-SDK
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/themonetizr/The-Monetizr-Campaigns-Unity-SDK/wiki/Unity-Campaigns-SDK
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/themonetizr
- group: build
  href: https://artifacts.apis.io/themonetizr/packages/themonetizr-packages.yml
  title: ''
  type: Packages
  url: packages/themonetizr-packages.yml
- group: build
  href: https://artifacts.apis.io/themonetizr/packages/themonetizr-packages.yml
  title: ''
  type: SDKs
  url: packages/themonetizr-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.themonetizr.com
- group: design
  href: https://artifacts.apis.io/themonetizr/lifecycle/themonetizr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/themonetizr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/themonetizr/changelog/themonetizr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/themonetizr-changelog.yml
- group: agent
  href: https://artifacts.apis.io/themonetizr/llms/themonetizr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/themonetizr-llms.txt
- group: agent
  href: https://artifacts.apis.io/themonetizr/well-known/themonetizr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/themonetizr-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://monetizr.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monetizr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monetizr.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/themonetizr/terms/themonetizr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/themonetizr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/themonetizr/privacy/themonetizr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/themonetizr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/themonetizr/eligibility/themonetizr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/themonetizr-eligibility.yml
created: '2026-07-17'
description: Monetizr (TheMonetizr) is a gaming media platform for in-game brand advertising that turns gameplay into measurable, voluntary, and non-skippable brand engagement. Brands run branded campaigns and missions inside mobile games; players complete them for in-game or brand-sponsored rewards, reporting >30% average engagement, >90% viewability, and >85% video completion across a 340M mobile-gamer reach. The Monetizr Campaigns API (base https://api.themonetizr.com) serves active campaigns to games — listing campaigns/missions, resetting progress, and claiming rewards — and is consumed by the official open-source Unity SDK using a per-game HTTP Bearer API key. The company is a Techstars-backed portfolio company.
image: https://avatars.githubusercontent.com/u/19929995?s=400
layout: provider
modified: '2026-10-06'
name: TheMonetizr
nav: Providers
network: true
overview: 'TheMonetizr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Gaming, In-Game Advertising, and Monetization.


  TheMonetizr''s developer surface includes engineering blog, documentation, getting-started guide, changelog, support, and 14 more developer resources.'
random_paper: 9
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.76
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 29.8
  provenance:
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/themonetizr/themonetizr-2026-09-02T163445.png
security:
- kind: authentication
  name: TheMonetizr Authentication
  slug: themonetizr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TheMonetizr Domain Security
  slug: themonetizr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: themonetizr
tags:
- Company
- Advertising
- Gaming
- In-Game Advertising
- Monetization
- Mobile
- Rewards
- AdTech
- Programmatic
- Unity
website: https://monetizr.com/
---
