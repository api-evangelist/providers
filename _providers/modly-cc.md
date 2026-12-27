---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Modly Agentic Access
  operation_count: 7
  slug: modly-cc-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://modly.cc/api/v1
  baseurl_source: declared
  description: The Guild API from Modly — 1 operation(s) for guild.
  name: Modly Guild API
  slug: modly-cc-guild-api
- baseURL: https://modly.cc/api/v1
  baseurl_source: declared
  description: The Leveling API from Modly — 1 operation(s) for leveling.
  name: Modly Leveling API
  slug: modly-cc-leveling-api
- baseURL: https://modly.cc/api/v1
  baseurl_source: declared
  description: The Moderation API from Modly — 1 operation(s) for moderation.
  name: Modly Moderation API
  slug: modly-cc-moderation-api
- baseURL: https://modly.cc/api/v1
  baseurl_source: declared
  description: The Modules API from Modly — 3 operation(s) for modules.
  name: Modly Modules API
  slug: modly-cc-modules-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/modly-cc/agentic-access/modly-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modly-cc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/modly-cc/plans/modly-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modly-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/modly-cc/rules/modly-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/modly-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/modly-cc/json-ld/modly-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modly-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/modly-cc/vocabulary/modly-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modly-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/modly-cc/data-model/modly-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modly-cc-data-model.yml
- group: design
  href: https://artifacts.apis.io/modly-cc/errors/modly-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modly-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modly-cc/conformance/modly-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modly-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modly-cc/llms/modly-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modly-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/modly-cc/hosts/modly-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modly-cc-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://modly.cc/login
- group: auth
  href: https://artifacts.apis.io/modly-cc/authentication/modly-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modly-cc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modly-cc/security/modly-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modly-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modly.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://modly.cc/docs
- group: docs
  title: ''
  type: APIReference
  url: https://modly.cc/api/v1/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://modly.cc/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://modly.cc/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://modly.cc/status
created: '2026-11-19'
description: Modly provides an all-in-one Discord bot platform offering moderation, AI assistance, and team management modules. It features a free core with over 20 modules, supports multiple languages, and integrates with AI providers like OpenAI, Anthropic, and Google. Users can add the bot to their servers with granular permissions, customize modules via a dashboard, and upgrade for higher limits. The service emphasizes privacy, encrypting OAuth tokens at rest, and offers extensive documentation and developer APIs for extending functionality.
json_schemas:
- name: ConfigUpdate
  property_count: 3
  slug: modly-cc-config-update
- name: LeaderboardEntry
  property_count: 6
  slug: modly-cc-leaderboard-entry
- name: ModerationCase
  property_count: 9
  slug: modly-cc-moderation-case
- name: ModuleConfig
  property_count: 6
  slug: modly-cc-module-config
- name: ModuleSchema
  property_count: 3
  slug: modly-cc-module-schema
- name: ModuleSummary
  property_count: 5
  slug: modly-cc-module-summary
jsonld:
- class_count: 11
  name: Modly Cc Context
  property_count: 38
  slug: modly-cc-context
layout: provider
modified: '2026-11-19'
name: Modly
nav: Providers
network: true
overview: 'Modly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Guild API, Leveling API, Moderation API, and 1 more. Tagged areas include Discord, Bot, Moderation, Artificial Intelligence, and Community.


  The Modly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Modly''s developer surface includes authentication, documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: Modly Plans Pricing
  plan_count: 4
  slug: modly-cc-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Modly API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 3
  slug: modly-cc-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 37.2
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Modly Authentication
  slug: modly-cc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Modly Domain Security
  slug: modly-cc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: modly-cc
tags:
- Discord
- Bot
- Moderation
- Artificial Intelligence
- Community
website: https://modly.cc/
---
