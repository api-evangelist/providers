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
- description: Kuuhaku provides a living architecture documentation service with a developer portal at /docs. No machine‑readable contract was found; the docs are rendered as HTML via a JavaScript framework.
  name: Kuuhaku API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kuuhaku-dev/plans/kuuhaku-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kuuhaku-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kuuhaku-dev/llms/kuuhaku-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuuhaku-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/kuuhaku-dev/hosts/kuuhaku-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kuuhaku-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kuuhaku.dev/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kuuhaku.dev/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://kuuhaku.dev/pricing.html
- group: start
  title: ''
  type: Login
  url: https://app.kuuhaku.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://app.kuuhaku.dev/docs
- group: auth
  href: https://artifacts.apis.io/kuuhaku-dev/security/kuuhaku-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuuhaku-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kuuhaku.dev/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.kuuhaku.dev/mcp
  - status: 200
    url: https://kuuhaku.dev/
  reason: partner-login
  state: gated
created: '2026-11-14'
description: Kuuhaku provides a service that reads your repositories and automatically generates service maps and architecture diagrams. It visualizes HTTP routes, gRPC calls, queues, and shared databases, linking each to the corresponding file and line in your code. Features include pull‑request checks, MCP integration, and C4 model export, helping teams understand and maintain complex microservice ecosystems.
image: https://kuuhaku.dev/img/og-en.png
layout: provider
modified: '2026-11-14'
name: Kuuhaku
nav: Providers
network: true
overview: 'Kuuhaku is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Service Mapping, Architecture, Microservices, and DevOps.


  Kuuhaku''s developer surface includes pricing, documentation, and 8 more developer resources.'
plans:
- name: Kuuhaku Plans Pricing
  plan_count: 3
  slug: kuuhaku-dev-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kuuhaku-dev/kuuhaku-dev-2026-12-08T223634.png
security:
- kind: domain-security
  name: Kuuhaku Domain Security
  slug: kuuhaku-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kuuhaku-dev
tags:
- Company
- Service Mapping
- Architecture
- Microservices
- DevOps
website: https://kuuhaku.dev/
---
