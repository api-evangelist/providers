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
  href: https://artifacts.apis.io/yanolja-com/hosts/yanolja-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yanolja-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yanolja-com/vendors/yanolja-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yanolja-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.yanolja.com/policy/privacy-policy
- group: auth
  href: https://artifacts.apis.io/yanolja-com/security/yanolja-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yanolja-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nol.yanolja.com
coverage:
  checked: '2026-12-15'
  detail: No public developer documentation or machine‑readable API contracts were found for Yanolja.
  evidence:
  - status: 403
    url: https://api.yanolja.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Yanolja (야놀자) is a South Korean travel and leisure platform offering a wide range of services including accommodation booking, airline tickets, leisure activities, and event tickets. The company operates a consumer-facing website and mobile apps that aggregate hotels, pensions, motels, camping sites, and various entertainment options, providing users with discounts and curated experiences across domestic and international destinations.
image: https://yaimg.yanolja.com/joy/sunny/static/images/nol/nol_og_1200x600.png
layout: provider
modified: '2026-12-14'
name: Yanolja
nav: Providers
network: true
overview: Yanolja is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 34
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 6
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yanolja Domain Security
  slug: yanolja-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yanolja-com
tags:
- Company
website: https://nol.yanolja.com
---
