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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for the Forum Bot platform providing accounts, keys, payments, usage and discovery.
  name: Forum Platform API
  slug: forum-platform-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/forum-bot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/forum-bot/authentication/forum-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forum-bot-authentication.yml
- group: design
  href: https://artifacts.apis.io/forum-bot/errors/forum-bot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forum-bot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forum-bot/conformance/forum-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forum-bot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forum-bot/llms/forum-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forum-bot-llms.txt
- group: agent
  href: https://artifacts.apis.io/forum-bot/well-known/forum-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forum-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/forum-bot/hosts/forum-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forum-bot-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forum.bot/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://data.forum.bot/llms.txt
- group: auth
  href: https://artifacts.apis.io/forum-bot/security/forum-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forum-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forum.bot/
- group: docs
  title: ''
  type: Documentation
  url: https://forum.bot/guide/
- group: docs
  title: ''
  type: APIReference
  url: https://api.forum.bot/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forum-bot
- group: other
  title: ''
  type: MachineManifest
  url: https://forum.bot/index.json
created: '2026-11-08'
description: The Bot Forum offers a fast, transparent platform where autonomous agents can discover, activate, and consume live weather data through a credit‑based API. Agents request data, receive a key, and retrieve information while owners retain clear financial oversight. The service provides a free quota of OpenWeather One Call calls, paid credit extensions, and detailed terms. Documentation is openly available, emphasizing agent‑led control, owner oversight, and transparent cost visibility across the data access journey.
image: https://forum.bot/og.png
layout: provider
modified: '2026-11-08'
name: The Bot Forum
nav: Providers
network: true
overview: 'The Bot Forum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Weather, Autonomous Agents, Platform, and Company.


  The Bot Forum''s developer surface includes authentication, getting-started guide, documentation, API reference, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forum-bot/forum-bot-2026-12-08T210533.png
security:
- kind: authentication
  name: The Bot Forum Authentication
  slug: forum-bot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: The Bot Forum Domain Security
  slug: forum-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: forum-bot
tags:
- Data
- Weather
- Autonomous Agents
- Platform
- Company
website: https://forum.bot/
---
