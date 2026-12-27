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
- description: EchoPay provides payment processing APIs, but no public documentation or machine‑readable contract was found.
  name: EchoPay API
  slug: echopay-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/echo-payment-systems/hosts/echo-payment-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/echo-payment-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/echo-payment-systems/vendors/echo-payment-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/echo-payment-systems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/echo-payment-systems/security/echo-payment-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echo-payment-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/echo-payment-systems_stock/
coverage:
  checked: '2026-11-30'
  detail: Landing page is a JavaScript‑rendered waitlist site with no machine‑readable API docs.
  evidence:
  - status: 200
    url: https://www.echopay.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: 'EchoPay is a payment systems provider that was initially identified through the API Evangelist harvest backlog (source: secondary-market). Public information about the company is limited, and no official website could be located during profiling. The company is presumed to offer APIs for processing payments, integrating with merchant platforms, and managing transaction workflows, typical of fintech service providers. Further details about its services, documentation, and endpoints remain to be discovered.'
layout: provider
modified: '2026-11-30'
name: EchoPay
nav: Providers
network: true
overview: EchoPay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and Integration.
random_paper: 23
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EchoPay Domain Security
  slug: echo-payment-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: echo-payment-systems
tags:
- Company
- Payments
- Fintech
- Integration
website: https://forgeglobal.com/echo-payment-systems_stock/
---
