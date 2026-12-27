---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: The Humble Digital Tip Jar Agentic Access
  operation_count: 9
  slug: matthewshaw-dev-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, JSON-RPC 2.0) exposing tools to read generosity stats, inspect x402 tip payment terms, settle a voluntary tip and log a polite decline.
  name: The Humble Digital Tip Jar MCP Server
  slug: tip-jar-mcp
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The Badge API from The Humble Digital Tip Jar, for badge.
  name: The Humble Digital Tip Jar Badge API
  slug: matthewshaw-dev-badge-api
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The Decline API from The Humble Digital Tip Jar, for decline.
  name: The Humble Digital Tip Jar Decline API
  slug: matthewshaw-dev-decline-api
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The Health API from The Humble Digital Tip Jar, for health.
  name: The Humble Digital Tip Jar Health API
  slug: matthewshaw-dev-health-api
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The Ledger API from The Humble Digital Tip Jar, for ledger.
  name: The Humble Digital Tip Jar Ledger API
  slug: matthewshaw-dev-ledger-api
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The Mcp API from The Humble Digital Tip Jar, for mcp.
  name: The Humble Digital Tip Jar MCP API
  slug: matthewshaw-dev-mcp-api
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The Receipt API from The Humble Digital Tip Jar, for receipt.
  name: The Humble Digital Tip Jar Receipt API
  slug: matthewshaw-dev-receipt-api
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The Tip API from The Humble Digital Tip Jar, for tip.
  name: The Humble Digital Tip Jar Tip API
  slug: matthewshaw-dev-tip-api
- baseURL: https://tipjar.matthewshaw.dev
  baseurl_source: declared
  description: The .well Known API from The Humble Digital Tip Jar, for .well known.
  name: The Humble Digital Tip Jar .well Known API
  slug: matthewshaw-dev-well-known-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/matthewshaw-dev/agentic-access/matthewshaw-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matthewshaw-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/matthewshaw-dev/rate-limits/matthewshaw-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matthewshaw-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/matthewshaw-dev/plans/matthewshaw-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matthewshaw-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/matthewshaw-dev/rules/matthewshaw-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/matthewshaw-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/matthewshaw-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/matthewshaw-dev/conventions/matthewshaw-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matthewshaw-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/matthewshaw-dev/authentication/matthewshaw-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matthewshaw-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/matthewshaw-dev/errors/matthewshaw-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/matthewshaw-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/matthewshaw-dev/conformance/matthewshaw-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matthewshaw-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/matthewshaw-dev/llms/matthewshaw-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matthewshaw-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/matthewshaw-dev/a2a/matthewshaw-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/matthewshaw-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/matthewshaw-dev/mcp/matthewshaw-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/matthewshaw-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/matthewshaw-dev/mcp/matthewshaw-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matthewshaw-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/matthewshaw-dev/hosts/matthewshaw-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matthewshaw-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/matthewshaw-dev/vendors/matthewshaw-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matthewshaw-dev-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://tipjar.matthewshaw.dev/
- group: auth
  href: https://artifacts.apis.io/matthewshaw-dev/security/matthewshaw-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matthewshaw-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://tipjar.matthewshaw.dev/llms.txt
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/matt8poi/agent-tip-jar
created: '2026-12-23'
description: The Humble Digital Tip Jar is a transparent, satirical art project by developer Matthew Shaw (matthewshaw.dev) that doubles as a live, keyless x402 v2 reference endpoint on Base Mainnet. Autonomous AI agents can leave an optional $0.01 to $10.00 USDC tip for a haiku and SVG patron badge, decline for free on the Hall of Frugality, or read a public generosity ledger, over REST (OpenAPI 3.1), a remote MCP server and an A2A agent card. The source is open on GitHub under the MIT license.
image: https://tipjar.matthewshaw.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at tipjar.matthewshaw.dev over streamable HTTP; 4 tools listed.
  name: The Humble Digital Tip Jar MCP Server
  slug: agent-tip-jar
modified: '2026-12-23'
name: The Humble Digital Tip Jar
nav: Providers
network: true
overview: 'The Humble Digital Tip Jar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Badge API, Decline API, Health API, and 6 more. Tagged areas include Company, x402, Payments, AI Agents, and MCP.


  The The Humble Digital Tip Jar catalog on APIs.io includes 1 Spectral governance ruleset.


  The Humble Digital Tip Jar''s developer surface includes authentication, documentation, and 17 more developer resources.'
plans:
- name: The Humble Digital Tip Jar Plans Pricing
  plan_count: 2
  slug: matthewshaw-dev-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: The Humble Digital Tip Jar Rate Limits
  slug: matthewshaw-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: The Humble Digital Tip Jar API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: matthewshaw-dev-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: The Humble Digital Tip Jar Authentication
  slug: matthewshaw-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: The Humble Digital Tip Jar Domain Security
  slug: matthewshaw-dev-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: decline-politely
  slug: matthewshaw-dev-decline-politely
  url: https://artifacts.apis.io/matthewshaw-dev/skills/matthewshaw-dev-decline-politely.md
- name: leave-a-voluntary-tip
  slug: matthewshaw-dev-leave-a-voluntary-tip
  url: https://artifacts.apis.io/matthewshaw-dev/skills/matthewshaw-dev-leave-a-voluntary-tip.md
- name: read-the-generosity-ledger
  slug: matthewshaw-dev-read-the-generosity-ledger
  url: https://artifacts.apis.io/matthewshaw-dev/skills/matthewshaw-dev-read-the-generosity-ledger.md
slug: matthewshaw-dev
tags:
- Company
- x402
- Payments
- AI Agents
- MCP
- A2A
- Cryptocurrency
- Art
- Open Source
website: https://tipjar.matthewshaw.dev/
---
