---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stas-run/plans/stas-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stas-run-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/stas-run/authentication/stas-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stas-run-authentication.yml
- group: agent
  href: https://artifacts.apis.io/stas-run/llms/stas-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stas-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/stas-run/well-known/stas-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stas-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/stas-run/hosts/stas-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stas-run-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://stas.run/en/press
- group: start
  title: ''
  type: Login
  url: https://stas.run/login
- group: start
  title: ''
  type: GettingStarted
  url: https://stas.run/en/about
- group: auth
  href: https://artifacts.apis.io/stas-run/security/stas-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stas-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stas.run/
- group: docs
  title: ''
  type: Documentation
  url: https://stas.run/about
- group: docs
  title: ''
  type: APIReference
  url: https://stas.run/api/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stas.run/privacy
coverage:
  checked: '2026-11-27'
  detail: No machine‑readable API contract was found; the API reference URL https://stas.run/api redirects (307) and provides no OpenAPI or other spec.
  evidence:
  - status: 307
    url: https://stas.run/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: STAS (Smart Training Assistant) provides AI‑driven workout planning and analysis for endurance athletes. By connecting popular sports watches such as Garmin, COROS, Polar, Suunto, Huawei, and Amazfit, STAS aggregates training data and feeds it to large language models like ChatGPT and Claude. Users can chat with the AI to get personalized training plans, track progress, and sync schedules to calendars and watch devices. The platform emphasizes privacy, allowing users to control data sharing while leveraging AI insights to improve performance.
image: https://stas.run/images/opengraph.jpg
layout: provider
modified: '2026-11-25'
name: STAS
nav: Providers
network: true
overview: 'STAS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fitness, Training, and Wearables.


  STAS''s developer surface includes authentication, getting-started guide, documentation, API reference, and 9 more developer resources.'
plans:
- name: STAS Plans Pricing
  plan_count: 1
  slug: stas-run-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.0
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: STAS Authentication
  slug: stas-run-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: STAS Domain Security
  slug: stas-run-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stas-run
tags:
- Company
- Artificial Intelligence
- Fitness
- Training
- Wearables
website: https://stas.run/
---
