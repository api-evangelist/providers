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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/amulet/security/amulet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amulet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/amulet/plans/amulet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amulet-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://amulet.so/articles
- group: company
  title: ''
  type: Website
  url: https://amulet.so
- group: commercial
  title: ''
  type: Pricing
  url: https://amulet.so/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amulet.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amulet.so/privacy
- group: start
  title: ''
  type: Login
  url: https://app.amulet.so
- group: start
  title: ''
  type: Demo
  url: https://calendly.com/varun-amulet/30min
created: '2026-07-17'
description: Amulet is an agentic AI platform for post-sales and customer success teams, backed by Y Combinator (Summer 2026). It connects to a company's existing stack — CRM, support desk, product analytics, calls, and email — reads every ticket, call, and usage trend across the entire book of business, and puts AI agents to work monitoring account health and surfacing risk, renewal, expansion, and adoption signals with the supporting evidence attached. Teams can ask natural-language questions about any account (in-app or from Slack), deploy scheduled agents from templates for renewals, onboarding, and QBRs, and audit every agent run, with anything customer-facing held for human approval. As of this profile Amulet does not publish a public developer API, SDKs, or API documentation; this record captures the company's public web surface (product, pricing, legal) as a network stub.
image: https://amulet.so/amulet-mark.png
layout: provider
modified: '2026-10-06'
name: Amulet
nav: Providers
network: true
overview: 'Amulet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Success, Post-Sales, Artificial Intelligence, and AI Agents.


  Amulet''s developer surface includes engineering blog, pricing, and 7 more developer resources.'
plans:
- name: Amulet Plans Pricing
  plan_count: 3
  slug: amulet-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 6
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amulet/amulet-2026-10-11T141826.png
security:
- kind: domain-security
  name: Amulet Domain Security
  slug: amulet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amulet
tags:
- Company
- Customer Success
- Post-Sales
- Artificial Intelligence
- AI Agents
- Customer Retention
- Churn Prevention
- Revenue Expansion
- Software-as-a-Service
website: https://amulet.so
---
