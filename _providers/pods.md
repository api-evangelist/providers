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
- description: Pods API (no public documentation or machine-readable contract discovered)
  name: Pods API
  slug: pods-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pods/hosts/pods-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pods-hosts.yml
- group: other
  href: https://artifacts.apis.io/pods/vendors/pods-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pods-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pods.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pods.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pods.com/faqs/pricing-and-billing
- group: company
  title: ''
  type: Newsroom
  url: https://www.pods.com/resource-center/news
- group: company
  title: ''
  type: Blog
  url: https://www.pods.com/blog
- group: auth
  href: https://artifacts.apis.io/pods/security/pods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pods.com
created: '2026-12-14'
description: Pods offers weather‑resistant steel‑frame moving containers that are delivered to a customer’s door for self‑packing, storage, and transport. It serves residential and business customers across the United States for local moves, long‑distance relocations, renovations, and seasonal storage. Customers can keep containers at secure PODS storage centers or have them moved to a new location, with pricing presented up‑front and no hidden fees.
layout: provider
modified: '2026-12-14'
name: Pods
nav: Providers
network: true
overview: 'Pods is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Moving, Storage, Relocation, Container Rental, and Self Storage.


  Pods'' developer surface includes pricing, engineering blog, and 7 more developer resources.'
random_paper: 38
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
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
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
  name: Pods Domain Security
  slug: pods-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pods
tags:
- Moving
- Storage
- Relocation
- Container Rental
- Self Storage
website: https://www.pods.com
---
