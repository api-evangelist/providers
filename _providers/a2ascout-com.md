---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 14.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remote Streamable HTTP MCP server with no account or key. Tools validate the agent card a live A2A agent serves and search the directory of agents whose cards passed validation; two further tools let '
  name: A2A Scout MCP Server
  slug: a2a-scout-mcp-server
- description: 'A2A Scout itself as an Agent2Agent agent: JSON-RPC 2.0 over HTTPS supporting SendMessage (A2A 1.0) and message/send (A2A 0.3). A text part of "validate <domain>", "submit <domain>" or "search <keyword'
  name: A2A Scout Agent
  slug: a2a-scout-agent
- description: Public JSON listing of every directory entry, curated and operator-submitted, with each agent name, description, agent card address, host, A2A layout, skill count, tags, organisation, kind and last-ch
  name: A2A Scout Directory API
  slug: a2a-scout-directory-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/a2ascout-com/rate-limits/a2ascout-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a2ascout-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/a2ascout-com/plans/a2ascout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a2ascout-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/a2ascout-com/conventions/a2ascout-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/a2ascout-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/a2ascout-com/conventions/a2ascout-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a2ascout-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/a2ascout-com/conformance/a2ascout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a2ascout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a2ascout-com/llms/a2ascout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a2ascout-com-llms.txt
- group: other
  href: https://artifacts.apis.io/a2ascout-com/a2a/a2ascout-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a2ascout-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/a2ascout-com/mcp/a2ascout-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a2ascout-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/a2ascout-com/hosts/a2ascout-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/a2ascout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/a2ascout-com/vendors/a2ascout-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/a2ascout-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/a2ascout-com/security/a2ascout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a2ascout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a2ascout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://a2ascout.com/llms.txt
created: '2026-12-23'
description: A2A Scout is a free validator and public directory for Agent2Agent (A2A) agent cards, operated by SLYD. It fetches the card an agent serves at /.well-known/agent-card.json (or the older /.well-known/agent.json), checks it against the A2A 0.3 and 1.0 layouts and reports every error and warning, and lists agents whose cards pass in a curated and operator-submitted directory. It is itself an A2A agent (JSON-RPC 2.0 at /a2a), runs a remote Streamable HTTP MCP server at /mcp, and publishes the directory as JSON; no account or API key is required.
image: https://a2ascout.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at a2ascout.com over streamable HTTP; 4 tools listed.
  name: A2A Scout MCP Server
  slug: a2ascout
modified: '2026-12-23'
name: A2A Scout
nav: Providers
network: true
overview: 'A2A Scout is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A2A, Agent Cards, Validation, and Agent Directory.


  A2A Scout''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: A2A Scout Plans Pricing
  plan_count: 1
  slug: a2ascout-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: A2A Scout Rate Limits
  slug: a2ascout-com-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.13
      facet: regulatory
      mean: 19.5
      score: 5.3
      weight: 0.15
    base: 17.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: A2A Scout Domain Security
  slug: a2ascout-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: a2ascout-com
tags:
- Company
- A2A
- Agent Cards
- Validation
- Agent Directory
- MCP
- AI Agents
- Discovery
website: https://a2ascout.com/
---
