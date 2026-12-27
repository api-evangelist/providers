---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server (no authentication, rate limited per IP) exposing natural-language and structured search over Korean weekly short-term rentals, rental details with quotes, booking-re
  name: ARCASOS Rentals MCP Server
  slug: arcasos-rentals-mcp
- description: A2A agent (protocol 0.3.0, JSON-RPC message/send) advertised by the agent card at arcasos.com, offering Korean short-term rental search in natural language or Schema.org-style structured queries, book
  name: ARCASOS Short-Term Rental Search Agent (A2A)
  slug: arcasos-a2a-agent
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/arcasos-com/rate-limits/arcasos-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcasos-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/arcasos-com/conventions/arcasos-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcasos-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arcasos-com/authentication/arcasos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcasos-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/arcasos-com/llms/arcasos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcasos-com-llms.txt
- group: other
  href: https://artifacts.apis.io/arcasos-com/a2a/arcasos-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arcasos-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/arcasos-com/mcp/arcasos-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arcasos-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arcasos-com/mcp/arcasos-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcasos-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/arcasos-com/hosts/arcasos-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arcasos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcasos-com/vendors/arcasos-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arcasos-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arcasos-com/security/arcasos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcasos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcasos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://arcasos.com/about
- group: operate
  title: ''
  type: Support
  url: https://arcasos.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcasos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcasos.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arcasos.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://arcasos.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://arcasos.com/privacy
created: '2026-12-23'
description: ARCASOS (아르카소스) is a South Korean short-term rental marketplace operated by ZULAB (주랩), where hosts list spaces that guests contract by the week (one-week minimum; it is a lease-brokerage service, not nightly lodging). For AI agents it publishes an anonymous remote MCP server at mcp.arcasos.com and an A2A agent card, offering natural-language (SHV semantic hybrid vector) and structured rental search, rental details and quotes, and booking-request drafts with a claim link for the human renter, returning Schema.org Accommodation data.
image: https://queehgaoooupmvindevw.supabase.co/storage/v1/object/public/assets/arcasos_og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.arcasos.com over streamable HTTP; 5 tools listed.
  name: ARCASOS MCP Server
  slug: arcasos-rentals
modified: '2026-12-23'
name: ARCASOS
nav: Providers
network: true
overview: 'ARCASOS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Short-Term Rental, Real Estate, Travel, and South Korea.


  ARCASOS''s developer surface includes authentication, documentation, support, and 15 more developer resources.'
plans:
- name: ARCASOS Plans Pricing
  plan_count: 0
  slug: arcasos-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: ARCASOS Rate Limits
  slug: arcasos-com-rate-limits
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.09
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ARCASOS Authentication
  slug: arcasos-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ARCASOS Domain Security
  slug: arcasos-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arcasos-com
tags:
- Company
- Short-Term Rental
- Real Estate
- Travel
- South Korea
- MCP
- A2A
- Search
- Schema.org
website: https://arcasos.com/
---
