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
  href: https://artifacts.apis.io/togetherunified/hosts/togetherunified-hosts.yml
  title: ''
  type: Hosts
  url: hosts/togetherunified-hosts.yml
- group: other
  href: https://artifacts.apis.io/togetherunified/vendors/togetherunified-vendors.yml
  title: ''
  type: Vendors
  url: vendors/togetherunified-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: http://www.togetherunified.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.togetherunified.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/togetherunified/security/togetherunified-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/togetherunified-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://togetherunified.com
coverage:
  checked: '2026-12-14'
  detail: No public API or developer documentation found; OpenAPI endpoints returned errors and no docs host is present.
  evidence:
  - status: error
    url: https://api.togetherunified.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Together Unified (TU) operates a membership co‑op that leverages bulk and group purchasing to provide businesses with discounts on office supplies, printing services, technology, and a wide range of other resources. By aggregating demand across its member base, TU negotiates lower prices with vendors, passing savings onto members and helping them reduce operational costs while accessing quality products and services. The platform offers an online portal where members can browse deals, place orders, and manage their accounts, fostering collaborative buying power for small and medium enterprises.
image: http://static1.squarespace.com/static/56de7db3d210b80e7a26dd73/t/56e14b86f8baf37c1908557a/1457608178085/tu-insta-logo.PNG?format=1500w
layout: provider
modified: '2026-12-14'
name: Togetherunified
nav: Providers
network: true
overview: Togetherunified is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Co-op, Discounts, Business, and Procurement.
random_paper: 6
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 7.5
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
  name: Togetherunified Domain Security
  slug: togetherunified-domain-security
  summary_line: TLSv1.3 · HSTS
slug: togetherunified
tags:
- Company
- Co-op
- Discounts
- Business
- Procurement
website: https://togetherunified.com
---
