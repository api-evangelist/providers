---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FusionFeed is Infinite Athlete''s sports and performance data API, built on the Tempus Ex platform. It provides schedules, team rosters on a game-by-game basis, official stats delivered the moment the '
  name: FusionFeed
  slug: fusionfeed
artifact_total: 4
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://infiniteathlete.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tempus-ex.com/fusionfeed
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tempus-ex.com/fusionfeed/rest/explorer-and-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tempus-ex.com/fusionfeed
- group: auth
  href: https://artifacts.apis.io/infinite-athlete/authentication/infinite-athlete-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinite-athlete-authentication.yml
- group: auth
  href: https://artifacts.apis.io/infinite-athlete/scopes/infinite-athlete-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/infinite-athlete-scopes.yml
- group: design
  href: https://artifacts.apis.io/infinite-athlete/conventions/infinite-athlete-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infinite-athlete-conventions.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.tempus-ex.com/fusionfeed/limits
- group: design
  href: https://artifacts.apis.io/infinite-athlete/lifecycle/infinite-athlete-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infinite-athlete-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infinite-athlete/conformance/infinite-athlete-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinite-athlete-conformance.yml
- group: auth
  href: https://artifacts.apis.io/infinite-athlete/security/infinite-athlete-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinite-athlete-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/infinite-athlete/well-known/infinite-athlete-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinite-athlete-well-known.yml
- group: agent
  href: https://artifacts.apis.io/infinite-athlete/llms/infinite-athlete-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinite-athlete-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tempus-ex
- group: company
  title: ''
  type: Blog
  url: https://infiniteathlete.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://infiniteathlete.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://infiniteathlete.ai/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infiniteathlete.ai/privacy
created: '2026-07-17'
description: Infinite Athlete is a sports technology company that brings together leading companies in performance biomechanics and real-time video to deliver data-driven, actionable insights for elite athlete evaluation, development, health, and safety. Its work spans athlete performance frameworks, biomechanics research and development, a real-time video and data capture technology platform, facility design and hardware installation, sports operational efficiency, and equipment/facility/surface analysis and certification for major leagues and teams. Its developer-facing product is FusionFeed, a sports and performance data API (REST, GraphQL, and the proprietary FQL query language) built on the Tempus Ex platform that exposes schedules, rosters, official and automated statistics, telemetry, video feeds, and virtual camera data. The developer platform is currently invite-only. Infinite Athlete is backed by a16z and has been recognized among the "10 Most Innovative Sports Tech Companies"
  by Sports Business Journal.
image: https://static.infiniteathlete.ai/logo_icon_dark_705bc0c5c9.svg
layout: provider
modified: '2026-07-19'
name: Infinite Athlete
nav: Providers
network: true
overview: 'Infinite Athlete is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Sports Technology, Sports Data, and Athlete Performance.


  Infinite Athlete''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 2
scopes:
- name: Infinite Athlete Scopes
  scope_count: 7
  slug: infinite-athlete-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 22.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 23.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinite-athlete/infinite-athlete-2026-07-25T222606.png
security:
- kind: authentication
  name: Infinite Athlete Authentication
  slug: infinite-athlete-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Infinite Athlete Domain Security
  slug: infinite-athlete-domain-security
  summary_line: TLSv1.3 · DMARC
slug: infinite-athlete
tags:
- Company
- Sports
- Sports Technology
- Sports Data
- Athlete Performance
- Biomechanics
- Video
- Real-Time Data
- Analytics
- GraphQL
website: https://infiniteathlete.ai/developers
---
