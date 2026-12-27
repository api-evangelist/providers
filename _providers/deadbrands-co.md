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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dead Brands provides ERP consulting APIs for SAP Business One and Odoo.
  name: Dead Brands API
  slug: dead-brands-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/deadbrands-co/security/deadbrands-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/deadbrands-co-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/deadbrands-co/llms/deadbrands-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deadbrands-co-llms.txt
- group: build
  href: https://artifacts.apis.io/deadbrands-co/mcp/deadbrands-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/deadbrands-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/deadbrands-co/mcp/deadbrands-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deadbrands-co-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deadbrands-co/well-known/deadbrands-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deadbrands-co-security.txt
- group: agent
  href: https://artifacts.apis.io/deadbrands-co/well-known/deadbrands-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deadbrands-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/deadbrands-co/hosts/deadbrands-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deadbrands-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/deadbrands-co/vendors/deadbrands-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deadbrands-co-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://deadbrands.co/blog/tag/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deadbrands.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deadbrands.co/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://deadbrands.co/news/
- group: other
  title: ''
  type: Leadership
  url: https://deadbrands.co/team/
- group: company
  title: ''
  type: Blog
  url: https://deadbrands.co/blog/
- group: auth
  href: https://artifacts.apis.io/deadbrands-co/security/deadbrands-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deadbrands-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deadbrands-co/security/deadbrands-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deadbrands-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deadbrands.co/
coverage:
  checked: '2026-11-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://deadbrands.co/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Dead Brands, LLC revives dead brands and offers ERP consulting for small businesses, specializing in SAP Business One and Odoo solutions. They provide AI and automation services, and host the Shark Bite Biz podcast, delivering real talk and results for entrepreneurs seeking growth and technology integration.
image: https://deadbrands.co/assets/img/dead-brands-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.deadbrands.co.
  name: Dead Brands, LLC MCP Server
  slug: deadbrands-co-mcp-yml
modified: '2026-11-05'
name: Dead Brands, LLC
nav: Providers
network: true
overview: 'Dead Brands, LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Brand Revival, ERPConsulting, AI Automation, Podcasts, and Small Business.


  Dead Brands, LLC''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 80.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dead Brands, LLC Domain Security
  slug: deadbrands-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dead Brands, LLC Vulnerability Disclosure
  slug: deadbrands-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: deadbrands-co
tags:
- Brand Revival
- ERPConsulting
- AI Automation
- Podcasts
- Small Business
website: https://deadbrands.co/
---
