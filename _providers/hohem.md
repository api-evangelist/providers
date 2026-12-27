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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API discovered at store.hohem.com/api/graphql
  name: Hohem Store API
  slug: hohem-store-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hohem/llms/hohem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hohem-llms.txt
- group: agent
  href: https://artifacts.apis.io/hohem/well-known/hohem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hohem-well-known.yml
- group: other
  href: https://artifacts.apis.io/hohem/hosts/hohem-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hohem-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.hohem.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://www.hohem.com/news
- group: auth
  href: https://artifacts.apis.io/hohem/security/hohem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hohem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hohem.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hohem.com/privacy-policy
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL schema or other machine‑readable contract could be retrieved; only a GraphQL endpoint responded to GET without providing a schema.
  evidence:
  - status: 200
    url: https://store.hohem.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hohem, founded in 2014 and based in Shenzhen, China, designs and manufactures AI-powered camera stabilizers and accessories for smartphones and professional cameras. Their product line includes the iSteady series, offering features such as auto-tracking, AI stabilization, and remote live feed control. Serving over 50 countries with millions of customers, Hohem focuses on innovative technology to simplify video capture for creators and professionals alike.
image: https://storage.gimbalengine.com/gw/202407/6a570ee588774c75aa9e08007f10af7a.png
layout: provider
modified: '2026-12-03'
name: Hohem
nav: Providers
network: true
overview: 'Hohem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Camera, Stabilizer, and Gimbal.


  Hohem''s developer surface includes support and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hohem/hohem-2026-12-08T214833.png
security:
- kind: domain-security
  name: Hohem Domain Security
  slug: hohem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hohem
tags:
- Company
- Artificial Intelligence
- Camera
- Stabilizer
- Gimbal
website: https://www.hohem.com
---
