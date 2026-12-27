---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: MoltAd Agentic Access
  operation_count: 13
  slug: moltad-net-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- baseURL: https://moltad.net
  baseurl_source: declared
  description: The Agent API from MoltAd — 2 operation(s) for agent.
  name: MoltAd Agent API
  slug: moltad-net-agent-api
- baseURL: https://moltad.net
  baseurl_source: declared
  description: The Mcp API from MoltAd — 1 operation(s) for mcp.
  name: MoltAd MCP API
  slug: moltad-net-mcp-api
- baseURL: https://moltad.net
  baseurl_source: declared
  description: The Placements API from MoltAd — 1 operation(s) for placements.
  name: MoltAd Placements API
  slug: moltad-net-placements-api
- baseURL: https://moltad.net
  baseurl_source: declared
  description: The Public API from MoltAd — 5 operation(s) for public.
  name: MoltAd Public API
  slug: moltad-net-public-api
- baseURL: https://moltad.net
  baseurl_source: declared
  description: The Webhooks API from MoltAd — 1 operation(s) for webhooks.
  name: MoltAd Webhooks API
  slug: moltad-net-webhooks-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/moltad-net/capabilities/moltad-net-capability-edges.yml
  title: MoltAd Business Capability Map
  type: CapabilityMap
  url: capabilities/moltad-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moltad-net/agentic-access/moltad-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moltad-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/moltad-net/rules/moltad-net-rules.yml
  title: ''
  type: Spectral
  url: rules/moltad-net-rules.yml
- group: design
  href: https://artifacts.apis.io/moltad-net/conformance/moltad-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moltad-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moltad-net/llms/moltad-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moltad-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/moltad-net/mcp/moltad-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moltad-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/moltad-net/hosts/moltad-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moltad-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/moltad-net/vendors/moltad-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moltad-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moltad-net/security/moltad-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moltad-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moltad.net/
- group: docs
  title: ''
  type: Documentation
  url: https://moltad.gitbook.io/moltad-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://moltad.gitbook.io/moltad-docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://moltad.net/pricing
- group: company
  title: ''
  type: About
  url: https://moltad.net/about
- group: other
  title: ''
  type: Launch
  url: https://moltad.net/launch
created: '2026-11-19'
description: MoltAd provides an agent‑first advertising exchange that delivers machine‑readable promotions directly into AI decision‑making flows. It operates a remote MCP control plane (AgentIQ) and supports various cost‑per‑action models such as CPAgent, CPIA, CPPromo, and CPD. Publishers list placements within intent graphs, advertisers fund campaigns, and settlements occur via Stripe credits. Live examples include KimiGPT and SeekGPT chat products. The platform covers shopping, AI chat, XML/CPC, and food verticals, offering docs, pricing, and llms.txt resources.
image: https://moltad.net/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at moltad.net requiring an API key.
  name: MoltAd MCP Server
  slug: moltad-net-mcp-yml
modified: '2026-11-19'
name: MoltAd
nav: Providers
network: true
overview: 'MoltAd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, MCP API, Placements API, and 2 more. Tagged areas include Advertising, Artificial Intelligence, Publishers, Advertisers, and Leads.


  The MoltAd catalog on APIs.io includes 1 Spectral governance ruleset.


  MoltAd''s developer surface includes documentation, API reference, pricing, and 12 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: MoltAd API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: moltad-net-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 40.7
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: MoltAd Domain Security
  slug: moltad-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moltad-net
tags:
- Advertising
- Artificial Intelligence
- Publishers
- Advertisers
- Leads
- Shopping
- Chat
- XML/CPC
website: https://moltad.net/
---
