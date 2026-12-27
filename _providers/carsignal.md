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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at https://trycarsignal.com/docs
  name: CarSignal API
  slug: carsignal-api
artifact_total: 4
asyncapis:
- description: ''
  name: Carsignal Webhooks
  slug: carsignal-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/carsignal/plans/carsignal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carsignal-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carsignal/asyncapi/carsignal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/carsignal-webhooks.yml
- group: other
  href: https://artifacts.apis.io/carsignal/hosts/carsignal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carsignal-hosts.yml
- group: other
  href: https://artifacts.apis.io/carsignal/vendors/carsignal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carsignal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trycarsignal.com/terms
- group: operate
  title: ''
  type: Support
  url: https://trycarsignal.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trycarsignal.com/privacy
- group: start
  title: ''
  type: Login
  url: https://trycarsignal.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://trycarsignal.com/docs/what-is-carsignal
- group: auth
  href: https://artifacts.apis.io/carsignal/security/carsignal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carsignal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trycarsignal.com
- group: docs
  title: ''
  type: Documentation
  url: https://trycarsignal.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://trycarsignal.com/pricing
coverage:
  checked: '2026-12-13'
  detail: Documentation is public but no OpenAPI/AsyncAPI/GraphQL spec was found at the API host.
  evidence:
  - status: 0
    url: https://api.trycarsignal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: CarSignal provides an intelligent auto repair shop management platform that streamlines estimates, digital inspections, approvals, texting, scheduling, parts ordering, payments, bookkeeping, and AI‑driven receptionist and live‑call coaching. The SaaS solution aims to reduce administrative overhead for auto shops, improve customer communication, and integrate payment processing, all for a flat monthly fee.
layout: provider
modified: '2026-12-13'
name: CarSignal
nav: Providers
network: true
overview: 'CarSignal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Software-as-a-Service, Management, Auto Repair, and Artificial Intelligence.


  The CarSignal catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  CarSignal''s developer surface includes support, getting-started guide, documentation, pricing, and 9 more developer resources.'
plans:
- name: CarSignal Plans Pricing
  plan_count: 2
  slug: carsignal-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 7.1
  previous_composite: 31.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CarSignal Domain Security
  slug: carsignal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carsignal
tags:
- Automotive
- Software-as-a-Service
- Management
- Auto Repair
- Artificial Intelligence
website: https://www.trycarsignal.com
---
