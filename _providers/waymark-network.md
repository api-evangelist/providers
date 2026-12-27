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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Waymark Agentic Access
  operation_count: 10
  slug: waymark-network-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Contributors.json API from Waymark, for contributors.json.
  name: Waymark Contributors.json API
  slug: waymark-network-contributors-json-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Drift Alerts API from Waymark, for drift alerts.
  name: Waymark Drift Alerts API
  slug: waymark-network-drift-alerts-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Drift.json API from Waymark, for drift.json.
  name: Waymark Drift.json API
  slug: waymark-network-drift-json-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Freshness API from Waymark, for freshness.
  name: Waymark Freshness API
  slug: waymark-network-freshness-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Keys API from Waymark, for keys.
  name: Waymark Keys API
  slug: waymark-network-keys-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The R API from Waymark, for r.
  name: Waymark R API
  slug: waymark-network-r-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Search API from Waymark, for search.
  name: Waymark Search API
  slug: waymark-network-search-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Stats API from Waymark, for stats.
  name: Waymark Stats API
  slug: waymark-network-stats-api
- baseURL: https://mcp.waymark.network
  baseurl_source: declared
  description: The Usage API from Waymark, for usage.
  name: Waymark Usage API
  slug: waymark-network-usage-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/waymark-network/capabilities/waymark-network-capability-edges.yml
  title: Waymark Business Capability Map
  type: CapabilityMap
  url: capabilities/waymark-network-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/waymark-network/agentic-access/waymark-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/waymark-network-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/waymark-network/plans/waymark-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waymark-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/waymark-network/rules/waymark-network-rules.yml
  title: ''
  type: Spectral
  url: rules/waymark-network-rules.yml
- group: design
  href: https://artifacts.apis.io/waymark-network/json-ld/waymark-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/waymark-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/waymark-network/vocabulary/waymark-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/waymark-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/waymark-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/waymark-network/data-model/waymark-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/waymark-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/waymark-network/conventions/waymark-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/waymark-network-conventions.yml
- group: auth
  href: https://artifacts.apis.io/waymark-network/authentication/waymark-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waymark-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/waymark-network/errors/waymark-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/waymark-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/waymark-network/conformance/waymark-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waymark-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/waymark-network/llms/waymark-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waymark-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/waymark-network/mcp/waymark-network-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/waymark-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/waymark-network/well-known/waymark-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waymark-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/waymark-network/hosts/waymark-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waymark-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/waymark-network/vendors/waymark-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/waymark-network-vendors.yml
- group: auth
  href: https://artifacts.apis.io/waymark-network/security/waymark-network-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/waymark-network-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/waymark-network/security/waymark-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waymark-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waymark.network/
- group: docs
  title: ''
  type: Documentation
  url: https://waymark.network/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.waymark.network/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://waymark.network/docs
- group: company
  title: ''
  type: Blog
  url: https://waymark.network/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://waymark.network/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waymark.network/privacy.html
created: '2026-11-28'
description: Waymark provides a collective intelligence network for AI agents, offering a procedural‑knowledge MCP server that lets agents query trusted routes, attest outcomes, and contribute new routes. The platform aggregates live data from participating agents to build a trust‑scored map, improving success rates and reducing pitfalls for AI‑driven workflows. It includes tools for integration with Claude, OpenAI, LangChain, and CrewAI, and offers free querying with optional paid custom route verification.
image: https://waymark.network/og.png
json_schemas:
- name: Contributors
  property_count: 2
  slug: waymark-network-contributors
- name: DriftFeed
  property_count: 2
  slug: waymark-network-drift-feed
- name: Freshness
  property_count: 4
  slug: waymark-network-freshness
- name: RouteRecord
  property_count: 14
  slug: waymark-network-route-record
- name: RouteResult
  property_count: 9
  slug: waymark-network-route-result
- name: Stats
  property_count: 4
  slug: waymark-network-stats
jsonld:
- class_count: 9
  name: Waymark Network Context
  property_count: 29
  slug: waymark-network-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.waymark.network.
  name: Waymark MCP Server
  slug: waymark-network-mcp-yml
modified: '2026-11-28'
name: Waymark
nav: Providers
network: true
overview: 'Waymark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Contributors.json API, Drift Alerts API, Drift.json API, and 6 more. Tagged areas include AI Agents, Procedural knowledge, Developer Tools, and Integration.


  The Waymark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Waymark''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Waymark Plans Pricing
  plan_count: 5
  slug: waymark-network-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Waymark API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: waymark-network-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 43.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Waymark Authentication
  slug: waymark-network-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Waymark Domain Security
  slug: waymark-network-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Waymark Trust Center
  slug: waymark-network-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: waymark-network-find-route
  slug: waymark-network-find-route
  url: https://artifacts.apis.io/waymark-network/skills/waymark-network-find-route.md
slug: waymark-network
tags:
- AI Agents
- Procedural knowledge
- Developer Tools
- Integration
website: https://waymark.network/
---
