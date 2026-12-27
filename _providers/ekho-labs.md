---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ekho Labs Agentic Access
  operation_count: 4
  slug: ekho-labs-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://ekholabs.com
  baseurl_source: declared
  description: The Mcp API from Ekho Labs, for mcp.
  name: Ekho Labs MCP API
  slug: ekho-labs-mcp-api
- baseURL: https://ekholabs.com
  baseurl_source: declared
  description: The Status API from Ekho Labs, for status.
  name: Ekho Labs Status API
  slug: ekho-labs-status-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/ekho-labs/agentic-access/ekho-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ekho-labs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ekho-labs/rate-limits/ekho-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ekho-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ekho-labs/rules/ekho-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/ekho-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/ekho-labs/json-ld/ekho-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ekho-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/ekho-labs/vocabulary/ekho-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ekho-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ekho-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ekho-labs/data-model/ekho-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ekho-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/ekho-labs/conventions/ekho-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ekho-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ekho-labs/authentication/ekho-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ekho-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/ekho-labs/lifecycle/ekho-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ekho-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ekho-labs/errors/ekho-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ekho-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ekho-labs/conformance/ekho-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ekho-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/ekho-labs/overlays/ekho-labs-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ekho-labs-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ekho-labs/llms/ekho-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ekho-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/ekho-labs/mcp/ekho-labs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ekho-labs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ekho-labs/mcp/ekho-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ekho-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ekho-labs/well-known/ekho-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ekho-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/ekho-labs/hosts/ekho-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ekho-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/ekho-labs/integrations/ekho-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ekho-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ekho-labs/vendors/ekho-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ekho-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ekho-labs/security/ekho-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ekho-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ekholabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ekholabs.com/api/public-reading.md
- group: company
  title: ''
  type: Blog
  url: https://ekholabs.com/blog/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://ekholabs.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ekho-labs
- group: other
  title: ''
  type: X
  url: https://x.com/ekholabs
created: '2026-12-15'
description: 'Ekho Labs (Ekho Labs Inc., Y Combinator-backed) provides managed inventory planning and replenishment: a real person responsible for the work, backed by AI agents working around the clock, plans inventory, manages exceptions, chases suppliers and keeps purchase and customer orders moving for manufacturers, retailers and logistics/3PL operators. It also publishes freight-disruption intelligence briefs, and a read-only public website reading interface (MCP over Streamable HTTP, described by an OpenAPI transport document) that only reads its published pages.'
image: https://ekholabs.com/public/og-home.png
json_schemas:
- name: Ekho Labs Mcp Tools List
  property_count: 0
  slug: ekho-labs-mcp-tools-list
jsonld:
- class_count: 3
  name: Ekho Labs Context
  property_count: 9
  slug: ekho-labs-context
layout: provider
mcp_servers:
- description: Official, unauthenticated, read-only MCP server (Streamable HTTP, protocol 2025-06-18) that reads seven published Ekho Labs website Markdown pages. Per the provider it does not access customer data or
  name: Ekho Labs Public Website MCP Server
  slug: ekho-labs-public-website-mcp-server
modified: '2026-12-15'
name: Ekho Labs
nav: Providers
network: true
overview: 'Ekho Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP API and Status API. Tagged areas include Company, Inventory Planning, Replenishment, Supply Chain, and Logistics.


  The Ekho Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ekho Labs'' developer surface includes authentication, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: Ekho Labs Plans Pricing
  plan_count: 0
  slug: ekho-labs-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Ekho Labs Rate Limits
  slug: ekho-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Ekho Labs API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: ekho-labs-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.3
  coverage:
    artifact_dirs: 27
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.3
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 25.0
    discoverability: 85.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ekho Labs Authentication
  slug: ekho-labs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ekho Labs Domain Security
  slug: ekho-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ekho-labs-read-public-content
  slug: ekho-labs-read-public-content
  url: https://artifacts.apis.io/ekho-labs/skills/ekho-labs-read-public-content.md
slug: ekho-labs
tags:
- Company
- Inventory Planning
- Replenishment
- Supply Chain
- Logistics
- Freight
- AI Agents
- MCP
website: https://ekholabs.com/
---
