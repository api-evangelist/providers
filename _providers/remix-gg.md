---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Remix gaming platform, documented at the developer docs.
  name: Remix API
  slug: remix-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/remix-gg/plans/remix-gg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remix-gg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/remix-gg/changelog/remix-gg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/remix-gg-changelog.yml
- group: auth
  href: https://artifacts.apis.io/remix-gg/authentication/remix-gg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remix-gg-authentication.yml
- group: agent
  href: https://artifacts.apis.io/remix-gg/llms/remix-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remix-gg-llms.txt
- group: other
  href: https://artifacts.apis.io/remix-gg/hosts/remix-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remix-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/remix-gg/vendors/remix-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remix-gg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remix.gg/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remix.gg/legal/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://remix.gg/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.remix.gg/
- group: auth
  href: https://artifacts.apis.io/remix-gg/security/remix-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remix-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remix.gg/
coverage:
  checked: '2026-11-23'
  detail: Developer docs are JavaScript-rendered and no OpenAPI, GraphQL, or AsyncAPI files were found on any host.
  evidence:
  - status: 404
    url: https://api.remix.gg/openapi.json
  - status: 307
    url: https://docs.remix.gg/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Remix is an online gaming platform that lets creators build and share instant multiplayer games. Players can join a vibrant community, discover thousands of games, and compete for prizes. The service offers tools for creators, real‑time social features, and a marketplace for game monetization. Remix emphasizes zero‑friction access, cross‑platform play, and community support, positioning itself as an arcade for modern gamers.
image: https://remix.gg/opengraph-image.jpg
layout: provider
modified: '2026-11-22'
name: Remix
nav: Providers
network: true
overview: 'Remix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Platform, Multiplayer, Community, and Creators.


  Remix''s developer surface includes changelog, authentication, getting-started guide, documentation, and 8 more developer resources.'
plans:
- name: Remix Plans Pricing
  plan_count: 4
  slug: remix-gg-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: derived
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
security:
- kind: authentication
  name: Remix Authentication
  slug: remix-gg-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Remix Domain Security
  slug: remix-gg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remix-gg
tags:
- Gaming
- Platform
- Multiplayer
- Community
- Creators
website: https://remix.gg/
---
