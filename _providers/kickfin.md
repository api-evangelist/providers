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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kickfin provides tip management software; the pricing page describes capabilities such as instant tip payouts, automated calculations, reporting, and integrations.
  name: Kickfin API
  slug: kickfin-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/kickfin/llms/kickfin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kickfin-llms.txt
- group: agent
  href: https://artifacts.apis.io/kickfin/well-known/kickfin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kickfin-well-known.yml
- group: other
  href: https://artifacts.apis.io/kickfin/hosts/kickfin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kickfin-hosts.yml
- group: other
  href: https://artifacts.apis.io/kickfin/vendors/kickfin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kickfin-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://kickfin.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kickfin.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://kickfin.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://kickfin.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/kickfin/security/kickfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kickfin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kickfin.com/
coverage:
  checked: '2026-12-05'
  detail: Pricing page provides API capabilities but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is available.
  evidence:
  - status: 200
    url: https://kickfin.com/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kickfin provides tip management software for restaurants, bars, breweries, and other hospitality venues. Their platform automates tip calculations, distributes cashless payouts instantly to employees’ bank accounts, and offers comprehensive reporting and integration with POS and payroll systems. Kickfin aims to simplify tip handling, improve financial transparency, and enhance employee satisfaction across the hospitality industry.
image: https://kickfin.com/wp-content/uploads/2022/02/Brand-Announcement-Graphic-1.jpg
layout: provider
modified: '2026-12-05'
name: Kickfin
nav: Providers
network: true
overview: 'Kickfin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Hospitality, Tip Management, and Payments.


  Kickfin''s developer surface includes support, pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Kickfin Plans Pricing
  plan_count: 0
  slug: kickfin-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 19.5
      score: 10.5
      weight: 0.15
    base: 11.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kickfin/kickfin-2026-12-08T222729.png
security:
- kind: domain-security
  name: Kickfin Domain Security
  slug: kickfin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kickfin
tags:
- Company
- Fintech
- Hospitality
- Tip Management
- Payments
website: https://kickfin.com/
---
