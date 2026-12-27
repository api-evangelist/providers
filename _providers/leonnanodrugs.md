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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leon-nanodrugs.com/privacy.html
- group: other
  href: https://artifacts.apis.io/leonnanodrugs/hosts/leonnanodrugs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leonnanodrugs-hosts.yml
- group: other
  href: https://artifacts.apis.io/leonnanodrugs/vendors/leonnanodrugs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leonnanodrugs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leonnanodrugs/security/leonnanodrugs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leonnanodrugs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leon-nanodrugs.com
coverage:
  detail: No API contract discovered; the provider's site offers no developer documentation or API endpoints.
  evidence:
  - status: 0
    url: https://api.leon-nanodrugs.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Leonnanodrugs is a placeholder company currently lacking publicly available documentation or a verified corporate website. It appears in secondary-market harvest data and is slated for full profiling once reliable sources are identified. No concrete product details, API endpoints, or official branding have been discovered at this time.
layout: provider
modified: '2026-12-05'
name: Leonnanodrugs
nav: Providers
network: true
overview: Leonnanodrugs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nanoparticle Manufacturing, FR‑JET Technology, GMP Production, Research and Development, and Equipment Leasing.
random_paper: 7
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.78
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
  previous_composite: 4.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/leonnanodrugs/leonnanodrugs-2026-12-08T224418.png
security:
- kind: domain-security
  name: Leonnanodrugs Domain Security
  slug: leonnanodrugs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: leonnanodrugs
tags:
- Nanoparticle Manufacturing
- FR‑JET Technology
- GMP Production
- Research and Development
- Equipment Leasing
website: https://leon-nanodrugs.com
---
