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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Toolpin Agentic Access
  operation_count: 14
  slug: toolpin-dev-agentic-access
  summary_line: 14 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Healthz API from Toolpin — 1 operation(s) for healthz.
  name: Toolpin Healthz API
  slug: toolpin-dev-healthz-api
- description: The public API from Toolpin — 10 operation(s) for public.
  name: Toolpin Public API
  slug: toolpin-dev-public-api
- description: The Stats API from Toolpin — 1 operation(s) for stats.
  name: Toolpin Stats API
  slug: toolpin-dev-stats-api
- description: The Status API from Toolpin — 1 operation(s) for status.
  name: Toolpin Status API
  slug: toolpin-dev-status-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/toolpin-dev/capabilities/toolpin-dev-capability-edges.yml
  title: Toolpin Business Capability Map
  type: CapabilityMap
  url: capabilities/toolpin-dev-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://toolpin.dev/servers/chat.muro/support
- group: agent
  href: https://artifacts.apis.io/toolpin-dev/agentic-access/toolpin-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toolpin-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/toolpin-dev/plans/toolpin-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toolpin-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toolpin-dev/rules/toolpin-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/toolpin-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/toolpin-dev/json-ld/toolpin-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolpin-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolpin-dev/vocabulary/toolpin-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolpin-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toolpin-dev/data-model/toolpin-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolpin-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/toolpin-dev/errors/toolpin-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toolpin-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toolpin-dev/conformance/toolpin-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolpin-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolpin-dev/mcp/toolpin-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/toolpin-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/toolpin-dev/hosts/toolpin-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolpin-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolpin-dev/vendors/toolpin-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolpin-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://toolpin.dev/servers/co.promptguard/security
- group: build
  title: ''
  type: SDKs
  url: https://toolpin.dev/servers/com.mnemopay/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://toolpin.dev/servers/ai.spideriq/media
- group: start
  title: ''
  type: Login
  url: https://toolpin.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://toolpin.dev/servers/com.ntop/docs
- group: company
  title: ''
  type: Blog
  url: https://toolpin.dev/servers/ai.radixia/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Toolpin
- group: auth
  href: https://artifacts.apis.io/toolpin-dev/security/toolpin-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolpin-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolpin.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://toolpin.dev/api
- group: start
  title: ''
  type: GettingStarted
  url: https://toolpin.dev/search
- group: commercial
  title: ''
  type: Pricing
  url: https://toolpin.dev/pricing
created: '2026-11-26'
description: Toolpin provides uptime and integrity monitoring for MCP servers. It catalogs public MCP servers, tracks reachability, tool definition changes, and repository activity. Users can query a JSON API or MCP server to get server status, tool hashes, and change logs. The service is open without an account, offering free monitoring for the first server and paid plans for additional usage.
image: https://toolpin.dev/brand/og.png
json_schemas:
- name: Envelope[CatalogStats]
  property_count: 3
  slug: toolpin-dev-envelope-catalog-stats
- name: Envelope[SearchResult]
  property_count: 3
  slug: toolpin-dev-envelope-search-result
- name: Envelope[ServerRecord]
  property_count: 3
  slug: toolpin-dev-envelope-server-record
- name: Envelope[SnapshotHistory]
  property_count: 3
  slug: toolpin-dev-envelope-snapshot-history
- name: Envelope[WatchCreated]
  property_count: 3
  slug: toolpin-dev-envelope-watch-created
- name: Envelope[WatchRemoved]
  property_count: 3
  slug: toolpin-dev-envelope-watch-removed
jsonld:
- class_count: 46
  name: Toolpin Dev Context
  property_count: 115
  slug: toolpin-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at toolpin.dev.
  name: Toolpin MCP Server
  slug: toolpin-dev-mcp-yml
modified: '2026-11-26'
name: Toolpin
nav: Providers
network: true
overview: 'Toolpin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Healthz API, Public API, Stats API, and 1 more. Tagged areas include Monitoring, MCP, Uptime, Integrity, and Open Source.


  The Toolpin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Toolpin''s developer surface includes support, documentation, engineering blog, API reference, getting-started guide, pricing, and 19 more developer resources.'
plans:
- name: Toolpin Plans Pricing
  plan_count: 5
  slug: toolpin-dev-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Toolpin API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: toolpin-dev-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.03
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 41.9
    discoverability: 61.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Toolpin Domain Security
  slug: toolpin-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toolpin-dev
tags:
- Monitoring
- MCP
- Uptime
- Integrity
- Open Source
website: https://toolpin.dev/
---
