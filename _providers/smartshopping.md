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
  href: https://artifacts.apis.io/smartshopping/hosts/smartshopping-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartshopping-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartshopping/vendors/smartshopping-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smartshopping-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartshopping.ai/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/smartshopping/security/smartshopping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartshopping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartshopping.ai
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: error
    url: https://api.smartshopping.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Smartshopping provides a subscription‑based SDK that integrates into shopping browser extensions and mobile apps to recover lost affiliate commissions and increase checkout conversions. Their platform automatically applies coupons, protects against double‑dipping, and notifies users of expired offers, delivering up to 35% more revenue for merchants. Founded over a decade ago, Smartshopping serves ecommerce partners with custom development services and a SaaS solution that streamlines the checkout experience.
layout: provider
modified: '2026-12-21'
name: Smartshopping
nav: Providers
network: true
overview: Smartshopping is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, SDK, Affiliate Marketing, and Checkout Optimization.
random_paper: 23
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.42
      facet: regulatory
      mean: 19.5
      score: 3.4
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smartshopping Domain Security
  slug: smartshopping-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smartshopping
tags:
- Company
- E-Commerce
- SDK
- Affiliate Marketing
- Checkout Optimization
website: https://www.smartshopping.ai
---
