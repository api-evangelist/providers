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
- description: Evergent provides subscription, billing, payments, and lifecycle management platform. Documentation is available at the company website.
  name: Evergent API
  slug: evergent-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/evergent/hosts/evergent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evergent-hosts.yml
- group: auth
  href: https://artifacts.apis.io/evergent/security/evergent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evergent-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: The provider's website returns HTML pages for typical OpenAPI URLs, with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://evergent.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Evergent provides a comprehensive subscription, billing, payments, and lifecycle management platform for media, sports, telco, and digital businesses. Their enterprise‑ready solution unifies subscription billing, payment processing, usage‑based charging, and revenue recognition, enabling global brands to launch, manage, and monetize subscription services at scale. Evergent emphasizes modular SaaS‑like flexibility with enterprise reliability, supporting AI‑driven churn management, customer insights, and integrated campaign tools across a planet‑scale infrastructure.
layout: provider
modified: '2026-11-29'
name: Evergent
nav: Providers
network: true
overview: Evergent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Subscription, Billing, Payments, and Software-as-a-Service.
random_paper: 24
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evergent Domain Security
  slug: evergent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evergent
tags:
- Company
- Subscription
- Billing
- Payments
- Software-as-a-Service
---
