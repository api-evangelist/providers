---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: API documented at the guides section, but no machine‑readable contract was found.
  name: ParameterFit API
  slug: parameterfit-api
artifact_total: 4
asyncapis:
- description: ''
  name: Parameterfit Com Webhooks
  slug: parameterfit-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/parameterfit-com/plans/parameterfit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parameterfit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parameterfit-com/asyncapi/parameterfit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parameterfit-com-webhooks.yml
- group: other
  href: https://artifacts.apis.io/parameterfit-com/hosts/parameterfit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parameterfit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parameterfit-com/vendors/parameterfit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parameterfit-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://parameterfit.com/press/
- group: auth
  href: https://artifacts.apis.io/parameterfit-com/security/parameterfit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parameterfit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parameterfit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://parameterfit.com/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://parameterfit.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parameterfit.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parameterfit.com/legal/terms/
- group: start
  title: ''
  type: GettingStarted
  url: https://parameterfit.com/why/
- group: operate
  title: ''
  type: Support
  url: https://parameterfit.com/faq/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec was discovered on any host.
  evidence:
  - status: 0
    url: https://api.parameterfit.com/openapi.json
  - status: 404
    url: https://parameterfit.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: ParameterFit is an AI‑powered personal training app that plans workouts, logs sessions, and adapts routines via iPhone and Apple Watch integration. Users connect their preferred AI assistants (Claude, ChatGPT, Gemini, etc.) and the app writes detailed set, segment, and rest‑day plans directly into their device. The service operates without accounts, storing data only in the user’s iCloud, and offers a $1/month subscription for AI connectivity while the core app remains free. It emphasizes privacy, no data collection, and easy revocation of AI connections.
image: https://parameterfit.com/img/og-default.png
layout: provider
modified: '2026-11-20'
name: ParameterFit
nav: Providers
network: true
overview: 'ParameterFit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fitness, Personal Training, and iOS.


  The ParameterFit catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ParameterFit''s developer surface includes documentation, pricing, getting-started guide, support, and 9 more developer resources.'
plans:
- name: ParameterFit Plans Pricing
  plan_count: 1
  slug: parameterfit-com-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 30.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ParameterFit Domain Security
  slug: parameterfit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parameterfit-com
tags:
- Company
- Artificial Intelligence
- Fitness
- Personal Training
- iOS
website: https://parameterfit.com/
---
