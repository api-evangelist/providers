---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/geobble-com/plans/geobble-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geobble-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/geobble-com/llms/geobble-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geobble-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/geobble-com/mcp/geobble-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/geobble-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/geobble-com/well-known/geobble-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geobble-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/geobble-com/hosts/geobble-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geobble-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/geobble-com/vendors/geobble-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geobble-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geobble.com/terms
- group: operate
  title: ''
  type: Support
  url: https://geobble.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geobble.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://geobble.com/pricing
- group: start
  title: ''
  type: Login
  url: https://geobble.com/login
- group: auth
  href: https://artifacts.apis.io/geobble-com/security/geobble-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geobble-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geobble.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://api.geobble.com/mcp
  - status: 200
    url: https://geobble.com/
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: Geobble provides a web mapping platform that allows users to import files or PostGIS data, ask spatial questions, generate map symbology, collaborate in Studio, and publish interactive maps. The service emphasizes intelligent mapping solutions for developers and organizations seeking to visualize spatial data efficiently and collaboratively.
image: https://geobble.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.geobble.com.
  name: Geobble MCP Server
  slug: geobble-com-mcp-yml
modified: '2026-11-09'
name: Geobble
nav: Providers
network: true
overview: 'Geobble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mapping, GIS, Web, Data Visualization, and Collaboration.


  Geobble''s developer surface includes support, pricing, and 11 more developer resources.'
plans:
- name: Geobble Plans Pricing
  plan_count: 4
  slug: geobble-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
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
screenshot: https://apis.io/screenshots/geobble-com/geobble-com-2026-12-08T211753.png
security:
- kind: domain-security
  name: Geobble Domain Security
  slug: geobble-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geobble-com
tags:
- Mapping
- GIS
- Web
- Data Visualization
- Collaboration
website: https://geobble.com/
---
