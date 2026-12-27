---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Liro provides a library of React UI components for AI products, with documentation hosted at liro.dev.
  name: Liro API
  slug: liro-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/layropro-com/plans/layropro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layropro-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/layropro-com/changelog/layropro-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/layropro-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/layropro-com/llms/layropro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layropro-com-llms.txt
- group: other
  href: https://artifacts.apis.io/layropro-com/hosts/layropro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layropro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/layropro-com/vendors/layropro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layropro-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liro.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liro.dev/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://liro.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://liro.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://liro.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://liro.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://liro.dev/screens/onboarding
- group: auth
  href: https://artifacts.apis.io/layropro-com/security/layropro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layropro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layropro.com/
coverage:
  checked: '2026-11-15'
  detail: Documentation at https://liro.dev is a JavaScript‑rendered single‑page app with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 404
    url: https://liro.dev/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Layropro provides a library of React UI components tailored for AI-driven applications and SaaS dashboards. The platform offers both free and premium component collections, detailed documentation, and an MCP integration that enables agents to install components directly into projects. Founded to simplify UI development for AI products, Layropro hosts its components on the liro.dev domain and maintains an open-source repository for community contributions.
image: https://liro.dev/opengraph-image.jpg?ad37d9e949f9806e
layout: provider
modified: '2026-11-15'
name: Layropro
nav: Providers
network: true
overview: 'Layropro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, UI, React, Components, and Software-as-a-Service.


  Layropro''s developer surface includes changelog, pricing, documentation, getting-started guide, and 10 more developer resources.'
plans:
- name: Layropro Plans Pricing
  plan_count: 7
  slug: layropro-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.73
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 23.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layropro-com/layropro-com-2026-12-08T224057.png
security:
- kind: domain-security
  name: Layropro Domain Security
  slug: layropro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layropro-com
tags:
- Artificial Intelligence
- UI
- React
- Components
- Software-as-a-Service
website: https://layropro.com/
---
