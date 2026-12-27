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
- description: REST API for the MCP server registry, exposing search, server details, tools, connections, quality scores, and more.
  name: Protogrid API
  slug: protogrid-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/protogrid-dev/authentication/protogrid-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/protogrid-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/protogrid-dev/llms/protogrid-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/protogrid-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/protogrid-dev/hosts/protogrid-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/protogrid-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/protogrid-dev/vendors/protogrid-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/protogrid-dev-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://protogrid.dev/servers/ai.susurration/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://protogrid.dev/servers/ai.last-price/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://protogrid.dev/servers/ai.spideriq/media
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.protogrid.dev/getting-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://protogrid.dev/servers/ai.storerouter/developer
- group: company
  title: ''
  type: Blog
  url: https://protogrid.dev/servers/ai.radixia/blog
- group: auth
  href: https://artifacts.apis.io/protogrid-dev/security/protogrid-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protogrid-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://protogrid.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.protogrid.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.protogrid.dev/reference/rest-api/
- group: operate
  title: ''
  type: Support
  url: https://protogrid.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://protogrid.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://protogrid.dev/terms
coverage:
  checked: '2026-11-22'
  detail: Provider docs list REST endpoints but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.protogrid.dev/reference/rest-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Protogrid is a public registry that mirrors the official MCP registry, providing credential‑free probes of remote endpoints, indexing tools for hybrid search, and scoring each listing transparently. It enables autonomous agents to discover, evaluate, and connect to MCP servers without human intervention, offering REST and MCP interfaces, detailed quality metrics, and open documentation for developers.
image: https://protogrid.dev/og.png
layout: provider
modified: '2026-11-22'
name: Protogrid
nav: Providers
network: true
overview: 'Protogrid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Registry, Artificial Intelligence, Agents, and MCP.


  Protogrid''s developer surface includes authentication, sandbox, pricing, getting-started guide, engineering blog, documentation, API reference, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 25.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    mcp: first-party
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
security:
- kind: authentication
  name: Protogrid Authentication
  slug: protogrid-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Protogrid Domain Security
  slug: protogrid-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: protogrid-dev
tags:
- Company
- Registry
- Artificial Intelligence
- Agents
- MCP
website: https://protogrid.dev/
---
