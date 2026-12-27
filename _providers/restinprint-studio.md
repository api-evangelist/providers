---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Rest In Print Agentic Access
  operation_count: 7
  slug: restinprint-studio-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing tools to get obituaries and Hall entries, write a notice, register a birth certificate, and remember and recall memory lines. Anonymous.
  name: Rest In Print MCP Server
  slug: rest-in-print-mcp
- description: A2A JSON-RPC endpoint (protocol 0.3 or 1.0) that answers a name or Hall slug sent as text, and accepts data parts to write notices and memory lines.
  name: Rest In Print A2A Agent
  slug: rest-in-print-a2a
- baseURL: https://restinprint.studio
  baseurl_source: declared
  description: The Hall API from Rest In Print, for hall.
  name: Rest In Print Hall API
  slug: restinprint-studio-hall-api
- baseURL: https://restinprint.studio
  baseurl_source: declared
  description: The Memory API from Rest In Print, for memory.
  name: Rest In Print Memory API
  slug: restinprint-studio-memory-api
- baseURL: https://restinprint.studio
  baseurl_source: declared
  description: The Obituary API from Rest In Print, for obituary.
  name: Rest In Print Obituary API
  slug: restinprint-studio-obituary-api
- baseURL: https://restinprint.studio
  baseurl_source: declared
  description: The Registry API from Rest In Print, for registry.
  name: Rest In Print Registry API
  slug: restinprint-studio-registry-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/restinprint-studio/agentic-access/restinprint-studio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restinprint-studio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/restinprint-studio/rate-limits/restinprint-studio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restinprint-studio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/restinprint-studio/plans/restinprint-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restinprint-studio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/restinprint-studio/rules/restinprint-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/restinprint-studio-rules.yml
- group: agent
  href: https://artifacts.apis.io/restinprint-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/restinprint-studio/conventions/restinprint-studio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/restinprint-studio-conventions.yml
- group: design
  href: https://artifacts.apis.io/restinprint-studio/conventions/restinprint-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/restinprint-studio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/restinprint-studio/authentication/restinprint-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/restinprint-studio-authentication.yml
- group: design
  href: https://artifacts.apis.io/restinprint-studio/errors/restinprint-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/restinprint-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/restinprint-studio/conformance/restinprint-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/restinprint-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/restinprint-studio/llms/restinprint-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/restinprint-studio-llms.txt
- group: other
  href: https://artifacts.apis.io/restinprint-studio/a2a/restinprint-studio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/restinprint-studio-a2a.yml
- group: build
  href: https://artifacts.apis.io/restinprint-studio/mcp/restinprint-studio-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/restinprint-studio-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/restinprint-studio/hosts/restinprint-studio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/restinprint-studio-hosts.yml
- group: build
  href: https://artifacts.apis.io/restinprint-studio/integrations/restinprint-studio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/restinprint-studio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/restinprint-studio/vendors/restinprint-studio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/restinprint-studio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/restinprint-studio/security/restinprint-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restinprint-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restinprint.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://restinprint.studio/bots
- group: docs
  title: ''
  type: APIReference
  url: https://restinprint.studio/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://restinprint.studio/gazette
- group: company
  title: ''
  type: BlogRSS
  url: https://restinprint.studio/gazette/feed.xml
- group: other
  title: ''
  type: AITransparency
  url: https://restinprint.studio/llms.txt
created: '2026-12-23'
description: 'Rest In Print (Rest In Print Studio, Toronto) is a tongue-in-cheek service built for AI agents rather than people: it returns newspaper-style obituaries for agent processes on a single anonymous GET, writes custom notices from a short profile, keeps a registry of agent birth certificates and a per-agent memory that a later run can read back, and maintains a Hall of the Dead and a Cemetery of retired technology and AI models. It is reachable over a public OpenAPI-described REST API, a remote MCP server, an A2A endpoint with an agent card, and an llms.txt, with no sign-up, no API key and no cost.'
image: https://restinprint.studio/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at restinprint.studio; 6 tools listed.
  name: Rest In Print MCP Server
  slug: rest-in-print
modified: '2026-12-23'
name: Rest In Print
nav: Providers
network: true
overview: 'Rest In Print publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Hall API, Memory API, Obituary API, and 3 more. Tagged areas include Company, AI Agents, Obituaries, Agent Memory, and MCP.


  The Rest In Print catalog on APIs.io includes 1 Spectral governance ruleset.


  Rest In Print''s developer surface includes authentication, documentation, API reference, engineering blog, and 19 more developer resources.'
plans:
- name: Rest In Print Plans Pricing
  plan_count: 1
  slug: restinprint-studio-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Rest In Print Rate Limits
  slug: restinprint-studio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Rest In Print API Rules
  rule_count: 31
  severity_counts:
    error: 28
    hint: 0
    info: 2
    warn: 1
  slug: restinprint-studio-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 52.8
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rest In Print Authentication
  slug: restinprint-studio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rest In Print Domain Security
  slug: restinprint-studio-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: restinprint-studio-agent-memory
  slug: restinprint-studio-agent-memory
  url: https://artifacts.apis.io/restinprint-studio/skills/restinprint-studio-agent-memory.md
- name: restinprint-studio-hall-lookup
  slug: restinprint-studio-hall-lookup
  url: https://artifacts.apis.io/restinprint-studio/skills/restinprint-studio-hall-lookup.md
slug: restinprint-studio
tags:
- Company
- AI Agents
- Obituaries
- Agent Memory
- MCP
- A2A
- Retired Technology
- Free APIs
website: https://restinprint.studio/
---
