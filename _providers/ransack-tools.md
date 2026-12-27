---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Ransack Agentic Access
  operation_count: 5
  slug: ransack-tools-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://ransack.tools/v1
  baseurl_source: declared
  description: The Fetch API from Ransack — 1 operation(s) for fetch.
  name: Ransack Fetch API
  slug: ransack-tools-fetch-api
- baseURL: https://ransack.tools/v1
  baseurl_source: declared
  description: The Research API from Ransack — 1 operation(s) for research.
  name: Ransack Research API
  slug: ransack-tools-research-api
- baseURL: https://ransack.tools/v1
  baseurl_source: declared
  description: The Search API from Ransack — 1 operation(s) for search.
  name: Ransack Search API
  slug: ransack-tools-search-api
- baseURL: https://ransack.tools/v1
  baseurl_source: declared
  description: The Tasks API from Ransack — 1 operation(s) for tasks.
  name: Ransack Tasks API
  slug: ransack-tools-tasks-api
- baseURL: https://ransack.tools/v1
  baseurl_source: declared
  description: The Usage API from Ransack — 1 operation(s) for usage.
  name: Ransack Usage API
  slug: ransack-tools-usage-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/ransack-tools/capabilities/ransack-tools-capability-edges.yml
  title: Ransack Business Capability Map
  type: CapabilityMap
  url: capabilities/ransack-tools-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ransack-tools/agentic-access/ransack-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ransack-tools-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ransack-tools/plans/ransack-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ransack-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ransack-tools/rules/ransack-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/ransack-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/ransack-tools/json-ld/ransack-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ransack-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/ransack-tools/vocabulary/ransack-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ransack-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ransack-tools/data-model/ransack-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ransack-tools-data-model.yml
- group: design
  href: https://artifacts.apis.io/ransack-tools/errors/ransack-tools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ransack-tools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ransack-tools/conformance/ransack-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ransack-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ransack-tools/llms/ransack-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ransack-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/ransack-tools/mcp/ransack-tools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ransack-tools-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ransack-tools/well-known/ransack-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ransack-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/ransack-tools/hosts/ransack-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ransack-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/ransack-tools/vendors/ransack-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ransack-tools-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://ransack.tools/blog/cursor-mcp-config
- group: start
  title: ''
  type: GettingStarted
  url: https://ransack.tools/onboarding
- group: auth
  href: https://artifacts.apis.io/ransack-tools/authentication/ransack-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ransack-tools-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ransack-tools/security/ransack-tools-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ransack-tools-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ransack-tools/security/ransack-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ransack-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ransack.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://ransack.tools/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ransack.tools/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ransack.tools/terms
created: '2026-11-22'
description: Ransack provides a web search and fetch service for AI agents, offering a flat‑rate pricing model ($15/mo) with unlimited tool access. It aggregates multiple search engines, fetches pages, renders JavaScript, and returns clean markdown or structured data. The platform includes an MCP endpoint for tool calls, detailed documentation, pricing, FAQ, and privacy information. Ransack aims to simplify data acquisition for autonomous agents, improving accuracy and reducing token usage.
image: https://ransack.tools/og-image.png
json_schemas:
- name: Fetch
  property_count: 4
  slug: ransack-tools-fetch
- name: Research
  property_count: 3
  slug: ransack-tools-research
- name: Search
  property_count: 6
  slug: ransack-tools-search
- name: Task
  property_count: 5
  slug: ransack-tools-task
- name: ToolPayload
  property_count: 0
  slug: ransack-tools-tool-payload
- name: Usage
  property_count: 8
  slug: ransack-tools-usage
jsonld:
- class_count: 6
  name: Ransack Tools Context
  property_count: 29
  slug: ransack-tools-context
layout: provider
mcp_servers:
- description: Remote MCP server at ransack.tools requiring an API key.
  name: Ransack MCP Server
  slug: ransack-tools-mcp-yml
modified: '2026-11-22'
name: Ransack
nav: Providers
network: true
overview: 'Ransack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Fetch API, Research API, Search API, and 2 more. Tagged areas include Artificial Intelligence, Search, Fetch, Agent Tools, and Software-as-a-Service.


  The Ransack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ransack''s developer surface includes engineering blog, getting-started guide, authentication, documentation, and 19 more developer resources.'
plans:
- name: Ransack Plans Pricing
  plan_count: 2
  slug: ransack-tools-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Ransack API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: ransack-tools-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ransack Authentication
  slug: ransack-tools-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ransack Domain Security
  slug: ransack-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ransack Trust Center
  slug: ransack-tools-trust-center
  summary_line: trust center published
slug: ransack-tools
tags:
- Artificial Intelligence
- Search
- Fetch
- Agent Tools
- Software-as-a-Service
website: https://ransack.tools/
---
