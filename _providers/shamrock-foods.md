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
  href: https://artifacts.apis.io/shamrock-foods/hosts/shamrock-foods-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shamrock-foods-hosts.yml
- group: other
  href: https://artifacts.apis.io/shamrock-foods/vendors/shamrock-foods-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shamrock-foods-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shamrock-foods/security/shamrock-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shamrock-foods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shamrockfoods.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shamrockfoodservice.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/shamrock-foods/privacy/shamrock-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shamrock-foods-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: No public developer program or API documentation was found on the company's website.
  evidence:
  - status: 200
    url: https://www.shamrockfoods.com/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: Shamrock Foods Company is a family‑owned and operated foodservice distributor founded in 1922. It supplies a broad range of grocery, dairy, frozen, and specialty products to restaurants, schools, and institutions across the United States, emphasizing quality, service, and local community support. The company operates a modern logistics network and maintains a strong commitment to sustainability and customer satisfaction.
image: https://www.shamrockfoods.com/wp-content/uploads/2022/05/Associates-Grid.png
layout: provider
modified: '2026-10-28'
name: Shamrock Foods
nav: Providers
network: true
overview: Shamrock Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Service, Distributor, Dairy, and Logistics.
random_paper: 0
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shamrock-foods/shamrock-foods-2026-11-03T143107.png
security:
- kind: domain-security
  name: Shamrock Foods Domain Security
  slug: shamrock-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shamrock-foods
tags:
- Company
- Food Service
- Distributor
- Dairy
- Logistics
website: https://shamrockfoods.com/
---
