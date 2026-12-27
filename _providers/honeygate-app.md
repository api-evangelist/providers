---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for HoneyGate Discord bot integration
  name: HoneyGate API
  slug: honeygate-api
- description: 'HoneyGate API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HoneyGate API
  slug: honeygate-app-api
artifact_total: 11
asyncapis:
- description: ''
  name: Honeygate App Webhooks
  slug: honeygate-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/honeygate-app/plans/honeygate-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honeygate-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/honeygate-app/rules/honeygate-app-rules.yml
  title: ''
  type: Spectral
  url: rules/honeygate-app-rules.yml
- group: design
  href: https://artifacts.apis.io/honeygate-app/json-ld/honeygate-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/honeygate-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/honeygate-app/vocabulary/honeygate-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/honeygate-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/honeygate-app/asyncapi/honeygate-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/honeygate-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/honeygate-app/data-model/honeygate-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/honeygate-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/honeygate-app/conventions/honeygate-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/honeygate-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/honeygate-app/conventions/honeygate-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/honeygate-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/honeygate-app/conformance/honeygate-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honeygate-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/honeygate-app/hosts/honeygate-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeygate-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/honeygate-app/vendors/honeygate-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeygate-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honeygate.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honeygate.app/privacy
- group: start
  title: ''
  type: Login
  url: https://honeygate.app/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://honeygate.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://honeygate.app/docs/start-here/first-time-setup
- group: auth
  href: https://artifacts.apis.io/honeygate-app/security/honeygate-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeygate-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honeygate.app/
- group: docs
  title: ''
  type: Documentation
  url: https://honeygate.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://honeygate.app/#pricing
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are HTML without a published OpenAPI, AsyncAPI, GraphQL, or gRPC spec.
  evidence:
  - status: 200
    url: https://honeygate.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HoneyGate is a Discord bot that unifies community management, leveling, games, and anti‑spam features into a single solution. It tracks members across multiple servers, rewards genuine activity, detects scammers and alt‑farmers, and offers customizable roles, leaderboards, and moderation tools. The bot aims to provide smooth onboarding, engaging experiences, and reliable automation for Discord communities, helping creators retain members and maintain healthy server ecosystems.
image: https://honeygate.app/assets/themes/default/brand/honeygate-og-image.png?v=1783023602
json_schemas:
- name: PostApiV1PublicApiPointsAwardRequest
  property_count: 4
  slug: honeygate-app-post-api-v1-public-api-points-award-request
- name: PostPointsAwardRequest
  property_count: 5
  slug: honeygate-app-post-points-award-request
- name: PostPointsReverseRequest
  property_count: 3
  slug: honeygate-app-post-points-reverse-request
- name: PostPointsSpendRequest
  property_count: 5
  slug: honeygate-app-post-points-spend-request
jsonld:
- class_count: 4
  name: Honeygate App Context
  property_count: 7
  slug: honeygate-app-context
layout: provider
modified: '2026-11-11'
name: HoneyGate
nav: Providers
network: true
overview: 'HoneyGate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bot, Discord, Community, and Automation.


  The HoneyGate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HoneyGate''s developer surface includes changelog, getting-started guide, documentation, pricing, and 16 more developer resources.'
plans:
- name: HoneyGate Plans Pricing
  plan_count: 2
  slug: honeygate-app-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: HoneyGate API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: honeygate-app-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 32.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honeygate-app/honeygate-app-2026-12-08T214944.png
security:
- kind: domain-security
  name: HoneyGate Domain Security
  slug: honeygate-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: honeygate-app
tags:
- Company
- Bot
- Discord
- Community
- Automation
website: https://honeygate.app/
---
