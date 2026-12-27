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
  href: https://artifacts.apis.io/mapltours-com/llms/mapltours-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapltours-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mapltours-com/mcp/mapltours-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mapltours-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/mapltours-com/hosts/mapltours-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapltours-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mapltours-com/vendors/mapltours-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapltours-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mapltours.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mapltours.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mapltours.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://mapltours.com/press
- group: start
  title: ''
  type: Login
  url: https://mapltours.com/login
- group: company
  title: ''
  type: Blog
  url: https://mapltours.com/blog
- group: auth
  href: https://artifacts.apis.io/mapltours-com/security/mapltours-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapltours-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mapltours.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://mapltours.com/mcp
  - status: 200
    url: https://mapltours.com/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: MAPL Tours Jamaica provides private airport transfers, guided tours, and day‑trip experiences across Jamaica. Customers can book personalized travel, explore attractions such as Dunn’s River Falls, Bob Marley Museum, and enjoy activities like parasailing, kayaking, and ATV adventures. The service emphasizes local knowledge, flexible cancellation, and a range of price points, catering to tourists seeking authentic Jamaican experiences.
image: https://mapltours.com/opengraph-image?74f9ee9d798b7002
layout: provider
mcp_servers:
- description: Remote MCP server at mapltours.com.
  name: MAPL Tours Jamaica MCP Server
  slug: mapltours-com-mcp-yml
modified: '2026-11-17'
name: MAPL Tours Jamaica
nav: Providers
network: true
overview: 'MAPL Tours Jamaica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Tours, Jamaica, Transportation, and Experience.


  MAPL Tours Jamaica''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - jamaica
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mapltours-com/mapltours-com-2026-12-08T230037.png
security:
- kind: domain-security
  name: MAPL Tours Jamaica Domain Security
  slug: mapltours-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mapltours-com
tags:
- Travel
- Tours
- Jamaica
- Transportation
- Experience
website: https://mapltours.com/
---
