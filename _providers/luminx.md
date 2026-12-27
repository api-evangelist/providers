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
- group: other
  href: https://artifacts.apis.io/luminx/hosts/luminx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luminx-hosts.yml
- group: other
  href: https://artifacts.apis.io/luminx/vendors/luminx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luminx-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.luminxai.com/login
- group: auth
  href: https://artifacts.apis.io/luminx/security/luminx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luminxai.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://luminxai.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: LuminX provides visual AI technology for warehouse dock operations, capturing images of pallets as they move to detect damage, count cases, read handwritten text, and measure loads in real time. Their on‑site AI processes data locally, delivering instant verification and integration with warehouse management systems, helping customers such as Maersk, 1 Commerce, and Happy Returns improve efficiency, reduce errors, and streamline claims.
image: https://luminxai.com/assets/luminx-share-20260912.jpg
layout: provider
modified: '2026-12-15'
name: LuminX
nav: Providers
network: true
overview: LuminX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Warehouse, Computer Vision, and Logistics.
random_paper: 29
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LuminX Domain Security
  slug: luminx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: luminx
tags:
- Company
- Artificial Intelligence
- Warehouse
- Computer Vision
- Logistics
website: https://luminxai.com/
---
