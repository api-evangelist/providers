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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/livespot-se/llms/livespot-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livespot-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/livespot-se/mcp/livespot-se-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livespot-se-mcp.yml
- group: agent
  href: https://artifacts.apis.io/livespot-se/well-known/livespot-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livespot-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/livespot-se/hosts/livespot-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livespot-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/livespot-se/vendors/livespot-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livespot-se-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://livespot.se/docs/mcp
- group: auth
  href: https://artifacts.apis.io/livespot-se/security/livespot-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livespot-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livespot.se/
- group: company
  title: ''
  type: Blog
  url: https://livespot.se/blogg
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livespot.se/integritetspolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livespot.se/villkor
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://livespot.se/mcp
  - status: 200
    url: https://livespot.se/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: LiveSpot is a Swedish event discovery platform that aggregates concerts, sports, theatre, festivals and other live experiences across Sweden. It provides users with a single place to browse upcoming events, view details, and links to official ticket sellers. The service is independent, does not sell tickets itself, and aims to simplify finding and attending live events for audiences and organizers alike.
image: https://livespot.se/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at livespot.se.
  name: LiveSpot MCP Server
  slug: livespot-se-mcp-yml
modified: '2026-11-17'
name: LiveSpot
nav: Providers
network: true
overview: 'LiveSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Entertainment, Sweden, Ticketing, and Platform.


  LiveSpot''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livespot-se/livespot-se-2026-12-08T225017.png
security:
- kind: domain-security
  name: LiveSpot Domain Security
  slug: livespot-se-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livespot-se
tags:
- Event
- Entertainment
- Sweden
- Ticketing
- Platform
website: https://livespot.se/
---
