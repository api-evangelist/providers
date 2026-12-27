---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI-compatible API for chat completions that routes requests through Downlink, which selects and fine-tunes models to reduce latency and cost and expand rate limits. Authenticated with a Bearer Dow
  name: Downlink API
  slug: downlink-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/downlink/conventions/downlink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/downlink-conventions.yml
- group: auth
  href: https://artifacts.apis.io/downlink/authentication/downlink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/downlink-authentication.yml
- group: design
  href: https://artifacts.apis.io/downlink/lifecycle/downlink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/downlink-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/downlink/hosts/downlink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/downlink-hosts.yml
- group: build
  href: https://artifacts.apis.io/downlink/integrations/downlink-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/downlink-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/downlink/vendors/downlink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/downlink-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.docs.google.com/
- group: company
  title: ''
  type: Website
  url: https://downlink.dev/
- group: start
  title: ''
  type: SignUp
  url: https://docs.google.com/forms/d/e/1FAIpQLSc4wWfU6-5KYng-E2mEdJ2ZSQfSFChPWggS4g0bsW-sZnSv5w/viewform?usp=header
- group: start
  title: ''
  type: Login
  url: https://downlink.dev/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/downlink/
- group: other
  title: ''
  type: X
  url: https://x.com/_downlink
- group: other
  title: ''
  type: Email
  url: mailto:hello@downlink.dev
- group: auth
  href: https://artifacts.apis.io/downlink/security/downlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/downlink-domain-security.yml
created: '2026-12-15'
description: Downlink (YC W24) builds a platform that continuously improves the performance of AI applications, describing itself as "the turbo button for AI". It offers a single OpenAI-compatible API that boosts rate limits, lowers latency and cost, and raises accuracy by selecting the best models and fine-tuning them to a customer's use case. Developers point their existing OpenAI client at Downlink's base URL with a Downlink API key; access is currently by request.
image: https://downlink.dev/favicon/apple-touch-icon.png
layout: provider
modified: '2026-12-15'
name: Downlink
nav: Providers
network: true
overview: 'Downlink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Inference, and Fine-Tuning.


  Downlink''s developer surface includes authentication, documentation, signup flow, and 11 more developer resources.'
plans:
- name: Downlink Plans Pricing
  plan_count: 0
  slug: downlink-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Downlink Rate Limits
  slug: downlink-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Downlink Authentication
  slug: downlink-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Downlink Domain Security
  slug: downlink-domain-security
  summary_line: TLSv1.3
slug: downlink
tags:
- Company
- Artificial Intelligence
- LLM
- Inference
- Fine-Tuning
- Latency
- OpenAI-Compatible
- Y Combinator
website: https://downlink.dev/
---
