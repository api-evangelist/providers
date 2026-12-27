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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP JSON-RPC endpoint providing tool list and other MCP functions.
  name: Safe MCP MCP API
  slug: safe-mcp-mcp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/safe-mcp-com/mcp/safe-mcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/safe-mcp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/safe-mcp-com/well-known/safe-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safe-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/safe-mcp-com/hosts/safe-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safe-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/safe-mcp-com/vendors/safe-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/safe-mcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safe-mcp.com/terms.html
- group: auth
  title: ''
  type: Security
  url: https://safe-mcp.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safe-mcp.com/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://safe-mcp.com/blog/
- group: auth
  href: https://artifacts.apis.io/safe-mcp-com/security/safe-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safe-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safe-mcp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.safe-mcp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://safe-mcp.com/#pricing
- group: company
  title: ''
  type: About
  url: https://safe-mcp.com/about/
created: '2026-11-23'
description: Safe MCP provides a Google Analytics MCP server that makes GA4 reliable, secure, and easy to use across AI systems. It offers read‑only access patterns, controlled authentication, and a design focused on reliability, security by design, and usability for interactive analysis. The service enables AI agents to query marketing data quickly and safely.
layout: provider
mcp_servers:
- description: Remote MCP server at api.safe-mcp.com.
  name: Safe MCP MCP Server
  slug: safe-mcp-com-mcp-yml
modified: '2026-11-23'
name: Safe MCP
nav: Providers
network: true
overview: 'Safe MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Artificial Intelligence, Marketing, Google, and MCP.


  Safe MCP''s developer surface includes engineering blog, API reference, pricing, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 65.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Safe MCP Domain Security
  slug: safe-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: safe-mcp-com
tags:
- Analytics
- Artificial Intelligence
- Marketing
- Google
- MCP
website: https://safe-mcp.com/
---
