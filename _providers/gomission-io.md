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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gomission-io/plans/gomission-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gomission-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gomission-io/llms/gomission-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gomission-io-llms.txt
- group: other
  href: https://artifacts.apis.io/gomission-io/hosts/gomission-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gomission-io-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gomission.io/press/
- group: start
  title: ''
  type: Login
  url: https://gomission.io/login
- group: auth
  href: https://artifacts.apis.io/gomission-io/security/gomission-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gomission-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gomission.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gomission.io/docs.html
- group: commercial
  title: ''
  type: Pricing
  url: https://gomission.io/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gomission.io/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gomission.io/privacy-policy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gomission.io/builders.html
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documentation site.
  evidence:
  - status: 200
    url: https://gomission.io/builders.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Mission provides a local-first execution system that enables teams to focus on building software locally before scaling to hosted agents, integrations, collaboration, and approval‑gated execution with Mission Pro. The platform offers a free open‑source Focus app, customizable workflows, and a secure, governed environment for running tasks, handling data, and managing approvals, targeting developers and enterprises seeking controlled, auditable automation.
image: https://gomission.io/mission-control-instrument.png
layout: provider
modified: '2026-11-10'
name: Mission
nav: Providers
network: true
overview: 'Mission is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Focus, Collaboration, and Open Source.


  Mission''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Mission Plans Pricing
  plan_count: 3
  slug: gomission-io-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gomission-io/gomission-io-2026-12-08T212833.png
security:
- kind: domain-security
  name: Mission Domain Security
  slug: gomission-io-domain-security
  summary_line: TLSv1.3
slug: gomission-io
tags:
- Focus
- Collaboration
- Open Source
website: https://gomission.io/
---
