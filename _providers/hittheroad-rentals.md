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
- description: Hit The Road Rentals provides a public API for accessing campervan and motorhome rental listings, reviews, and fleet details across Australia and New Zealand.
  name: Hit The Road Rentals API
  slug: hit-the-road-rentals-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hittheroad-rentals/llms/hittheroad-rentals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hittheroad-rentals-llms.txt
- group: agent
  href: https://artifacts.apis.io/hittheroad-rentals/mcp/hittheroad-rentals-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hittheroad-rentals-mcp.yml
- group: other
  href: https://artifacts.apis.io/hittheroad-rentals/hosts/hittheroad-rentals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hittheroad-rentals-hosts.yml
- group: other
  href: https://artifacts.apis.io/hittheroad-rentals/vendors/hittheroad-rentals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hittheroad-rentals-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hittheroad.rentals/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hittheroad.rentals/privacy-policy
- group: auth
  href: https://artifacts.apis.io/hittheroad-rentals/security/hittheroad-rentals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hittheroad-rentals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hittheroad.rentals/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://hittheroad.rentals/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hit The Road Rentals is an independent comparison platform for campervan and motorhome rentals across Australia and New Zealand. It aggregates reviews, ratings, and fleet details from over 300 rental companies, offering unbiased, commission‑free information to help travelers choose the right vehicle. The site provides search, detailed comparisons, and links to booking options, aiming to simplify the planning of road trips and adventures.
image: https://pub-534c29e55ab34811a2ccd15405e8c315.r2.dev/company_21531/images/75e80a02-e60b-443b-80b4-9f6370b623bd.png
layout: provider
mcp_servers:
- description: Remote MCP server at hittheroad.rentals.
  name: Hit The Road Rentals MCP Server
  slug: hittheroad-rentals-mcp-yml
modified: '2026-11-11'
name: Hit The Road Rentals
nav: Providers
network: true
overview: Hit The Road Rentals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Campervan, Motorhome, and Australia.
random_paper: 34
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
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
screenshot: https://apis.io/screenshots/hittheroad-rentals/hittheroad-rentals-2026-12-08T214805.png
security:
- kind: domain-security
  name: Hit The Road Rentals Domain Security
  slug: hittheroad-rentals-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hittheroad-rentals
tags:
- Company
- Travel
- Campervan
- Motorhome
- Australia
- New Zealand
website: https://hittheroad.rentals/
---
