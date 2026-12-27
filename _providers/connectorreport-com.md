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
  band: agent-aware
  dimensions:
    agent_card: false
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
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, public, read-only remote MCP server (Streamable HTTP, no sign-in) exposing ConnectorReport's hands-on MCP connector test results through five tools - list_connectors, get_connector_report, check
  name: ConnectorReport MCP Server
  slug: connectorreport-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/connectorreport-com/rate-limits/connectorreport-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/connectorreport-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/connectorreport-com/plans/connectorreport-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/connectorreport-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/connectorreport-com/components/connectorreport-com-components.yml
  title: ''
  type: Components
  url: components/connectorreport-com-components.yml
- group: design
  href: https://artifacts.apis.io/connectorreport-com/conventions/connectorreport-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/connectorreport-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/connectorreport-com/authentication/connectorreport-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connectorreport-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/connectorreport-com/llms/connectorreport-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectorreport-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/connectorreport-com/mcp/connectorreport-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/connectorreport-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/connectorreport-com/hosts/connectorreport-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connectorreport-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/connectorreport-com/vendors/connectorreport-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connectorreport-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://connectorreport.com/status
- group: start
  title: ''
  type: GettingStarted
  url: https://connectorreport.com/c/com-amfionhq-front-desk-setup
- group: auth
  href: https://artifacts.apis.io/connectorreport-com/security/connectorreport-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectorreport-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://connectorreport.com/
- group: docs
  title: ''
  type: Documentation
  url: https://connectorreport.com/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://connectorreport.com/llms.txt
- group: other
  title: ''
  type: RSS
  url: https://connectorreport.com/broke/rss.xml
created: '2026-11-04'
description: ConnectorReport (connectorreport.com) publishes hands-on, dated test reports for remote MCP (Model Context Protocol) connectors used in Claude, ChatGPT, Cursor and Grok Bot, plus daily automated MCP initialize handshake checks across the servers in the official MCP registry (over 7,400 tracked). It offers a Connector Weather status board and weekly email, error-fix guides, setup guides, comparisons, README badges, data reports, and a free, public, read-only MCP server at https://connectorreport.com/api/mcp (Streamable HTTP, no sign-in) exposing list, report, status, compare and search tools.
image: https://connectorreport.com/opengraph-image?4e47e735956e91b2
json_schemas:
- name: Connectorreport Com Mcp Tools List
  property_count: 0
  slug: connectorreport-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Free, public, read-only remote MCP server (Streamable HTTP, no sign-in) operated by ConnectorReport, exposing its hands-on MCP connector test results. Initialize and tools/list were called live on 202
  name: ConnectorReport MCP Server
  slug: connectorreport
modified: '2026-11-04'
name: ConnectorReport
nav: Providers
network: true
overview: 'ConnectorReport is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Connectors, and Testing.


  ConnectorReport''s developer surface includes authentication, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: ConnectorReport Plans Pricing
  plan_count: 1
  slug: connectorreport-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: ConnectorReport Rate Limits
  slug: connectorreport-com-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.62
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.4
    catalog_earned_first_party: 16.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 22.1
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ConnectorReport Authentication
  slug: connectorreport-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ConnectorReport Domain Security
  slug: connectorreport-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: connectorreport-com
tags:
- Company
- MCP
- AI Agents
- Connectors
- Testing
- Monitoring
- Reviews
website: https://connectorreport.com/
---
