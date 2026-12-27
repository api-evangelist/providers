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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facecake.com/privacy-policy.html
- group: other
  href: https://artifacts.apis.io/facecake/hosts/facecake-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/facecake-hosts.yml
- group: other
  href: https://artifacts.apis.io/facecake/vendors/facecake-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/facecake-vendors.yml
- group: auth
  href: https://artifacts.apis.io/facecake/security/facecake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facecake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facecake.com/
coverage:
  checked: '2026-12-01'
  detail: FaceCake's website provides marketing information but no developer documentation or API program.
  evidence:
  - status: 200
    url: https://www3.facecake.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: FaceCake Marketing Technologies, Inc. is a pioneer and innovator in personalized interactive marketing, offering virtual try‑on experiences for makeup, clothing, accessories and cosmetics. Their platform leverages augmented reality and AI‑driven technology to let consumers visualize products in real time, enhancing engagement and conversion for brands. The company positions itself as a leader in immersive e‑commerce solutions, providing tools for retailers to create interactive shopping experiences across web and mobile channels.
layout: provider
modified: '2026-12-01'
name: FaceCake Marketing Technologies, Inc.
nav: Providers
network: true
overview: FaceCake Marketing Technologies, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Augmented Reality, Virtual Try-On, and E-Commerce.
random_paper: 3
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 4.6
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FaceCake Marketing Technologies, Inc. Domain Security
  slug: facecake-domain-security
  summary_line: TLSv1.3 · DMARC
slug: facecake
tags:
- Company
- Marketing
- Augmented Reality
- Virtual Try-On
- E-Commerce
website: https://facecake.com/
---
