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
  href: https://artifacts.apis.io/everbody/hosts/everbody-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everbody-hosts.yml
- group: other
  href: https://artifacts.apis.io/everbody/vendors/everbody-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everbody-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everbody.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everbody.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://everbody.com/press
- group: company
  title: ''
  type: Blog
  url: https://everbody.com/blog/
- group: auth
  href: https://artifacts.apis.io/everbody/security/everbody-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everbody-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everbody.com/
coverage:
  checked: '2026-12-01'
  detail: EverBody's website provides no developer documentation or public API specifications.
  evidence:
  - status: 200
    url: https://everbody.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: EverBody is a cosmetic dermatology and medspa provider offering a range of aesthetic treatments, including injectables, laser therapies, and body contouring. Operating across multiple locations in the United States, EverBody combines medical expertise with a luxury experience to deliver personalized skin and body care solutions for a diverse clientele.
layout: provider
modified: '2026-12-01'
name: EverBody
nav: Providers
network: true
overview: 'EverBody is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cosmetic Dermatology, Botox, Laser Treatments, Facials, and Hair Removal.


  EverBody''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 6.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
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
    developer_ergonomics: 1.2
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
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
  name: EverBody Domain Security
  slug: everbody-domain-security
  summary_line: TLSv1.3 · DMARC
slug: everbody
tags:
- Cosmetic Dermatology
- Botox
- Laser Treatments
- Facials
- Hair Removal
website: https://everbody.com/
---
