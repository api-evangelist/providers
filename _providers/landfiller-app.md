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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Landfiller provides a web app for Magic: The Gathering deck building and mana base planning.'
  name: Landfiller API
  slug: landfiller-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/landfiller-app/mcp/landfiller-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/landfiller-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/landfiller-app/well-known/landfiller-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/landfiller-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/landfiller-app/hosts/landfiller-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/landfiller-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/landfiller-app/vendors/landfiller-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/landfiller-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://landfiller.app/terms
- group: operate
  title: ''
  type: Support
  url: https://landfiller.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://landfiller.app/privacy
- group: auth
  href: https://artifacts.apis.io/landfiller-app/security/landfiller-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landfiller-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://landfiller.app/
coverage:
  checked: '2026-11-14'
  detail: Guide pages are rendered via JavaScript and no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://landfiller.app/guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: 'landfiller-app is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at landfiller.app.
  name: landfiller-app MCP Server
  slug: landfiller-app-mcp-yml
modified: '2026-11-14'
name: landfiller-app
nav: Providers
network: true
overview: 'landfiller-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mana calculator, Card search, Commander, Land base builder, and Guides.


  landfiller-app''s developer surface includes support and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 9.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.3
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/landfiller-app/landfiller-app-2026-12-08T223908.png
security:
- kind: domain-security
  name: landfiller-app Domain Security
  slug: landfiller-app-domain-security
  summary_line: TLSv1.3
slug: landfiller-app
tags:
- Mana calculator
- Card search
- Commander
- Land base builder
- Guides
website: https://landfiller.app/
---
