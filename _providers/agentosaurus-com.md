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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote MCP server (streamable HTTP, stateless, JSON responses, no account) exposing Agentosaurus pricing and quotes, the Audit and policy gateway offers, GPU node builds, blog posts, the Amsterdam org
  name: Agentosaurus MCP Server
  slug: agentosaurus-mcp-server
- description: Agent2Agent JSON-RPC endpoint (message/send) that answers plain-language questions about Agentosaurus offers, prices, GPU nodes, orders, writing and volunteer shifts with no account; reading back your
  name: Agentosaurus A2A Agent
  slug: agentosaurus-a2a-agent
- description: 'Plain-text and JSON endpoints for autonomous buyers: the price sheet, itemised quotes by model size, GPU node builds, traction status, the blog index, and an order and signup endpoint that registers i'
  name: Agentosaurus Agent Endpoints
  slug: agentosaurus-agent-endpoints
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/agentosaurus-com/rate-limits/agentosaurus-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentosaurus-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentosaurus-com/plans/agentosaurus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentosaurus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentosaurus-com/conventions/agentosaurus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentosaurus-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentosaurus-com/security/agentosaurus-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentosaurus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentosaurus-com/authentication/agentosaurus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentosaurus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentosaurus-com/conformance/agentosaurus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentosaurus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentosaurus-com/llms/agentosaurus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentosaurus-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentosaurus-com/a2a/agentosaurus-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentosaurus-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentosaurus-com/mcp/agentosaurus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentosaurus-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentosaurus-com/well-known/agentosaurus-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentosaurus-com-security.txt
- group: agent
  href: https://artifacts.apis.io/agentosaurus-com/well-known/agentosaurus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentosaurus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentosaurus-com/hosts/agentosaurus-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentosaurus-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentosaurus-com/integrations/agentosaurus-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentosaurus-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentosaurus-com/vendors/agentosaurus-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentosaurus-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentosaurus-com/security/agentosaurus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentosaurus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentosaurus-com/security/agentosaurus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentosaurus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentosaurus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agentosaurus.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://agentosaurus.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wingie
- group: start
  title: ''
  type: Login
  url: https://agentosaurus.com/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentosaurus.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentosaurus.com/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentosaurus.com/sovereign/
- group: start
  title: ''
  type: GettingStarted
  url: https://agentosaurus.com/how-it-works/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentosaurus.com/privacy/request/
- group: other
  title: ''
  type: DataResidency
  url: https://agentosaurus.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://agentosaurus.com/privacy/
created: '2026-12-23'
description: Agentosaurus is an Amsterdam-based AI safety, sovereignty and security company that builds self-improving AI agents on a client's own problems. Engagements start with a fixed-scope Audit of what a client's agents change, continue with LOGOS retainers, and at the top sell the stages of a sovereign training run (curated training data, supervised pretraining, fine-tuning and evaluation). It also runs a policy gateway for Claude Code that enforces a written policy on every tool call with a human approvals queue. Its catalog, prices, blog, Amsterdam sustainability directory and volunteer events are published for autonomous agents as a no-account remote MCP server, an A2A agent, and plain-text and JSON endpoints under /agents/.
image: https://agentosaurus.com/static/agentosaurus/img/agentosaurus-practice-og.ad44dbf359b5.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentosaurus.com over streamable HTTP; 28 tools listed.
  name: Agentosaurus MCP Server
  slug: com-agentosaurus-agentosaurus
modified: '2026-12-23'
name: Agentosaurus
nav: Providers
network: true
overview: 'Agentosaurus is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, AI Safety, MCP, and A2A.


  Agentosaurus'' developer surface includes authentication, documentation, engineering blog, pricing, getting-started guide, and 23 more developer resources.'
plans:
- name: Agentosaurus Plans Pricing
  plan_count: 6
  slug: agentosaurus-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Agentosaurus Rate Limits
  slug: agentosaurus-com-rate-limits
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    base: 34.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 15
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 90.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agentosaurus Authentication
  slug: agentosaurus-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Agentosaurus Domain Security
  slug: agentosaurus-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Agentosaurus Vulnerability Disclosure
  slug: agentosaurus-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agentosaurus-com
tags:
- Company
- AI Agents
- AI Safety
- MCP
- A2A
- AI Governance
- Model Training
- Sustainability
website: https://agentosaurus.com/
---
