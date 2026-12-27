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
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MESS API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MESS API
  slug: mess-fyi-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mess-fyi/plans/mess-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mess-fyi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mess-fyi/rules/mess-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/mess-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/mess-fyi/vocabulary/mess-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mess-fyi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mess-fyi/conformance/mess-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mess-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mess-fyi/llms/mess-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mess-fyi-llms.txt
- group: agent
  href: https://artifacts.apis.io/mess-fyi/well-known/mess-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mess-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/mess-fyi/hosts/mess-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mess-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/mess-fyi/vendors/mess-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mess-fyi-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mess.fyi/login
- group: auth
  href: https://artifacts.apis.io/mess-fyi/security/mess-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mess-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mess.fyi/
- group: docs
  title: ''
  type: Documentation
  url: https://mess.fyi/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mess.fyi/api/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://mess.fyi/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://mess.fyi/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mess.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mess.fyi/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mess.fyi/api/mcp
  - status: 200
    url: https://mess.fyi/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MESS is a developer‑focused ledger service that tracks service‑account ownership across projects. It logs accounts automatically via coding agents, provides searchable insights, and alerts when accounts need attention, such as expiring domains or orphaned resources. The platform offers a free tier for up to 20 accounts and paid plans for solo and team use, integrating with tools like Claude Code, Cursor, and Codex.
image: https://mess.fyi/og.png
layout: provider
modified: '2026-11-18'
name: MESS
nav: Providers
network: true
overview: 'MESS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Service Accounts, Ledger, Monitoring, and Open Source.


  The MESS catalog on APIs.io includes 1 Spectral governance ruleset.


  MESS''s developer surface includes documentation, API reference, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: MESS Plans Pricing
  plan_count: 3
  slug: mess-fyi-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: MESS API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: mess-fyi-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 24.4
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mess-fyi/mess-fyi-2026-12-08T230843.png
security:
- kind: domain-security
  name: MESS Domain Security
  slug: mess-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mess-fyi
tags:
- Developer Tools
- Service Accounts
- Ledger
- Monitoring
- Open Source
website: https://mess.fyi/
---
