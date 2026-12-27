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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hotelrefund-net/llms/hotelrefund-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotelrefund-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/hotelrefund-net/mcp/hotelrefund-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hotelrefund-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hotelrefund-net/well-known/hotelrefund-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotelrefund-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotelrefund-net/hosts/hotelrefund-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotelrefund-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotelrefund-net/vendors/hotelrefund-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotelrefund-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotelrefund.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotelrefund.net/privacy
- group: company
  title: ''
  type: Blog
  url: https://hotelrefund.net/blog/
- group: auth
  href: https://artifacts.apis.io/hotelrefund-net/security/hotelrefund-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelrefund-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotelrefund.net/
coverage:
  checked: '2026-11-11'
  detail: MCP endpoint requires POST and returns 405, preventing retrieval of a machine-readable contract.
  evidence:
  - status: 405
    url: https://hotelrefund.net/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HotelRefund provides a free hotel price tracking service that monitors Agoda rates multiple times daily, storing timestamped price histories. Users can view price changes over time to decide the optimal booking moment, without needing to create an account. The platform also offers a monthly digest of significant price drops and guides for travelers. It aims to help users rebook or file claims by providing transparent price data.
image: https://hotelrefund.net/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at hotelrefund.net.
  name: HotelRefund MCP Server
  slug: hotelrefund-net-mcp-yml
modified: '2026-11-11'
name: HotelRefund
nav: Providers
network: true
overview: 'HotelRefund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hotel Price Tracking.


  HotelRefund''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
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
screenshot: https://apis.io/screenshots/hotelrefund-net/hotelrefund-net-2026-12-08T215115.png
security:
- kind: domain-security
  name: HotelRefund Domain Security
  slug: hotelrefund-net-domain-security
  summary_line: TLSv1.3
slug: hotelrefund-net
tags:
- Hotel Price Tracking
website: https://hotelrefund.net/
---
