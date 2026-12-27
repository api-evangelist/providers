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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Park+ platform API
  name: Park+ API
  slug: park-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/park54bd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/park54bd/llms/park54bd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/park54bd-llms.txt
- group: other
  href: https://artifacts.apis.io/park54bd/hosts/park54bd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/park54bd-hosts.yml
- group: other
  href: https://artifacts.apis.io/park54bd/vendors/park54bd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/park54bd-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parkplus.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parkplus.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://parkplus.io/blog
- group: auth
  href: https://artifacts.apis.io/park54bd/security/park54bd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/park54bd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parkplus.io
coverage:
  checked: '2026-12-18'
  detail: Documentation pages are reachable but no machine‑readable OpenAPI, GraphQL or AsyncAPI spec was found.
  evidence:
  - status: 404
    url: https://api.parkplus.io/openapi.json
  - status: 403
    url: https://api.parkplus.io/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Park+ (Park Plus) is an Indian technology platform offering a super‑app for car owners, providing services such as smart parking, FASTag payments, e‑Challan handling, vehicle insurance, loans, car washes and battery‑swap stations. The company aims to streamline vehicle‑related needs through a mobile app and web portal, partnering with malls, governments and financial institutions to deliver contactless parking, vaccination drive‑throughs, and EV infrastructure across major Indian cities.
image: https://parkplus.io/img/parkpluslogo.png
layout: provider
modified: '2026-12-18'
name: Park+
nav: Providers
network: true
overview: 'Park+ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Parking, Super App, Smart Parking, FASTag, and Vehicle Services.


  Park+''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
    skills: unknown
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
security:
- kind: domain-security
  name: Park+ Domain Security
  slug: park54bd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: park54bd
tags:
- Parking
- Super App
- Smart Parking
- FASTag
- Vehicle Services
website: https://parkplus.io
---
