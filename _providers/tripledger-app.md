---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
api_count: 1
apis:
- description: TripLedger API provides endpoints for managing ledgers, expenses, and travel calculations as documented.
  name: TripLedger API
  slug: tripledger-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tripledger-app/plans/tripledger-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tripledger-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tripledger-app/authentication/tripledger-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tripledger-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tripledger-app/llms/tripledger-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tripledger-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/tripledger-app/well-known/tripledger-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tripledger-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/tripledger-app/hosts/tripledger-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tripledger-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/tripledger-app/vendors/tripledger-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tripledger-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tripledger.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tripledger.app/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tripledger.app/introduction/getting-started/
- group: auth
  href: https://artifacts.apis.io/tripledger-app/security/tripledger-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripledger-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tripledger.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tripledger.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://my.tripledger.app
- group: docs
  title: ''
  type: APIReference
  url: https://my.tripledger.app
- group: company
  title: ''
  type: Blog
  url: https://tripledger.app/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://my.tripledger.app/mcp
  - status: 200
    url: https://tripledger.app/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: TripLedger provides an AI‑first travel ledger that tracks trips, calculates tax residency days, and ensures compliance with Schengen 90/180 rules for whole households. It offers a 14‑day free trial, then a lifetime license for $97, and includes features like travel cost logging, AI‑driven itinerary updates, and multi‑user household management.
image: https://tripledger.app/og-image.png
layout: provider
modified: '2026-11-27'
name: TripLedger
nav: Providers
network: true
overview: 'TripLedger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Tax Residency, Artificial Intelligence, and Schengen.


  TripLedger''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 10 more developer resources.'
plans:
- name: TripLedger Plans Pricing
  plan_count: 2
  slug: tripledger-app-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TripLedger Authentication
  slug: tripledger-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TripLedger Domain Security
  slug: tripledger-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tripledger-app
tags:
- Company
- Travel
- Tax Residency
- Artificial Intelligence
- Schengen
website: https://tripledger.app/
---
