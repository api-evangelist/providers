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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cone/plans/cone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cone-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cone/well-known/cone-updates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cone-updates-security.txt
- group: agent
  href: https://artifacts.apis.io/cone/well-known/cone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cone-well-known.yml
- group: other
  href: https://artifacts.apis.io/cone/hosts/cone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cone-hosts.yml
- group: other
  href: https://artifacts.apis.io/cone/vendors/cone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cone-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcone.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.getcone.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcone.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://getcone.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://getcone.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getcone.io/
- group: auth
  href: https://artifacts.apis.io/cone/security/cone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcone.io
coverage:
  checked: '2026-12-15'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://getcone.io/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Cone automates proposals, billing and payments in a single platform for accounting and professional service firms. It provides work management software that streamlines client engagements, invoicing, and project tracking, helping firms improve efficiency and client experience.
layout: provider
modified: '2026-12-14'
name: Cone
nav: Providers
network: true
overview: 'Cone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Proposals, Billing, Payments, Practice Management, and Accounting Software.


  Cone''s developer surface includes support, pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Cone Plans Pricing
  plan_count: 16
  slug: cone-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 19.5
      score: 14.4
      weight: 0.15
    base: 20.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cone Domain Security
  slug: cone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cone
tags:
- Proposals
- Billing
- Payments
- Practice Management
- Accounting Software
- Professional Services
website: https://www.getcone.io
---
