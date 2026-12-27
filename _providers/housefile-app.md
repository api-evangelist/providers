---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/housefile-app/plans/housefile-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/housefile-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/housefile-app/llms/housefile-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/housefile-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/housefile-app/mcp/housefile-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/housefile-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/housefile-app/hosts/housefile-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/housefile-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/housefile-app/vendors/housefile-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/housefile-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.housefile.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.housefile.app/privacy
- group: auth
  href: https://artifacts.apis.io/housefile-app/security/housefile-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/housefile-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://housefile.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.housefile.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.housefile.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.housefile.app/feed.xml
- group: start
  title: ''
  type: SignUp
  url: https://www.housefile.app/signup
- group: start
  title: ''
  type: Login
  url: https://www.housefile.app/login
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered on the API host.
  evidence:
  - status: 0
    url: https://api.housefile.app/openapi.json
  - status: 404
    url: https://www.housefile.app/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HouseFile provides digital house folders for UK landlords, offering timestamped proof of document delivery for compliance. It tracks EPC, CP12, EICR and tenancy documents, delivering audit trails, free 14‑day trial, and tiered pricing plans for properties up to 50 units.
image: https://www.housefile.app/api/og?title=Every+document%2C+provably+delivered.
layout: provider
mcp_servers:
- description: Remote MCP server at www.housefile.app.
  name: HouseFile MCP Server
  slug: housefile-app-mcp-yml
modified: '2026-11-11'
name: HouseFile
nav: Providers
network: true
overview: 'HouseFile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Landlords, Compliance, Document Delivery, and United Kingdom.


  HouseFile''s developer surface includes documentation, pricing, engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: HouseFile Plans Pricing
  plan_count: 8
  slug: housefile-app-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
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
  previous_composite: 19.8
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
screenshot: https://apis.io/screenshots/housefile-app/housefile-app-2026-12-08T215142.png
security:
- kind: domain-security
  name: HouseFile Domain Security
  slug: housefile-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: housefile-app
tags:
- Property Management
- Landlords
- Compliance
- Document Delivery
- United Kingdom
website: https://housefile.app/
---
