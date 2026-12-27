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
- description: Public pricing API providing gold, silver, and platinum price listings.
  name: Liffey Metals API
  slug: liffey-metals-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/liffeymetals-com/llms/liffeymetals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liffeymetals-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/liffeymetals-com/mcp/liffeymetals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liffeymetals-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/liffeymetals-com/well-known/liffeymetals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liffeymetals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/liffeymetals-com/hosts/liffeymetals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liffeymetals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/liffeymetals-com/vendors/liffeymetals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liffeymetals-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liffeymetals.com/privacy
- group: start
  title: ''
  type: Login
  url: https://liffeymetals.com/login
- group: auth
  href: https://artifacts.apis.io/liffeymetals-com/security/liffeymetals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liffeymetals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liffeymetals.com/
- group: docs
  title: ''
  type: Documentation
  url: https://liffeymetals.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://liffeymetals.com/api/public/prices
- group: operate
  title: ''
  type: Contact
  url: https://liffeymetals.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liffeymetals.com/terms/postal
coverage:
  checked: '2026-11-15'
  detail: Documentation pages exist but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://liffeymetals.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Liffey Metals is an independent precious metals refiner and dealer based in Dublin, Ireland. They buy gold, silver, platinum and diamonds from private sellers across Ireland and the EU, offering testing, refining and transparent pricing. The company provides online price listings, a WhatsApp quoting service, and ships insured parcels for gold and silver sales. Their services include refining, valuation, and a shop for precious metal products.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.liffeymetals.com.
  name: Liffey Metals MCP Server
  slug: liffeymetals-com-mcp-yml
modified: '2026-11-15'
name: Liffey Metals
nav: Providers
network: true
overview: 'Liffey Metals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Precious Metals, Dublin, Refining, Gold, and Silver.


  Liffey Metals'' developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 63.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liffeymetals-com/liffeymetals-com-2026-12-08T224640.png
security:
- kind: domain-security
  name: Liffey Metals Domain Security
  slug: liffeymetals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liffeymetals-com
tags:
- Precious Metals
- Dublin
- Refining
- Gold
- Silver
website: https://liffeymetals.com/
---
