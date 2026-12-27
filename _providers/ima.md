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
- description: API documentation referenced on IMA Group website, but no machine‑readable contract was found.
  name: IMA API
  slug: ima-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ima/hosts/ima-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ima-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagroup.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagroup.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://imagroup.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://imagroup.com/services/documentation/
- group: auth
  href: https://artifacts.apis.io/ima/security/ima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ima-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagroup.com
created: '2026-12-13'
description: IMA Group is a world leader in designing and manufacturing automatic machines for processing and packaging pharmaceuticals, cosmetics, food, and more. It provides advanced engineering solutions and services to global customers across multiple industries, focusing on innovation, sustainability, and high-quality production.
image: https://imagroup.com/wp-content/uploads/2026/03/LogoIMASPA_SustainAbility_RGB_OG-1920x1080-1-1200x630.jpg
layout: provider
modified: '2026-12-13'
name: IMA Group
nav: Providers
network: true
overview: 'IMA Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Packaging, Pharmaceuticals, Cosmetics, and Food.


  IMA Group''s developer surface includes documentation and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IMA Group Domain Security
  slug: ima-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ima
tags:
- Manufacturing
- Packaging
- Pharmaceuticals
- Cosmetics
- Food
website: https://imagroup.com
---
