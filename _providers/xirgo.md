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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/xirgo/llms/xirgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xirgo-llms.txt
- group: auth
  href: https://artifacts.apis.io/xirgo/well-known/xirgo-xirgo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xirgo-xirgo-security.txt
- group: agent
  href: https://artifacts.apis.io/xirgo/well-known/xirgo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xirgo-well-known.yml
- group: other
  href: https://artifacts.apis.io/xirgo/hosts/xirgo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xirgo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xirgo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://xirgo.com/contact/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xirgo.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://xirgo.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://xirgo.com/partners/developers/
- group: company
  title: ''
  type: Blog
  url: https://xirgo.com/blog/
- group: auth
  href: https://artifacts.apis.io/xirgo/security/xirgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xirgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xirgotech.com/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: 0
    url: https://api.xirgotech.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Xirgo provides fleet vehicle telematics solutions, offering hardware, software, and firmware that aggregate IoT data from multiple sources. Their platform delivers data through APIs, device management tools, or a cloud service, enabling clear visual evidence, vehicle tracking, asset optimization, and driver safety monitoring. Xirgo serves transportation, logistics, heavy‑duty trucks, construction, and municipal fleets, aiming to improve operational efficiency and safety across the automotive industry.
image: https://xirgo.ignitesolutions.com/wp-content/uploads/2025/01/hero-home.webp
layout: provider
modified: '2026-11-15'
name: Xirgo
nav: Providers
network: true
overview: 'Xirgo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Telematics, IoT, Logistics, and Vehicles.


  Xirgo''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xirgo Domain Security
  slug: xirgo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xirgo
tags:
- Fleet Management
- Telematics
- IoT
- Logistics
- Vehicles
- Company
website: https://xirgotech.com/
---
