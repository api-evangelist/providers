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
  href: https://artifacts.apis.io/rec-rec-vn/hosts/rec-rec-vn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rec-rec-vn-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ecobites.net/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecobites.net/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.ecobites.net/blog/
- group: auth
  href: https://artifacts.apis.io/rec-rec-vn/security/rec-rec-vn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rec-rec-vn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecobites.net
- group: commercial
  href: https://artifacts.apis.io/rec-rec-vn/terms/rec-rec-vn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rec-rec-vn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rec-rec-vn/privacy/rec-rec-vn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rec-rec-vn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rec-rec-vn/eligibility/rec-rec-vn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rec-rec-vn-eligibility.yml
created: '2026-10-25'
description: Ecobites Pte. Ltd. is a Singapore‑registered food‑tech company that provides a digital platform for ordering, delivering, and managing healthy snack and meal solutions. The company operates an online marketplace connecting consumers with curated snack brands, offering subscription plans, nutrition tracking, and corporate catering services across Southeast Asia. Their platform includes a public API for product listings, order placement, and account management, documented on their website.
layout: provider
modified: '2026-10-25'
name: Ecobites Pte. Ltd.
nav: Providers
network: true
overview: 'Ecobites Pte. Ltd. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Singapore, and Marketplace.


  Ecobites Pte. Ltd.''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rec-rec-vn/rec-rec-vn-2026-11-03T142040.png
security:
- kind: domain-security
  name: Ecobites Pte. Ltd. Domain Security
  slug: rec-rec-vn-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rec-rec-vn
tags:
- Company
- Food Tech
- Singapore
- Marketplace
website: https://www.ecobites.net
---
