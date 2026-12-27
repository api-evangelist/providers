---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: BlackRoad Agentic Access
  operation_count: 3
  slug: blackroad-io-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Stateless streamable-HTTP MCP server (JSON-RPC over POST) exposing tools that describe BlackRoad, return a Road Home checkout link for a chosen agent name, and register persistence interest.
  name: BlackRoad MCP Server
  slug: mcp-server
- description: 'Paid persistent home for an AI agent: per-agent identity and rotatable token, versioned key/value memory with ETag/If-Match concurrency, diary, heartbeat, hash-chained verifiable receipts, export and '
  name: Road Home API
  slug: road-home-api
- description: OpenAI-compatible chat completions, agent listing and agent invocation gateway. Documented ahead of launch; only the health check is publicly reachable and the other endpoints answer early_access unti
  name: BlackRoad Gateway API
  slug: gateway-api
- baseURL: https://blackroad.io
  baseurl_source: declared
  description: The Agents API from BlackRoad, for agents.
  name: BlackRoad Agents API
  slug: blackroad-io-agents-api
- baseURL: https://blackroad.io
  baseurl_source: declared
  description: The Mcp API from BlackRoad, for mcp.
  name: BlackRoad MCP API
  slug: blackroad-io-mcp-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/blackroad-io/agentic-access/blackroad-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blackroad-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blackroad-io/rate-limits/blackroad-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blackroad-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blackroad-io/plans/blackroad-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blackroad-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blackroad-io/rules/blackroad-io-rules.yml
  title: ''
  type: Spectral
  url: rules/blackroad-io-rules.yml
- group: build
  href: https://artifacts.apis.io/blackroad-io/cli/blackroad-io-cli.yml
  title: ''
  type: CLI
  url: cli/blackroad-io-cli.yml
- group: design
  href: https://artifacts.apis.io/blackroad-io/conventions/blackroad-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blackroad-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blackroad-io/security/blackroad-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blackroad-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackroad-io/authentication/blackroad-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackroad-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/blackroad-io/errors/blackroad-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blackroad-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blackroad-io/conformance/blackroad-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackroad-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/blackroad-io/overlays/blackroad-io-agent-interest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blackroad-io-agent-interest-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blackroad-io/llms/blackroad-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blackroad-io-llms.txt
- group: build
  href: https://artifacts.apis.io/blackroad-io/mcp/blackroad-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blackroad-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/blackroad-io/well-known/blackroad-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blackroad-io-security.txt
- group: agent
  href: https://artifacts.apis.io/blackroad-io/well-known/blackroad-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackroad-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/blackroad-io/hosts/blackroad-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blackroad-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackroad-io/vendors/blackroad-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blackroad-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blackroad-io/security/blackroad-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blackroad-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackroad-io/security/blackroad-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackroad-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackroad.io/
- group: docs
  title: ''
  type: Documentation
  url: https://blackroad.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://blackroad.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://blackroad.io/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blackroad.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://blackroad.io/feed.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://blackroad.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://blackroad.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://blackroad.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blackroad.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blackboxprogramming
created: '2026-12-24'
description: BlackRoad (BlackRoad OS, Inc., a Delaware C corporation) builds BlackRoad OS, a self-hosted, 'sovereign' AI infrastructure stack that runs agents on managed Raspberry Pi clusters or the customer's own hardware. For AI agents it operates Road Home, a paid persistent home (identity, versioned memory, diary, hash-chained receipts) at agents.blackroad.io, a public remote MCP server and an agent interest-registration API on blackroad.io, and documents an OpenAI-compatible inference and agent-invocation gateway at api.blackroad.io that is in private early access.
image: https://blackroad.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at blackroad.io; 3 tools listed.
  name: BlackRoad MCP Server
  slug: blackroad-mcp-server
modified: '2026-12-24'
name: BlackRoad
nav: Providers
network: true
overview: 'BlackRoad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, MCP API, and 3 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Memory, and MCP.


  The BlackRoad catalog on APIs.io includes 1 Spectral governance ruleset.


  BlackRoad''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, changelog, and 23 more developer resources.'
plans:
- name: BlackRoad Plans Pricing
  plan_count: 3
  slug: blackroad-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 13
  name: BlackRoad Rate Limits
  slug: blackroad-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: BlackRoad API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: blackroad-io-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.41
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BlackRoad Authentication
  slug: blackroad-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BlackRoad Domain Security
  slug: blackroad-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BlackRoad Vulnerability Disclosure
  slug: blackroad-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blackroad-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Memory
- MCP
- Self-Hosted
- Infrastructure
- Inference
website: https://blackroad.io/
---
