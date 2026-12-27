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
api_count: 1
apis:
- description: API for Full Throttle motocross track directory and race calendar. Documentation is available at the website, but no machine-readable contract was found.
  name: Full Throttle API
  slug: full-throttle-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/fullthrottle-mx/llms/fullthrottle-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fullthrottle-mx-llms.txt
- group: agent
  href: https://artifacts.apis.io/fullthrottle-mx/mcp/fullthrottle-mx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fullthrottle-mx-mcp.yml
- group: other
  href: https://artifacts.apis.io/fullthrottle-mx/hosts/fullthrottle-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fullthrottle-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/fullthrottle-mx/vendors/fullthrottle-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fullthrottle-mx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fullthrottle.mx/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fullthrottle.mx/privacy
- group: start
  title: ''
  type: Login
  url: https://fullthrottle.mx/sign-in
- group: auth
  href: https://artifacts.apis.io/fullthrottle-mx/security/fullthrottle-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullthrottle-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fullthrottle.mx/
- group: company
  title: ''
  type: Blog
  url: https://fullthrottle.mx/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://fullthrottle.mx/tracks
- group: operate
  title: ''
  type: Support
  url: https://fullthrottle.mx/contact
- group: other
  title: ''
  type: Image
  url: https://fullthrottle.mx/logos/fullthrottle-logo.png
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discoverable despite documentation pages.
  evidence:
  - status: 307
    url: https://fullthrottle.mx/claim
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Full Throttle is a motocross track directory and race calendar covering tracks across the United States, providing locations, photos, hours, pricing, and race schedules. It offers a searchable database of MX tracks, maps, series planning tools, and a blog for enthusiasts.
layout: provider
mcp_servers:
- description: Remote MCP server at fullthrottle.mx.
  name: Full Throttle MCP Server
  slug: fullthrottle-mx-mcp-yml
modified: '2026-11-08'
name: Full Throttle
nav: Providers
network: true
overview: 'Full Throttle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Motocross, Sports, Directory, Event, and USA.


  Full Throttle''s developer surface includes engineering blog, getting-started guide, support, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 63.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fullthrottle-mx/fullthrottle-mx-2026-12-08T211021.png
security:
- kind: domain-security
  name: Full Throttle Domain Security
  slug: fullthrottle-mx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fullthrottle-mx
tags:
- Motocross
- Sports
- Directory
- Event
- USA
website: https://fullthrottle.mx/
---
