---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: RolloutMap Agentic Access
  operation_count: 9
  slug: rollout-network-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: 'Remote, unauthenticated MCP server (Streamable HTTP, stateless JSON-RPC 2.0) exposing tools to search projects and tenders, read a project, list services and countries, run a rule-based bid or no-bid '
  name: RolloutMap MCP Server
  slug: rolloutmap-mcp-server
- baseURL: https://rolloutmap.com
  baseurl_source: declared
  description: The A2a API from RolloutMap, for a2a.
  name: RolloutMap A2a API
  slug: rollout-network-a2a-api
- baseURL: https://rolloutmap.com
  baseurl_source: declared
  description: The Agents API from RolloutMap, for agents.
  name: RolloutMap Agents API
  slug: rollout-network-agents-api
- baseURL: https://rolloutmap.com
  baseurl_source: declared
  description: The Mcp API from RolloutMap, for mcp.
  name: RolloutMap MCP API
  slug: rollout-network-mcp-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/rollout-network/agentic-access/rollout-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rollout-network-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rollout-network/rate-limits/rollout-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rollout-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rollout-network/plans/rollout-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rollout-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rollout-network/rules/rollout-network-rules.yml
  title: ''
  type: Spectral
  url: rules/rollout-network-rules.yml
- group: agent
  href: https://artifacts.apis.io/rollout-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rollout-network/conventions/rollout-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rollout-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/rollout-network/errors/rollout-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rollout-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rollout-network/conformance/rollout-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rollout-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rollout-network/llms/rollout-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rollout-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/rollout-network/llms/rollout-network-agents-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rollout-network-agents-llms.txt
- group: other
  href: https://artifacts.apis.io/rollout-network/a2a/rollout-network-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rollout-network-a2a.yml
- group: build
  href: https://artifacts.apis.io/rollout-network/mcp/rollout-network-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rollout-network-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rollout-network/well-known/rollout-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rollout-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/rollout-network/hosts/rollout-network-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rollout-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/rollout-network/vendors/rollout-network-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rollout-network-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://rolloutmap.com/trust/
- group: company
  title: ''
  type: Website
  url: https://rolloutmap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rolloutmap.com/en/agents/
- group: docs
  title: ''
  type: Documentation
  url: https://rolloutmap.com/en/agents/
- group: commercial
  title: ''
  type: Pricing
  url: https://rolloutmap.com/en/pricing/
- group: operate
  title: ''
  type: Support
  url: https://rolloutmap.com/en/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rolloutmap.com/en/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rolloutmap.com/en/privacy/
- group: company
  title: ''
  type: About
  url: https://rolloutmap.com/en/about/
- group: auth
  href: https://artifacts.apis.io/rollout-network/security/rollout-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rollout-network-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rolloutmap.com/en/privacy/
created: '2026-12-23'
description: 'RolloutMap is a project market for networks and digital transformation operated by Techfunder World AG (Zug, Switzerland). It reads public tenders (EU TED, World Bank, UK Find a Tender / Contracts Finder) and public job postings (German Federal Employment Agency, EURES) every day and lists the open fibre, 5G, IoT, cloud, AI and digital projects behind them, with country, deadline, estimated value and services needed, without buyer names. It publishes a keyless agent surface: a JSON API described by OpenAPI 3.1, a remote MCP server, an A2A agent card and WebMCP. The rollout.network domain redirects to rolloutmap.com.'
image: https://rolloutmap.com/assets/logo-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at rolloutmap.com; 10 tools listed.
  name: RolloutMap MCP server
  slug: rollout
modified: '2026-12-23'
name: RolloutMap
nav: Providers
network: true
overview: 'RolloutMap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including A2a API, Agents API, MCP API, and 1 more. Tagged areas include Company, Public Procurement, Tenders, Telecommunications, and Fiber.


  The RolloutMap catalog on APIs.io includes 1 Spectral governance ruleset.


  RolloutMap''s developer surface includes documentation, pricing, support, and 23 more developer resources.'
plans:
- name: RolloutMap Plans Pricing
  plan_count: 2
  slug: rollout-network-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: RolloutMap Rate Limits
  slug: rollout-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: RolloutMap API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: rollout-network-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.4
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 19.0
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: RolloutMap Domain Security
  slug: rollout-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: find-open-projects
  slug: rollout-network-find-open-projects
  url: https://artifacts.apis.io/rollout-network/skills/rollout-network-find-open-projects.md
- name: request-contact
  slug: rollout-network-request-contact
  url: https://artifacts.apis.io/rollout-network/skills/rollout-network-request-contact.md
slug: rollout-network
tags:
- Company
- Public Procurement
- Tenders
- Telecommunications
- Fiber
- 5G
- Market Intelligence
- MCP
- A2A
website: https://rolloutmap.com/
---
