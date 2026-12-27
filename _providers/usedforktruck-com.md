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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/usedforktruck-com/llms/usedforktruck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usedforktruck-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usedforktruck-com/mcp/usedforktruck-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usedforktruck-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/usedforktruck-com/hosts/usedforktruck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usedforktruck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usedforktruck-com/vendors/usedforktruck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usedforktruck-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usedforktruck.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usedforktruck.com/privacy
- group: auth
  href: https://artifacts.apis.io/usedforktruck-com/security/usedforktruck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usedforktruck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usedforktruck.com/
- group: company
  title: ''
  type: Blog
  url: https://usedforktruck.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://usedforktruck.com/finance
- group: operate
  title: ''
  type: Support
  url: https://usedforktruck.com/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://usedforktruck.com/match
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite probing known hosts.
  evidence:
  - status: 200
    url: https://usedforktruck.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Used Fork Truck is a Midwest used forklift sourcing desk that matches buyer requests with seller screens and fleet placements. The service offers free asking, provides a written grade and price against a book before meeting the yard, and does not act as a dealer, lender, or seller of record. It aims to streamline used forklift procurement for warehouse leads, plant managers, and contractors.
image: https://usedforktruck.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at usedforktruck.com.
  name: Used Fork Truck MCP Server
  slug: usedforktruck-com-mcp-yml
modified: '2026-11-27'
name: Used Fork Truck
nav: Providers
network: true
overview: 'Used Fork Truck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Forklift, Sourcing, Midwest, and Logistics.


  Used Fork Truck''s developer surface includes engineering blog, pricing, support, getting-started guide, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Used Fork Truck Domain Security
  slug: usedforktruck-com-domain-security
  summary_line: TLSv1.3
slug: usedforktruck-com
tags:
- Company
- Forklift
- Sourcing
- Midwest
- Logistics
website: https://usedforktruck.com/
---
