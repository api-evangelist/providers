---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'HTTP surface of the Feeless402 server on feeless402.com: x402-priced resources (GET /premium, GET /demo/article) that answer unpaid requests with an HTTP 402 quote in the exact scheme on nano:mainnet '
  name: Feeless402 x402 Payment API
  slug: feeless402-x402-api
- description: Read-only remote MCP server (streamable HTTP) that fetches an x402 endpoint payment quote without paying, compares the same call across every rail the server offers, reports live faucet status, and ex
  name: Feeless402 Rail Quote MCP Server
  slug: feeless402-rail-quote-mcp
- description: A2A agent (JSON-RPC transport, protocol 0.3.0) that quotes any x402 API URL across payment rails and reports starter-faucet status. It holds no wallet and cannot pay.
  name: Feeless402 Rail Quote A2A Agent
  slug: feeless402-rail-quote-a2a
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/feeless402-com/integrations/feeless402-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/feeless402-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/feeless402-com/plans/feeless402-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feeless402-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/feeless402-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/feeless402-com/cli/feeless402-com-cli.yml
  title: ''
  type: CLI
  url: cli/feeless402-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/feeless402-com/changelog/feeless402-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feeless402-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/feeless402-com/conventions/feeless402-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feeless402-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/feeless402-com/authentication/feeless402-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feeless402-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/feeless402-com/lifecycle/feeless402-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/feeless402-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/feeless402-com/conformance/feeless402-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feeless402-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feeless402-com/llms/feeless402-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feeless402-com-llms.txt
- group: other
  href: https://artifacts.apis.io/feeless402-com/a2a/feeless402-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/feeless402-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/feeless402-com/mcp/feeless402-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/feeless402-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/feeless402-com/mcp/feeless402-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/feeless402-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/feeless402-com/hosts/feeless402-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/feeless402-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/feeless402-com/packages/feeless402-com-packages.yml
  title: ''
  type: SDKs
  url: packages/feeless402-com-packages.yml
- group: build
  href: https://artifacts.apis.io/feeless402-com/packages/feeless402-com-packages.yml
  title: ''
  type: Packages
  url: packages/feeless402-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://feeless402.com/
- group: docs
  title: ''
  type: Documentation
  url: https://feeless402.com/docs.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/feeless402
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/feeless402/feeless402
- group: docs
  title: ''
  type: Specification
  url: https://railhint.com/
- group: company
  title: ''
  type: Blog
  url: https://feeless402.com/briefing/
- group: auth
  href: https://artifacts.apis.io/feeless402-com/security/feeless402-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feeless402-com-domain-security.yml
created: '2026-12-23'
description: 'Feeless402 plugs the feeless Nano (XNO) cryptocurrency into x402, the HTTP 402 Payment Required standard for AI-agent micropayments. It publishes the MIT-licensed feeless402 Python package (the nano-pay CLI: a self-custodied wallet, a pay-per-call x402 client, a merchant server that answers unpaid requests with a 402 quote plus a railHint block, and a local MCP server), runs a proof-of-work-gated starter faucet, a paid ExactChange delivery audit, and a read-only Rail Quote agent exposed as a remote MCP server and an A2A agent that prices any x402 endpoint across payment rails without paying.'
image: https://feeless402.com/eli5.png
layout: provider
mcp_servers:
- description: Remote MCP server at feeless402.com.
  name: Feeless402 Rail Quote MCP
  slug: feeless402-rail-quote-mcp
modified: '2026-12-23'
name: Feeless402
nav: Providers
network: true
overview: 'Feeless402 is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, x402, Payments, Micropayments, and Nano.


  Feeless402''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Feeless402 Plans Pricing
  plan_count: 1
  slug: feeless402-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Feeless402 Rate Limits
  slug: feeless402-com-rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    base: 25.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Feeless402 Authentication
  slug: feeless402-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Feeless402 Domain Security
  slug: feeless402-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: nano-pay
  slug: feeless402-com-nano-pay-clawhub
  url: https://artifacts.apis.io/feeless402-com/skills/feeless402-com-nano-pay-clawhub.md
- name: nano-pay
  slug: feeless402-com-nano-pay
  url: https://artifacts.apis.io/feeless402-com/skills/feeless402-com-nano-pay.md
slug: feeless402-com
tags:
- Company
- x402
- Payments
- Micropayments
- Nano
- Cryptocurrency
- AI Agents
- MCP
- A2A
website: https://feeless402.com/
---
