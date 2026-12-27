---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Single-endpoint GraphQL API (queries, mutations and websocket subscriptions) for building display, control and monitoring apps on top of Soundtrack — now-playing, playback control, device pairing, sch
  name: Soundtrack API
  slug: soundtrack-api
artifact_total: 9
asyncapis:
- description: 'Event/streaming surface of the Soundtrack API, derived from the GraphQL Subscriptions root type via introspection. Clients subscribe over websocket to the single GraphQL endpoint (token supplied as a '
  name: Soundtrack API — GraphQL Subscriptions
  slug: soundtrack-your-brand-subscriptions-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/soundtrack-your-brand/plans/soundtrack-your-brand-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soundtrack-your-brand-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/soundtrack-your-brand/security/soundtrack-your-brand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundtrack-your-brand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soundtrackyourbrand.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.soundtrackyourbrand.com/v2/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.soundtrackyourbrand.com/v2/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.soundtrackyourbrand.com/v2/explore
- group: start
  title: ''
  type: GettingStarted
  url: https://api.soundtrackyourbrand.com/v2/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.soundtrackyourbrand.com/v2/docs/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.soundtrack.io/
- group: company
  title: ''
  type: Blog
  url: https://www.soundtrackyourbrand.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.soundtrackyourbrand.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soundtrackyourbrand
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soundtrackyourbrand.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.soundtrackyourbrand.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.soundtrackyourbrand.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soundtrackyourbrand.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soundtrackyourbrand.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/soundtrack-your-brand/authentication/soundtrack-your-brand-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soundtrack-your-brand-authentication.yml
- group: design
  href: https://artifacts.apis.io/soundtrack-your-brand/conventions/soundtrack-your-brand-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soundtrack-your-brand-conventions.yml
- group: design
  href: https://artifacts.apis.io/soundtrack-your-brand/errors/soundtrack-your-brand-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soundtrack-your-brand-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soundtrack-your-brand/lifecycle/soundtrack-your-brand-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soundtrack-your-brand-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soundtrack-your-brand/conformance/soundtrack-your-brand-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soundtrack-your-brand-conformance.yml
- group: design
  href: https://artifacts.apis.io/soundtrack-your-brand/data-model/soundtrack-your-brand-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soundtrack-your-brand-data-model.yml
- group: docs
  href: https://artifacts.apis.io/soundtrack-your-brand/asyncapi/soundtrack-your-brand-subscriptions-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/soundtrack-your-brand-subscriptions-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/soundtrack-your-brand/mcp/soundtrack-your-brand-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/soundtrack-your-brand-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soundtrack-your-brand/llms/soundtrack-your-brand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soundtrack-your-brand-llms.txt
- group: build
  href: https://artifacts.apis.io/soundtrack-your-brand/packages/soundtrack-your-brand-packages.yml
  title: ''
  type: Packages
  url: packages/soundtrack-your-brand-packages.yml
- group: agent
  href: https://artifacts.apis.io/soundtrack-your-brand/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Soundtrack Your Brand (Soundtrack) is a Stockholm-based business music streaming company that provides licensed background music for physical spaces such as retail stores, restaurants, cafes, hotels and gyms. Its Soundtrack API is a single-endpoint GraphQL API that lets partners and customers build display, control and monitoring applications on top of Soundtrack: read what is currently playing in a sound zone, control playback, pair playback devices, and manage schedules, playlists and music libraries across accounts and locations. The API is free for paying Soundtrack customers and is complemented by a partner-gated native Player SDK for embedding Soundtrack playback in hardware.'
finops:
- has_sources: true
  method: derived
  name: Soundtrack Your Brand Finops
  primary_unit: zone
  service_category: ''
  slug: soundtrack-your-brand-finops
  template: false
image: https://api.soundtrackyourbrand.com/v2/docs/img/favicon.ico
layout: provider
modified: '2026-07-21'
name: Soundtrack Your Brand
nav: Providers
network: true
overview: 'Soundtrack Your Brand is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Streaming, Background Music, and GraphQL.


  The Soundtrack Your Brand catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Soundtrack Your Brand''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, support, pricing, and 21 more developer resources.'
plans:
- name: Soundtrack Your Brand Plans Pricing
  plan_count: 6
  slug: soundtrack-your-brand-plans-pricing
random_paper: 38
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 43.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 51.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 43.2
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soundtrack-your-brand/soundtrack-your-brand-2026-08-17T082005.png
security:
- kind: authentication
  name: Soundtrack Your Brand Authentication
  slug: soundtrack-your-brand-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Soundtrack Your Brand Domain Security
  slug: soundtrack-your-brand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Show what's playing in a sound zone
  slug: soundtrack-your-brand-now-playing
  url: https://artifacts.apis.io/soundtrack-your-brand/skills/soundtrack-your-brand-now-playing.md
- name: Pair a playback device to a sound zone
  slug: soundtrack-your-brand-pair-device
  url: https://artifacts.apis.io/soundtrack-your-brand/skills/soundtrack-your-brand-pair-device.md
- name: Control playback in a sound zone
  slug: soundtrack-your-brand-playback-control
  url: https://artifacts.apis.io/soundtrack-your-brand/skills/soundtrack-your-brand-playback-control.md
slug: soundtrack-your-brand
tags:
- Company
- Music
- Music Streaming
- Background Music
- GraphQL
- Retail
- Hospitality
- Audio
- Real-Time
website: https://www.soundtrackyourbrand.com
---
