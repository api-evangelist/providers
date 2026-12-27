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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Kordic CRM providing leads, contacts, and integration endpoints.
  name: Kordic CRM API
  slug: crm
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kordic-io/plans/kordic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kordic-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kordic-io/conformance/kordic-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kordic-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kordic-io/llms/kordic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kordic-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kordic-io/well-known/kordic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kordic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kordic-io/hosts/kordic-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kordic-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kordic.io/terms
- group: operate
  title: ''
  type: Support
  url: https://kordic.io/support
- group: start
  title: ''
  type: SignUp
  url: https://app.kordic.io/signup
- group: auth
  title: ''
  type: Security
  url: https://kordic.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kordic.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kordic.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://kordic.io/docs
- group: company
  title: ''
  type: Blog
  url: https://kordic.io/blog/
- group: auth
  href: https://artifacts.apis.io/kordic-io/security/kordic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kordic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kordic.io/
coverage:
  checked: '2026-11-14'
  detail: Docs page at https://kordic.io/docs returns a large HTML shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://kordic.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Kordic CRM is a unified sales pipeline platform that combines lead management, WhatsApp and email integration, quoting, invoicing, and AI‑powered call briefings. Built by Diggit Software Solutions, it offers a 3‑month free trial, tiered pricing from $4.99 per user, and features such as AI pre‑call summaries, row‑level security, and multi‑channel communication to streamline sales workflows for teams of any size.
image: https://kordic.io/og/home.jpg
layout: provider
modified: '2026-11-14'
name: Kordic
nav: Providers
network: true
overview: 'Kordic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Sales Pipeline, Invoicing, Payment Tracking, and WhatsApp Integration.


  Kordic''s developer surface includes support, signup flow, pricing, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Kordic Plans Pricing
  plan_count: 3
  slug: kordic-io-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 23.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kordic-io/kordic-io-2026-12-08T223346.png
security:
- kind: domain-security
  name: Kordic Domain Security
  slug: kordic-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kordic-io
tags:
- CRM
- Sales Pipeline
- Invoicing
- Payment Tracking
- WhatsApp Integration
- AI Pre‑call Briefing
- Mobile App
- Integration
website: https://kordic.io/
---
