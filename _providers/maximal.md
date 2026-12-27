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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/maximal/mcp/maximal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maximal-mcp.yml
- group: other
  href: https://artifacts.apis.io/maximal/hosts/maximal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maximal-hosts.yml
- group: other
  href: https://artifacts.apis.io/maximal/vendors/maximal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maximal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trymaximal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trymaximal.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.app.trymaximal.com/
- group: auth
  href: https://artifacts.apis.io/maximal/security/maximal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maximal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maximal/security/maximal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maximal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trymaximal.com
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found at the API host.
  evidence:
  - status: 0
    url: https://api.trymaximal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Maximal provides custom algorithms and AI agents that simplify complex decisions and automate repetitive work. Their platform offers products like Automate for tender acceptance, order entry, billing, and collections, Optimize for fleet planning and network analysis, and Ask for operational data insights with receipts. The company aims to streamline logistics automation and improve efficiency across various business processes.
image: https://www.trymaximal.com/brand/maximal-og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at dev.app.trymaximal.com.
  name: Maximal MCP Server
  slug: maximal-mcp-yml
modified: '2026-12-21'
name: Maximal
nav: Providers
network: true
overview: 'Maximal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics Automation, Freight operations, Order-to-Cash, Fleet planning, and TMS Integration.


  Maximal''s developer surface includes documentation and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 51.7
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maximal Domain Security
  slug: maximal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Maximal Trust Center
  slug: maximal-trust-center
  summary_line: trust center published
slug: maximal
tags:
- Logistics Automation
- Freight operations
- Order-to-Cash
- Fleet planning
- TMS Integration
- AI Agents
website: https://www.trymaximal.com
---
