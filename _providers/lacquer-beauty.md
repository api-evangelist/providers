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
  href: https://artifacts.apis.io/lacquer-beauty/llms/lacquer-beauty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lacquer-beauty-llms.txt
- group: agent
  href: https://artifacts.apis.io/lacquer-beauty/mcp/lacquer-beauty-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lacquer-beauty-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lacquer-beauty/well-known/lacquer-beauty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lacquer-beauty-well-known.yml
- group: other
  href: https://artifacts.apis.io/lacquer-beauty/hosts/lacquer-beauty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lacquer-beauty-hosts.yml
- group: other
  href: https://artifacts.apis.io/lacquer-beauty/vendors/lacquer-beauty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lacquer-beauty-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lacquer-beauty/security/lacquer-beauty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lacquer-beauty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lacquer.beauty/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lacquer.beauty/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lacquer.beauty/
- group: operate
  title: ''
  type: Support
  url: https://lacquer.beauty/
coverage:
  checked: '2026-11-14'
  detail: The provider's website is a JavaScript‑rendered web app with no public API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://lacquer.beauty/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Lacquer provides a walk‑in nail booking platform that lets users find nearby salons, view services, and book appointments without installing an app or creating an account. The service aggregates locations across the United States, offering a simple, app‑free experience for both customers and nail salons.
image: https://lacquer.beauty/opengraph-image?896579e4df35d3e2
layout: provider
mcp_servers:
- description: Remote MCP server at lacquer.beauty.
  name: Lacquer MCP Server
  slug: lacquer-beauty-mcp-yml
modified: '2026-11-14'
name: Lacquer
nav: Providers
network: true
overview: 'Lacquer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nail, Booking, Walk-in, Salon, and Beauty.


  Lacquer''s developer surface includes support and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.2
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
screenshot: https://apis.io/screenshots/lacquer-beauty/lacquer-beauty-2026-12-08T223813.png
security:
- kind: domain-security
  name: Lacquer Domain Security
  slug: lacquer-beauty-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lacquer-beauty
tags:
- Nail
- Booking
- Walk-in
- Salon
- Beauty
website: https://lacquer.beauty/
---
