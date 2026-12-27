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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Ficiel AI-powered inbox platform
  name: Ficiel API
  slug: ficiel-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ficiel-io/plans/ficiel-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ficiel-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ficiel-io/llms/ficiel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ficiel-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ficiel-io/well-known/ficiel-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ficiel-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ficiel-io/hosts/ficiel-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ficiel-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ficiel-io/vendors/ficiel-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ficiel-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ficiel.io/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ficiel.io/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.ficiel.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://ficiel.io/en/help/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ficiel.io/changelog
- group: auth
  href: https://artifacts.apis.io/ficiel-io/security/ficiel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ficiel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ficiel.io/
- group: company
  title: ''
  type: Blog
  url: https://ficiel.io/blog
- group: operate
  title: ''
  type: Support
  url: https://ficiel.io/aide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abraham-rajoelina
- group: commercial
  title: ''
  type: Pricing
  url: https://ficiel.io/#tarifs
coverage:
  checked: '2026-11-07'
  detail: Provider documentation is HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://ficiel.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: Ficiel is an AI-powered inbox for coaches and setters that surfaces old Instagram, WhatsApp and LinkedIn conversations for follow‑up, drafts messages, and requires human validation before sending. It offers subscription plans, integrates with AI assistants via MCP, and emphasizes compliance with GDPR and human‑centric outreach.
image: https://ficiel.io/assets/images/ficiel-logo-512.png
layout: provider
modified: '2026-11-07'
name: Ficiel
nav: Providers
network: true
overview: 'Ficiel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Messaging, Sales, Coaching, and Automation.


  Ficiel''s developer surface includes getting-started guide, changelog, engineering blog, support, pricing, and 11 more developer resources.'
plans:
- name: Ficiel Plans Pricing
  plan_count: 4
  slug: ficiel-io-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ficiel Domain Security
  slug: ficiel-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ficiel-io
tags:
- Artificial Intelligence
- Messaging
- Sales
- Coaching
- Automation
website: https://ficiel.io/
---
