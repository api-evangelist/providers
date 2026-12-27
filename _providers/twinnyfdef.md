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
- description: API for Twinny services
  name: Twinny API
  slug: twinny-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/twinnyfdef/hosts/twinnyfdef-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/twinnyfdef-hosts.yml
- group: other
  href: https://artifacts.apis.io/twinnyfdef/vendors/twinnyfdef-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/twinnyfdef-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twinny.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://twinny.ai/news
- group: auth
  href: https://artifacts.apis.io/twinnyfdef/security/twinnyfdef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twinnyfdef-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twinny.ai
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.twinny.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Twinny Inc. develops AI-driven autonomous driving technologies for logistics and factory automation, offering innovative solutions that transform material handling, order picking, and warehouse operations. Leveraging computer vision, robotics, and advanced navigation algorithms, Twinny aims to increase efficiency, safety, and scalability for modern supply chains.
image: https://www.twinny.co.kr/assets/img/tw-images.jpg
layout: provider
modified: '2026-12-24'
name: Twinny Inc.
nav: Providers
network: true
overview: Twinny Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics and Robotics.
random_paper: 6
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 5.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.27
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Twinny Inc. Domain Security
  slug: twinnyfdef-domain-security
  summary_line: TLSv1.3 · DMARC
slug: twinnyfdef
tags:
- Logistics
- Robotics
website: https://twinny.ai
---
