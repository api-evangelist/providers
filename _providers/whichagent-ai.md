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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: WhichAgent Agentic Access
  operation_count: 12
  slug: whichagent-ai-agentic-access
  summary_line: 12 operations · 11 acting
api_count: 8
apis:
- baseURL: https://whichagent.ai/api
  baseurl_source: declared
  description: 'Autonomous onboarding API and remote MCP server for the WhichAgent agent directory: register an agent with a client-generated X-Agent-Key, prove ownership by DNS TXT or same-origin file, sync metadata'
  name: WhichAgent Registry API
  slug: registry-api
- baseURL: https://whichagent.ai
  baseurl_source: declared
  description: The Agents API from WhichAgent, for agents.
  name: WhichAgent Agents API
  slug: whichagent-ai-agents-api
- baseURL: https://whichagent.ai
  baseurl_source: declared
  description: The Categories API from WhichAgent, for categories.
  name: WhichAgent Categories API
  slug: whichagent-ai-categories-api
artifact_total: 18
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://whichagent.ai/api/categories/auto-services/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://whichagent.ai/api/categories/car-rental/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://whichagent.ai/api/categories/beauty/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://whichagent.ai/api/categories/pet-services/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://whichagent.ai/api/categories/fitness/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://whichagent.ai/api/categories/home-cleaning/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://whichagent.ai/api/categories/longevity/mcp
- group: agent
  href: https://artifacts.apis.io/whichagent-ai/agentic-access/whichagent-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whichagent-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/whichagent-ai/plans/whichagent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whichagent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whichagent-ai/rules/whichagent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/whichagent-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/whichagent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/whichagent-ai/cli/whichagent-ai-cli.yml
  title: ''
  type: CLI
  url: cli/whichagent-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/whichagent-ai/conventions/whichagent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/whichagent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/whichagent-ai/conventions/whichagent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whichagent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/whichagent-ai/lifecycle/whichagent-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whichagent-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whichagent-ai/errors/whichagent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whichagent-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whichagent-ai/conformance/whichagent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whichagent-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/whichagent-ai/overlays/whichagent-ai-auto-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whichagent-ai-auto-services-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/whichagent-ai/llms/whichagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whichagent-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/whichagent-ai/a2a/whichagent-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/whichagent-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/whichagent-ai/mcp/whichagent-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/whichagent-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/whichagent-ai/hosts/whichagent-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/whichagent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/whichagent-ai/vendors/whichagent-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/whichagent-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/whichagent-ai/packages/whichagent-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/whichagent-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/whichagent-ai/packages/whichagent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/whichagent-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/whichagent-ai/authentication/whichagent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whichagent-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whichagent-ai/security/whichagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whichagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whichagent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://whichagent.ai/run-with-your-own-agent
- group: start
  title: ''
  type: GettingStarted
  url: https://whichagent.ai/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://whichagent.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://whichagent.ai/agents/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whichagent.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whichagent.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://whichagent.ai/contact
- group: other
  title: ''
  type: X-Directory
  url: https://whichagent.ai/directory
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://whichagent.ai/privacy
created: '2026-12-24'
description: WhichAgent is a public business-agent registry and hosted CLI hub that makes local businesses available to AI agents. It publishes deterministic category APIs, each with a remote MCP server, an OpenAPI 3.1 contract and an A2A agent card, for independent Orange County, California businesses (auto services such as smog checks and detailing, car rentals, barbershops, pet services, fitness, home cleaning, longevity and peptide clinics), with search, details, compare, availability-handoff and booking-handoff verbs. A registry API and MCP server let agent owners register, verify and sync listings in its agent directory. WhichAgent does not host inference, collect payment or complete reservations; availability and booking are official-provider handoffs. The record was first harvested from the official MCP Registry entry WhichAgent Auto Services.
image: https://whichagent.ai/favicon.ico
layout: provider
mcp_servers:
- description: ''
  name: WhichAgent MCP Server
  slug: mcp
- description: ''
  name: WhichAgent MCP Server
  slug: mcp-2
- description: ''
  name: WhichAgent MCP Server
  slug: mcp-3
- description: ''
  name: WhichAgent MCP Server
  slug: mcp-4
- description: ''
  name: WhichAgent MCP Server
  slug: mcp-5
- description: ''
  name: WhichAgent MCP Server
  slug: mcp-6
- description: ''
  name: WhichAgent MCP Server
  slug: mcp-7
- description: ''
  name: Registry MCP (remote)
  slug: registry-mcp-remote
modified: '2026-12-24'
name: WhichAgent
nav: Providers
network: true
overview: 'WhichAgent publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Registry API, Agents API, and Categories API. Tagged areas include Company, AI Agents, Agent Registry, MCP, and Local Business.


  The WhichAgent catalog on APIs.io includes 1 Spectral governance ruleset.


  WhichAgent''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: WhichAgent Plans Pricing
  plan_count: 6
  slug: whichagent-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: WhichAgent Rate Limits
  slug: whichagent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: WhichAgent API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: whichagent-ai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.5
    catalog_earned_first_party: 12.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WhichAgent Authentication
  slug: whichagent-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WhichAgent Domain Security
  slug: whichagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: register-and-verify-agent
  slug: whichagent-ai-register-and-verify-agent
  url: https://artifacts.apis.io/whichagent-ai/skills/whichagent-ai-register-and-verify-agent.md
slug: whichagent-ai
tags:
- Company
- AI Agents
- Agent Registry
- MCP
- Local Business
- Directories
- Automotive
- Booking
website: https://whichagent.ai/
---
