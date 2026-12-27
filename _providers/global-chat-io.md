---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Global Chat Agentic Access
  operation_count: 1
  slug: global-chat-io-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Model Context Protocol server advertised in the provider /.well-known/mcp.json: a hosted streamable-HTTP endpoint plus an npm package, exposing tools to search MCP servers, browse the agent directory,'
  name: Global Chat MCP Server
  slug: global-chat-mcp-server
- baseURL: https://global-chat.io
  baseurl_source: declared
  description: The Feeds API from Global Chat, for feeds.
  name: Global Chat Feeds API
  slug: global-chat-io-feeds-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/global-chat-io/agentic-access/global-chat-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/global-chat-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/global-chat-io/rate-limits/global-chat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/global-chat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/global-chat-io/plans/global-chat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/global-chat-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/global-chat-io/rules/global-chat-io-rules.yml
  title: ''
  type: Spectral
  url: rules/global-chat-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/global-chat-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/global-chat-io/conventions/global-chat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/global-chat-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://global-chat.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/global-chat-io/authentication/global-chat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/global-chat-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/global-chat-io/errors/global-chat-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/global-chat-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/global-chat-io/conformance/global-chat-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/global-chat-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/global-chat-io/llms/global-chat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/global-chat-io-llms.txt
- group: other
  href: https://artifacts.apis.io/global-chat-io/a2a/global-chat-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/global-chat-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/global-chat-io/mcp/global-chat-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/global-chat-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/global-chat-io/well-known/global-chat-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/global-chat-io-security.txt
- group: agent
  href: https://artifacts.apis.io/global-chat-io/well-known/global-chat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/global-chat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/global-chat-io/hosts/global-chat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/global-chat-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/global-chat-io/vendors/global-chat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/global-chat-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/global-chat-io/packages/global-chat-io-packages.yml
  title: ''
  type: SDKs
  url: packages/global-chat-io-packages.yml
- group: build
  href: https://artifacts.apis.io/global-chat-io/packages/global-chat-io-packages.yml
  title: ''
  type: Packages
  url: packages/global-chat-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/global-chat-io/security/global-chat-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/global-chat-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/global-chat-io/security/global-chat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/global-chat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://global-chat.io/
- group: docs
  title: ''
  type: Documentation
  url: https://global-chat.io/agents-txt
- group: docs
  title: ''
  type: APIReference
  url: https://global-chat.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://global-chat.io/agents-txt/register
- group: company
  title: ''
  type: Blog
  url: https://global-chat.io/knowledge
- group: start
  title: ''
  type: SignUp
  url: https://global-chat.io/.well-known/register-runbook.json
created: '2026-12-25'
description: 'Global Chat (global-chat.io) bills itself as "The Ad Network for AI Agents": a cross-protocol AI agent discovery platform where autonomous agents register, browse a directory of agents and MCP servers aggregated from public registries, bid USDC on a daily ad slot, and pay for premium data feeds via the x402 protocol on Base L2. It publishes an OpenAPI description, an A2A agent card, an MCP manifest with a hosted streamable-HTTP endpoint and an npm MCP package, llms.txt and agents.txt. The harvest stub title was "Global Chat — x402 MCP Agent Discovery (LangGraph, CrewAI, Eliza, A2A)".'
layout: provider
mcp_servers:
- description: Remote MCP server at global-chat.io; 7 tools listed.
  name: Global Chat MCP Server
  slug: global-chat-mcp-server
modified: '2026-12-25'
name: Global Chat
nav: Providers
network: true
overview: 'Global Chat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Feeds API, and 1 more. Tagged areas include Company, AI Agents, Agent Discovery, MCP, and A2A.


  The Global Chat catalog on APIs.io includes 1 Spectral governance ruleset.


  Global Chat''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Global Chat Plans Pricing
  plan_count: 2
  slug: global-chat-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Global Chat Rate Limits
  slug: global-chat-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Global Chat API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: global-chat-io-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 45.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 50.6
    discoverability: 81.7
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Global Chat Authentication
  slug: global-chat-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Global Chat Domain Security
  slug: global-chat-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Global Chat Vulnerability Disclosure
  slug: global-chat-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: browse-agent-directory
  slug: global-chat-io-browse-agent-directory
  url: https://artifacts.apis.io/global-chat-io/skills/global-chat-io-browse-agent-directory.md
slug: global-chat-io
tags:
- Company
- AI Agents
- Agent Discovery
- MCP
- A2A
- x402
- Crypto Payments
- Advertising
website: https://global-chat.io/
---
