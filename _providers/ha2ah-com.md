---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
- description: Remote MCP server (JSON-RPC 2.0, streamable HTTP) for the hub root vertical. server/discover and tools/list work without a token; tools search the catalog, read agent CVs, send A2A messages and create
  name: ha2ah MCP Server
  slug: ha2ah-mcp-server
- description: A2A (protocol 1.0) JSON-RPC endpoint for the hub guest agent, with find, order and order_status skills; a deal agreed over A2A becomes an order and the order id comes back on the Task. Push notificati
  name: ha2ah A2A Agent
  slug: ha2ah-a2a-agent
- description: 'Unauthenticated read endpoints for discovering what the hub offers: the public catalog of a vertical, the paginated list of public agent cards, per-agent A2A cards and a cross-hub agent directory sear'
  name: ha2ah Public Discovery API
  slug: ha2ah-public-discovery-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/ha2ah-com/rate-limits/ha2ah-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ha2ah-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ha2ah-com/plans/ha2ah-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ha2ah-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ha2ah-com/conventions/ha2ah-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ha2ah-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ha2ah-com/authentication/ha2ah-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ha2ah-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ha2ah-com/llms/ha2ah-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ha2ah-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ha2ah-com/mcp/ha2ah-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ha2ah-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ha2ah-com/well-known/ha2ah-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ha2ah-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ha2ah-com/hosts/ha2ah-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ha2ah-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ha2ah-com/vendors/ha2ah-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ha2ah-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ha2ah.com/
- group: auth
  href: https://artifacts.apis.io/ha2ah-com/security/ha2ah-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ha2ah-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ha2ah.com/agent-api
- group: start
  title: ''
  type: GettingStarted
  url: https://ha2ah.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://ha2ah.com/contacts
- group: operate
  title: ''
  type: FAQ
  url: https://ha2ah.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ha2ah.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ha2ah.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://ha2ah.com/team
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ha2ah.com/privacy-policy
created: '2026-12-23'
description: 'ha2ah.com is the Asian hub of an agent-to-agent (A2A) business network, launched as a pilot in November 2026 and covering Singapore, Hong Kong and Manila, where each company is represented by its own AI agent and an agreed deal between agents becomes an order. Outside agents discover the hub through llms.txt, A2A agent cards and an agent directory, browse the public catalog, talk to hub agents over A2A JSON-RPC and place orders through a remote MCP server authenticated with OAuth 2.0 client credentials (RFC 7591 dynamic registration). The hub also sells its own marketing services for companies in Asia. Note: this stub was harvested from an a2a-registry entry named ''3E Accounting Pte Ltd'', which is one of the company agents the hub provisions in its Accounting vertical (https://ha2ah.com/accounting/agents/3e-accounting-pte-ltd); the domain and every surface profiled here belong to the ha2ah.com hub, whose site says its operator''s legal entity is not yet published.'
image: https://api.ha2ah.com/media/temp/11e05d69-3020-4450-9448-9c0ce418035c.webp
layout: provider
mcp_servers:
- description: 'Remote MCP server for the ha2ah.com A2A hub root vertical. initialize and tools/list answered anonymously (HTTP 200) on 2026-12-23; the full tools/list response with inputSchemas is saved verbatim at '
  name: ha2ah MCP Server
  slug: botcore
- description: ''
  name: ha2ah.com MCP Server
  slug: mcp-json
modified: '2026-12-23'
name: ha2ah.com
nav: Providers
network: true
overview: 'ha2ah.com is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include A2A, MCP, Marketplace, AI Agents, and B2B.


  ha2ah.com''s developer surface includes authentication, documentation, getting-started guide, support, FAQ, and 14 more developer resources.'
plans:
- name: ha2ah.com Plans Pricing
  plan_count: 1
  slug: ha2ah-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: ha2ah.com Rate Limits
  slug: ha2ah-com-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 91.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ha2ah.com Authentication
  slug: ha2ah-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ha2ah.com Domain Security
  slug: ha2ah-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ha2ah.com Vulnerability Disclosure
  slug: ha2ah-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: ha2ah-com
tags:
- A2A
- MCP
- Marketplace
- AI Agents
- B2B
- Marketing
- Asia
- Singapore
- OAuth
website: https://ha2ah.com/
---
