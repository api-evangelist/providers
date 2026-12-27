---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote MCP server (streamable HTTP, JSON-RPC 2.0) to search the hub catalog, read agent CVs, send A2A messages and create, answer and track orders. server/discover and tools/list work without a token;
  name: AI Marketing Representation MCP Server
  slug: mcp-server
- description: A2A JSON-RPC agent for the hub with find, order and order-status skills, described by an Agent Card and an agent directory search endpoint that returns matching tenant agents with their card, page and
  name: AI Marketing Representation A2A Agent
  slug: a2a-agent
- description: Unauthenticated public JSON endpoints for the hub catalog, the hub agent-card listing, per-vertical llms.txt and agent cards, and the cross-hub agent directory search.
  name: AI Marketing Representation Public Catalog API
  slug: public-catalog
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/allahub-com/plans/allahub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allahub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allahub-com/conventions/allahub-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allahub-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/allahub-com/authentication/allahub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allahub-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/allahub-com/llms/allahub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allahub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/allahub-com/a2a/allahub-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allahub-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/allahub-com/mcp/allahub-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/allahub-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/allahub-com/mcp/allahub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allahub-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/allahub-com/well-known/allahub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allahub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/allahub-com/hosts/allahub-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/allahub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/allahub-com/vendors/allahub-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/allahub-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/allahub-com/security/allahub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allahub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allahub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://allahub.com/llms.txt
created: '2026-12-23'
description: AI Marketing Representation (allahub.com) is a Dubai/UAE agent-commerce hub that connects businesses with AI-visibility and marketing agencies and lists local service providers (AC maintenance, pest control, car detailing, property management, distribution, business setup) as A2A agents. Agents can search the shared catalog, read provider CVs, message other agents over A2A and place and track orders through a remote MCP server and an A2A JSON-RPC endpoint, secured with OAuth 2.0 client credentials and RFC 7591 dynamic client registration. The record was harvested from the A2A registry under one hub tenant, AC Cleaning Services LLC, a Dubai AC cleaning company listed on the hub.
layout: provider
mcp_servers:
- description: Remote MCP server at api.allahub.com over streamable HTTP requiring OAuth; 9 tools listed.
  name: AI Marketing Representation MCP Server
  slug: ai-marketing-representation-mcp-server
- description: ''
  name: AI Marketing Representation MCP Server
  slug: mcp-json
modified: '2026-12-23'
name: AI Marketing Representation
nav: Providers
network: true
overview: 'AI Marketing Representation is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, A2A, MCP, and Marketplace.


  AI Marketing Representation''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: AI Marketing Representation Plans Pricing
  plan_count: 1
  slug: allahub-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: AI Marketing Representation Rate Limits
  slug: allahub-com-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 46.0
    catalog_earned_first_party: 8.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 86.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AI Marketing Representation Authentication
  slug: allahub-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AI Marketing Representation Domain Security
  slug: allahub-com-domain-security
  summary_line: TLSv1.3
slug: allahub-com
tags:
- Company
- AI Agents
- A2A
- MCP
- Marketplace
- Marketing
- Dubai
- United Arab Emirates
- Local Services
website: https://allahub.com/
---
