---
access_model:
  confidence: high
  gated: none
  gated_source: []
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - '{''url'': ''https://www.joy2move.net/api/catalog/v1/openapi'', ''status'': 200, ''note'': ''OpenAPI declares security [] and no securitySchemes; info.description: No account or credentials required''}'
  - '{''url'': ''https://www.joy2move.net/api/exercises/mcp'', ''status'': 200, ''note'': ''tools/list answered without credentials''}'
  - '{''note'': ''Owner correction, hello@joy2move.net 2026-12-06: Catalog API is free, public and keyless, no sign-up required''}'
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Joy2Move Agentic Access
  operation_count: 1
  slug: joy2move-net-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.joy2move.net
  baseurl_source: declared
  description: Search Joy2Move's public home workouts by title, type, equipment, body area, difficulty, or length. Get a workout with its app link and browse program outlines. Read-only, no key needed.
  name: Joy2Move Catalog API
  slug: joy2move-net-catalog-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/joy2move-net/capabilities/joy2move-net-capability-edges.yml
  title: Joy2Move Business Capability Map
  type: CapabilityMap
  url: capabilities/joy2move-net-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/joy2move-net/errors/joy2move-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/joy2move-net-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/joy2move-net/agentic-access/joy2move-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/joy2move-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/joy2move-net/rules/joy2move-net-rules.yml
  title: ''
  type: Spectral
  url: rules/joy2move-net-rules.yml
- group: design
  href: https://artifacts.apis.io/joy2move-net/conformance/joy2move-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joy2move-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/joy2move-net/llms/joy2move-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joy2move-net-llms.txt
- group: other
  href: https://artifacts.apis.io/joy2move-net/hosts/joy2move-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joy2move-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/joy2move-net/vendors/joy2move-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joy2move-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joy2move.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joy2move.net/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.joy2move.net/developers
- group: auth
  href: https://artifacts.apis.io/joy2move-net/security/joy2move-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joy2move-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joy2move.net
- group: operate
  title: ''
  type: Support
  url: https://www.joy2move.net/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.joy2move.net/api/catalog/v1/openapi
- group: agent
  title: Joy2Move Exercise Library MCP Server
  type: MCPServer
  url: https://www.joy2move.net/api/exercises/mcp
created: '2026-11-29'
description: Joy2Move provides a free, keyless, read‑only catalog of at‑home workout programs via its public API. The service offers over 300 workout entries covering various styles such as Pilates, HIIT, Tabata, and strength training. Users can search workouts by title, type, equipment, body area, difficulty or length, get a single workout with its app link, and browse program outlines, without an API key or sign-up. The platform is operated by SC GLOBAL PERSPECTIVE SRL and emphasizes accessibility, privacy, and a simple RESTful interface.
image: https://www.joy2move.net/images/social/joy2move-share-2026-11.jpg
layout: provider
mcp_servers:
- description: Read-only MCP server for the Joy2Move exercise library (tools search_exercises and get_exercise), no auth. Registry name io.github.AG-ITAcademy/home-fitness-exercise-library.
  name: Joy2Move Exercise Library MCP Server
  slug: joy2move-exercise-library-mcp-server
modified: '2026-12-06'
name: Joy2Move
nav: Providers
network: true
overview: 'Joy2Move publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Catalog API. Tagged areas include Company, Fitness, and Workouts.


  The Joy2Move catalog on APIs.io includes 1 Spectral governance ruleset.


  Joy2Move''s developer surface includes support, documentation, and 14 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Joy2Move API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: joy2move-net-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 30.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.28
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 40.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/joy2move-net/joy2move-net-2026-12-08T222020.png
security:
- kind: domain-security
  name: Joy2Move Domain Security
  slug: joy2move-net-domain-security
  summary_line: TLSv1.3 · HSTS
slug: joy2move-net
tags:
- Company
- Fitness
- Workouts
website: https://www.joy2move.net
---
