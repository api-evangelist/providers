---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Deterministic AI agent configuration recommendations based on RPCS1 receiver dynamics.
  name: RPCS1 Agent Tuner API
  slug: rpcs1-agent-tuner-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rpcs1-dev/plans/rpcs1-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rpcs1-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rpcs1-dev/conformance/rpcs1-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rpcs1-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rpcs1-dev/llms/rpcs1-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rpcs1-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/rpcs1-dev/well-known/rpcs1-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rpcs1-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/rpcs1-dev/hosts/rpcs1-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rpcs1-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rpcs1-dev/vendors/rpcs1-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rpcs1-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/rpcs1-dev/packages/rpcs1-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/rpcs1-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/rpcs1-dev/packages/rpcs1-dev-packages.yml
  title: ''
  type: Packages
  url: packages/rpcs1-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rpcs1.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rpcs1.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://rpcs1.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://rpcs1.dev/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://rpcs1.dev/docs
- group: auth
  href: https://artifacts.apis.io/rpcs1-dev/security/rpcs1-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rpcs1-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rpcs1.dev/
created: '2026-11-24'
description: Explicit Formula is a web‑based tool that lets you write any text and instantly see multiple interpretations of it. By pasting your prompt you get alternative readings, helping you clarify intent and avoid miscommunication. The service runs entirely in the browser, requires no account, and is free to use. It targets developers, writers, and anyone who wants clearer AI‑generated output.
layout: provider
modified: '2026-11-24'
name: Explicit Formula
nav: Providers
network: true
overview: 'Explicit Formula is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Prompt, Communications, Tool, and Free.


  Explicit Formula''s developer surface includes pricing, getting-started guide, API reference, and 12 more developer resources.'
plans:
- name: Explicit Formula Plans Pricing
  plan_count: 1
  slug: rpcs1-dev-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Explicit Formula Domain Security
  slug: rpcs1-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rpcs1-dev
tags:
- Artificial Intelligence
- Prompt
- Communications
- Tool
- Free
website: https://rpcs1.dev/
---
