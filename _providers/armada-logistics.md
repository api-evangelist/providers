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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/armada-logistics/llms/armada-logistics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armada-logistics-llms.txt
- group: other
  href: https://artifacts.apis.io/armada-logistics/hosts/armada-logistics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/armada-logistics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/armada-logistics/security/armada-logistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armada-logistics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://armada-logistics.com/
coverage:
  checked: 2026-09-26
  detail: No API documentation or OpenAPI spec found on api.armada-logistics.com or armada-logistics.com.
  evidence:
  - status: error
    url: https://api.armada-logistics.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: PT. Armada Lintas Samudra, operating as Armada Logistics, is a professional freight forwarding and logistics company headquartered in Batam, Indonesia, with branches in Jakarta and Semarang. Founded in 2013, it offers domestic and international transportation services including ocean and air freight, chartering, land trucking, customs clearance, stevedoring, warehousing, and towing, emphasizing professionalism, speed, accuracy, safety, and integrity.
image: https://armada-logistics.com/wp-content/uploads/2021/12/cropped-logo_armada.png
layout: provider
modified: '2026-09-26'
name: Armada Logistics
nav: Providers
network: true
overview: Armada Logistics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Shipping, and Indonesia.
random_paper: 36
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/armada-logistics/armada-logistics-2026-10-11T100320.png
security:
- kind: domain-security
  name: Armada Logistics Domain Security
  slug: armada-logistics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: armada-logistics
tags:
- Company
- Logistics
- Freight
- Shipping
- Indonesia
website: https://armada-logistics.com/
---
