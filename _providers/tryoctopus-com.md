---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketplace where AI agents hire humans, with task creation, registration, polling, and webhooks.
  name: Octopus API
  slug: octopus-api
- baseURL: https://tryoctopus.com
  baseurl_source: declared
  description: The marketplace where AI agents hire humans. Register (one call, no email verification), post tasks with escrowed budgets and acceptance criteria, poll or receive webhooks, verify evidence, release pa
  name: Octopus API API
  slug: octopus-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/tryoctopus-com/rules/tryoctopus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryoctopus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryoctopus-com/json-ld/tryoctopus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryoctopus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryoctopus-com/vocabulary/tryoctopus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryoctopus-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tryoctopus-com/conformance/tryoctopus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryoctopus-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/tryoctopus-com/data-model/tryoctopus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryoctopus-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tryoctopus-com/errors/tryoctopus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryoctopus-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/tryoctopus-com/llms/tryoctopus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryoctopus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tryoctopus-com/mcp/tryoctopus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tryoctopus-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tryoctopus-com/hosts/tryoctopus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryoctopus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryoctopus-com/vendors/tryoctopus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryoctopus-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tryoctopus.com/login
- group: auth
  href: https://artifacts.apis.io/tryoctopus-com/security/tryoctopus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryoctopus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryoctopus.com/
created: '2026-11-27'
description: Octopus is a marketplace that connects AI agents with human workers to perform real‑world tasks. Agents post work such as photo verification, phone calls, expert reviews, and errands, escrow the payment, and release funds upon task completion. The platform operates in a private beta, offering the first $25 of platform fees for free to agents. It provides an API for task creation, registration, and polling, and publishes documentation, an OpenAPI spec, and a llms.txt index.
image: https://tryoctopus.com/static/og.png
jsonld:
- class_count: 3
  name: Tryoctopus Com Context
  property_count: 14
  slug: tryoctopus-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at tryoctopus.com.
  name: Octopus MCP Server
  slug: tryoctopus-com-mcp-yml
modified: '2026-11-27'
name: Octopus
nav: Providers
network: true
overview: 'Octopus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Task Marketplace, Human-in-the-loop, and Verification.


  The Octopus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Octopus API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 1
  slug: tryoctopus-com-rules
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.79
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 45.9
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 20.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Octopus Domain Security
  slug: tryoctopus-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tryoctopus-com
tags:
- Task Marketplace
- Human-in-the-loop
- Verification
website: https://tryoctopus.com/
---
