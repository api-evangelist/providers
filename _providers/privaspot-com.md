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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Privaspot provides a directory of restaurants, bars and cafés across France for group bookings, accessible via a web interface.
  name: Privaspot API
  slug: privaspot-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/privaspot-com/mcp/privaspot-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/privaspot-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/privaspot-com/hosts/privaspot-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/privaspot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/privaspot-com/vendors/privaspot-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/privaspot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://privaspot.com/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privaspot.com/confidentialite
- group: auth
  href: https://artifacts.apis.io/privaspot-com/security/privaspot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privaspot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://privaspot.com
- group: docs
  title: ''
  type: Documentation
  url: https://privaspot.com/assistant-ia
coverage:
  checked: '2026-12-25'
  detail: Documentation page https://privaspot.com/assistant-ia provides API information but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://privaspot.com/assistant-ia
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Privaspot is a French platform that helps groups find and book restaurants, bars, and cafés across France for events such as birthdays, after‑work gatherings, weddings, and corporate meetings. Users can search by city, neighborhood, venue type, and amenities like terraces, then share selections via WhatsApp without creating an account. The service aggregates data from OpenStreetMap and the French business registry, offering a free, account‑less experience for both venue owners and groups looking to organize gatherings.
layout: provider
mcp_servers:
- description: Remote MCP server at privaspot.com.
  name: Privaspot MCP Server
  slug: privaspot-com-mcp-yml
modified: '2026-12-25'
name: Privaspot
nav: Providers
network: true
overview: 'Privaspot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Group Booking, France, and Venue Discovery.


  Privaspot''s developer surface includes documentation and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Privaspot Domain Security
  slug: privaspot-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: privaspot-com
tags:
- Company
- Restaurant
- Group Booking
- France
- Venue Discovery
website: https://privaspot.com
---
