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
api_count: 1
apis:
- description: Autonomousa2z offers autonomous vehicle and mobility services; API details are not publicly machine‑readable.
  name: Autonomousa2z API
  slug: autonomousa2z-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/autonomousa2z/hosts/autonomousa2z-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autonomousa2z-hosts.yml
- group: other
  href: https://artifacts.apis.io/autonomousa2z/vendors/autonomousa2z-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autonomousa2z-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autoa2z.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.autoa2z.ai/News
- group: auth
  href: https://artifacts.apis.io/autonomousa2z/security/autonomousa2z-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autonomousa2z-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autoa2z.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.autoa2z.ai/company
- group: operate
  title: ''
  type: Contact
  url: https://www.autoa2z.ai/Contact
- group: other
  href: https://artifacts.apis.io/autonomousa2z/privacy/autonomousa2z-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autonomousa2z-privacy-policy.yml
coverage:
  checked: 2026-09-26
  detail: Company docs are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.autoa2z.ai/company
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Autonomous A2Z is an autonomous driving solution provider focused on enabling future mobility through advanced AI, LiDAR, and safety systems. The company offers a suite of services including autonomous shuttles, delivery robots, and smart city integration, with operations in Korea and expanding globally. Their mission is to create safe, reliable, and scalable autonomous transportation for all.
image: https://cdn.imweb.me/upload/S202309086909876845cbd/e570b54cfe754.png
layout: provider
modified: '2026-09-26'
name: Autonomousa2z
nav: Providers
network: true
overview: 'Autonomousa2z is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Artificial Intelligence, Mobility, and South Korea.


  Autonomousa2z''s developer surface includes documentation and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 11.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 9.4
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/autonomousa2z/autonomousa2z-2026-10-11T101002.png
security:
- kind: domain-security
  name: Autonomousa2z Domain Security
  slug: autonomousa2z-domain-security
  summary_line: TLSv1.3
slug: autonomousa2z
tags:
- Company
- Autonomous Vehicles
- Artificial Intelligence
- Mobility
- South Korea
website: https://www.autoa2z.ai
---
