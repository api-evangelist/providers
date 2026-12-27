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
  href: https://artifacts.apis.io/inventwood/hosts/inventwood-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inventwood-hosts.yml
- group: other
  href: https://artifacts.apis.io/inventwood/vendors/inventwood-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inventwood-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inventwood.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/inventwood/security/inventwood-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inventwood-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inventwood.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.inventwood.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: InventWood is a technology company that designs and manufactures advanced engineered wood products, branded as Superwood, which claim strength surpassing steel while retaining the natural aesthetics of wood. The company focuses on sustainable forestry practices, innovative material science, and offers a range of construction and design solutions for architects, builders, and developers. Their platform provides product specifications, ordering APIs, and integration guides for partners to incorporate Superwood into building projects, emphasizing durability, environmental responsibility, and modern design.
image: https://cdn.prod.website-files.com/6835a5605858e85b2d714061/6836f88ac214ddcf0bef6bca_open-graph.jpg
layout: provider
modified: '2026-12-04'
name: InventWood
nav: Providers
network: true
overview: InventWood is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 21
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inventwood/inventwood-2026-12-08T221044.png
security:
- kind: domain-security
  name: InventWood Domain Security
  slug: inventwood-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inventwood
tags:
- Company
website: https://www.inventwood.com/
---
