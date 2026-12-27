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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free News/MCP API providing travel news and calculations.
  name: Blitzbuchen API
  slug: blitzbuchen-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/blitzbuchen-de/conformance/blitzbuchen-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blitzbuchen-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blitzbuchen-de/llms/blitzbuchen-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blitzbuchen-de-llms.txt
- group: build
  href: https://artifacts.apis.io/blitzbuchen-de/mcp/blitzbuchen-de-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/blitzbuchen-de-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blitzbuchen-de/mcp/blitzbuchen-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blitzbuchen-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/blitzbuchen-de/hosts/blitzbuchen-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blitzbuchen-de-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.blitzbuchen.de/
- group: auth
  href: https://artifacts.apis.io/blitzbuchen-de/security/blitzbuchen-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blitzbuchen-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blitzbuchen.de/
created: '2026-11-02'
description: Blitzbuchen is a German travel service platform offering last‑minute package holidays, city trips and car rentals. It aggregates deals from partners like CHECK24, providing users with searchable options, price comparisons and detailed travel information. The site includes tools such as a travel planner, calculators, and a contact form for support.
image: https://blitzbuchen.de/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at blitzbuchen.de requiring an API key.
  name: BlitzBuchen MCP Server
  slug: blitzbuchen-de-mcp-yml
modified: '2026-11-02'
name: BlitzBuchen
nav: Providers
network: true
overview: BlitzBuchen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Germany, Last Minute, Packages, and Car Rental.
random_paper: 24
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BlitzBuchen Domain Security
  slug: blitzbuchen-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blitzbuchen-de
tags:
- Travel
- Germany
- Last Minute
- Packages
- Car Rental
website: https://blitzbuchen.de/
---
