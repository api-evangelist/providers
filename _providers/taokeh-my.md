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
- description: Taokeh provides accounting, e‑invoice and payroll solutions via a REST API documented on their guides page.
  name: Taokeh API
  slug: taokeh-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/taokeh-my/plans/taokeh-my-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taokeh-my-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/taokeh-my/security/taokeh-my-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/taokeh-my-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/taokeh-my/llms/taokeh-my-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taokeh-my-llms.txt
- group: auth
  href: https://artifacts.apis.io/taokeh-my/well-known/taokeh-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taokeh-my-security.txt
- group: agent
  href: https://artifacts.apis.io/taokeh-my/well-known/taokeh-my-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taokeh-my-well-known.yml
- group: other
  href: https://artifacts.apis.io/taokeh-my/hosts/taokeh-my-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taokeh-my-hosts.yml
- group: other
  href: https://artifacts.apis.io/taokeh-my/vendors/taokeh-my-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taokeh-my-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://taokeh.my/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taokeh.my/terms
- group: operate
  title: ''
  type: Support
  url: https://taokeh.my/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taokeh.my/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://taokeh.my/pricing
- group: start
  title: ''
  type: Login
  url: https://taokeh.my/login
- group: docs
  title: ''
  type: Documentation
  url: https://taokeh.my/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://taokeh.my/playbooks/ai-bookkeeper-setup-malaysia
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Taokeh
- group: auth
  href: https://artifacts.apis.io/taokeh-my/security/taokeh-my-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taokeh-my-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taokeh-my/security/taokeh-my-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taokeh-my-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taokeh.my/
coverage:
  detail: Provider documentation at https://taokeh.my/guides contains no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://taokeh.my/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Taokeh provides accounting, e‑invoice and payroll solutions for Malaysian SMEs. The SaaS platform automates bookkeeping, AI‑driven document scanning, invoicing, and statutory payroll processing (EPF, SOCSO, EIS, PCB). It offers a 14‑day free trial, tiered pricing starting at RM45/month, and integrations with popular e‑commerce and AI assistants. The service targets small businesses seeking cloud‑based financial management with compliance support.
image: https://taokeh.my/og-image.png?v=20260809
layout: provider
modified: '2026-11-26'
name: Taokeh
nav: Providers
network: true
overview: 'Taokeh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Payroll, E-invoice, SME Software, and Marketplace Integration.


  Taokeh''s developer surface includes support, pricing, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Taokeh Plans Pricing
  plan_count: 14
  slug: taokeh-my-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 18.8
      score: 32.0
      weight: 0.15
    base: 28.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 30.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taokeh Domain Security
  slug: taokeh-my-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taokeh Vulnerability Disclosure
  slug: taokeh-my-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taokeh-my
tags:
- Accounting
- Payroll
- E-invoice
- SME Software
- Marketplace Integration
website: https://taokeh.my/
---
