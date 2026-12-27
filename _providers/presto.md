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
- group: company
  title: ''
  type: Website
  url: https://www.prestocharging.com
- group: company
  title: ''
  type: Blog
  url: https://www.prestocharging.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prestocharging.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prestocharging.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prestocharging/
- group: auth
  href: https://artifacts.apis.io/presto/security/presto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presto-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/presto/well-known/presto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/presto-well-known.yml
- group: design
  href: https://artifacts.apis.io/presto/conformance/presto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/presto-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/presto/terms/presto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/presto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/presto/privacy/presto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/presto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/presto/eligibility/presto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/presto-eligibility.yml
created: '2026-07-17'
description: Presto Charging (Presto) is an electric-vehicle charging platform that aggregates access to 180,000+ public chargers across 20+ North American networks — including EVgo, ChargePoint, Blink, BP Pulse, and Flo — behind a single mobile app, payment method, and account. For drivers it offers price comparison, real-time charger availability, and a unified charging experience on iOS and Android. For fleets and enterprises it delivers charge management, granular usage data, and white-label products so operators can "manage charging like they manage fuel." For charging networks it drives utilization and station profitability. Presto exposes OCPI-compliant, mobile-first APIs and SDKs so fleet-solution and mobility partners can embed public charging — including Plug and Charge and Autocharge — under their own brand. Backed by Union Square Ventures.
image: https://cdn.prod.website-files.com/64c2545f1c07c2ceb39fa167/64d49910a80bf956071d9837_icon_256.png
layout: provider
modified: '2026-07-20'
name: Presto
nav: Providers
network: true
overview: 'Presto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Electric Vehicles, Mobility, and Charging Networks.


  Presto''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.2
      score: 13.0
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/presto/presto-2026-09-02T151949.png
security:
- kind: domain-security
  name: Presto Domain Security
  slug: presto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: presto
tags:
- Company
- EV Charging
- Electric Vehicles
- Mobility
- Charging Networks
- Fleet Management
- OCPI
- Payments
- White Label
website: https://www.prestocharging.com
---
