---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TakeoffTech
- group: agent
  href: https://artifacts.apis.io/takeoff/llms/takeoff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/takeoff-llms.txt
- group: auth
  href: https://artifacts.apis.io/takeoff/security/takeoff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takeoff-domain-security.yml
coverage:
  checked: '2026-08-29'
  detail: 'Takeoff''s API is real and live but has no public face at all: api.takeoff.com holds a Google Trust Services certificate reissued 2026-07-16 and answers {"code":"401", "message":"Missing authentication header."} on /auth and /sites and {"message":"Forbidden"} on /webhooks and /identity, yet it names no header, serves no OAuth metadata and 404s every spec path, while the company''s own marketing site www.takeoff.com has had no TLS certificate provisioned at its Webflow origin since the 2024 Chapter 11 and Woolworths asset sale — so integration docs exist only for deployed grocer tenants.'
  evidence:
  - status: 401
    url: https://api.takeoff.com/auth
  - status: 403
    url: https://api.takeoff.com/webhooks
  - status: 404
    url: https://api.takeoff.com/openapi.json
  - status: 404
    url: https://api.takeoff.com/.well-known/agent-card.json
  - status: 404
    url: https://api.takeoff.com/llms.txt
  - status: 0
    url: https://www.takeoff.com/
  - status: 0
    url: https://status.takeoff.com/
  - status: 200
    url: https://github.com/TakeoffTech
  - status: 403
    url: https://forgeglobal.com/takeoff_stock/
  reason: customer-only-docs
  state: gated
created: '2026-08-29'
description: 'Takeoff Technologies, Inc. is an eGrocery micro-fulfillment company founded in 2016 and headquartered in Waltham, Massachusetts. It paired KNAPP-built robotic storage-and-retrieval hardware with its own cloud software stack — order management, inventory, pick routing, labor management, and delivery orchestration — into micro-fulfillment centers (MFCs) installed inside or beside existing supermarkets, so grocers could assemble online orders in minutes instead of sending shoppers down the aisles. Customers and partners included Albertsons, Wakefern Food Corp., Woolworths Group and Chilean grocer SMU. The company filed for Chapter 11 in May 2024 and Woolworths Group acquired its micro-fulfillment assets in August 2024. Takeoff never published a public developer program: there is no developer portal, API reference, SDK or machine-readable specification anywhere on its public surface, and the marketing site at www.takeoff.com no longer serves TLS. A closed API gateway at api.takeoff.com
  remains live and actively certificate-maintained, serving customer integrations behind authentication.'
image: https://avatars.githubusercontent.com/u/32682326?s=200&v=4
layout: provider
modified: '2026-08-29'
name: TakeOff
nav: Providers
network: true
overview: TakeOff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Retail, E-Commerce, and Fulfillment.
random_paper: 16
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.11
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TakeOff Authentication
  slug: takeoff-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: TakeOff Domain Security
  slug: takeoff-domain-security
  summary_line: DNSSEC · DMARC
slug: takeoff
tags:
- Company
- Grocery
- Retail
- E-Commerce
- Fulfillment
- Micro-Fulfillment
- Warehouse Automation
- Robotics
- Supply Chain
- Logistics
---
