---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Provides API for Meter Feeder services as described on the pricing page.
  name: Meter Feeder API
  slug: meter-feeder-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/meter-feeder/plans/meter-feeder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meter-feeder-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/meter-feeder/hosts/meter-feeder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meter-feeder-hosts.yml
- group: other
  href: https://artifacts.apis.io/meter-feeder/vendors/meter-feeder-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meter-feeder-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meterfeeder.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meterfeeder.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meterfeeder.com/pricing/pricing-3
- group: other
  title: ''
  type: Leadership
  url: https://www.meterfeeder.com/company/team
- group: company
  title: ''
  type: Blog
  url: https://www.meterfeeder.com/blog
- group: auth
  href: https://artifacts.apis.io/meter-feeder/security/meter-feeder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meter-feeder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.meterfeeder.com
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec found on api.meterfeeder.com or docs host.
  evidence:
  - status: 404
    url: https://api.meterfeeder.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Meter Feeder provides a platform for paying parking tickets and managing parking payments. The service offers an easy‑to‑use web interface where drivers can pay for street parking, receive notifications, and view payment history. It targets individuals, fleets, and municipalities, emphasizing a seamless digital experience for urban mobility. The company, backed by Y‑Combinator, positions itself as a modern solution for parking payment automation and compliance.
image: https://cdn.prod.website-files.com/60749c07d05922863eae5e3b/611564773badf2377ef18523_preview-logo.png
layout: provider
modified: '2026-12-21'
name: Meter Feeder
nav: Providers
network: true
overview: 'Meter Feeder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Parking, Payments, Urban Mobility, and Software-as-a-Service.


  Meter Feeder''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Meter Feeder Plans Pricing
  plan_count: 3
  slug: meter-feeder-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 16.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meter Feeder Domain Security
  slug: meter-feeder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meter-feeder
tags:
- Company
- Parking
- Payments
- Urban Mobility
- Software-as-a-Service
website: http://www.meterfeeder.com
---
