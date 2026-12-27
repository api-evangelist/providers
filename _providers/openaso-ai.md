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
    event_surface_described: documented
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for OpenASO MCP providing tools for App Store Optimization via AI agents. Documentation at https://openaso.ai/reference.
  name: OpenASO API
  slug: openaso-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/openaso-ai/changelog/openaso-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openaso-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/openaso-ai/authentication/openaso-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openaso-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/openaso-ai/llms/openaso-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openaso-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/openaso-ai/well-known/openaso-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openaso-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/openaso-ai/hosts/openaso-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openaso-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/openaso-ai/vendors/openaso-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openaso-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://openaso.ai/tools/webhook
- group: company
  title: ''
  type: Newsroom
  url: https://openaso.ai/charts/us/news/free
- group: start
  title: ''
  type: Login
  url: https://openaso.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://openaso.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://openaso.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://openaso.ai/docs
- group: auth
  href: https://artifacts.apis.io/openaso-ai/security/openaso-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openaso-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openaso.ai/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on documented API hosts.
  evidence:
  - status: 404
    url: https://api.openaso.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Openaso provides an App Store Optimization (ASO) MCP server for AI agents, enabling automated keyword research, ranking tracking, and metadata generation for iOS apps. The platform offers a single endpoint with tools for rank checking, competitor analysis, volume insights, and revenue estimation, supporting up to 500 free calls per day. It targets developers and AI agents seeking to improve app store visibility through data-driven recommendations and continuous monitoring.
image: https://openaso.ai/opengraph-image?8d875631380db36c
layout: provider
modified: '2026-11-19'
name: openaso
nav: Providers
network: true
overview: 'openaso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ASO, MCP, Artificial Intelligence, App Store, and Optimization.


  openaso''s developer surface includes changelog, authentication, API reference, getting-started guide, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: openaso Authentication
  slug: openaso-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: openaso Domain Security
  slug: openaso-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openaso-ai
tags:
- ASO
- MCP
- Artificial Intelligence
- App Store
- Optimization
website: https://openaso.ai/
---
