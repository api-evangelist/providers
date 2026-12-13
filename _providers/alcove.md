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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/alcove/plans/alcove-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alcove-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/alcove/security/alcove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alcove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alcove.co
- group: commercial
  title: ''
  type: Pricing
  url: https://alcove.co/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.alcove.co/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alcove.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alcove.co/privacy/
- group: commercial
  href: https://artifacts.apis.io/alcove/terms/alcove-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alcove-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alcove/privacy/alcove-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alcove-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alcove/eligibility/alcove-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alcove-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alcove/ai-preferences/alcove-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alcove-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alcove/data-license/alcove-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alcove-data-license.yml
created: '2026-07-17'
description: Alcove is an AI-powered procurement and project management platform built for interior designers, contractors, event planners, and purchasing agents. It consolidates product details, quotes, financials, and order tracking into a single hub, automatically tracking orders across vendors and projects, managing tasks and timelines, calculating profitability and markups, and offering a purchasing service with Designer Net discounts. An AI assistant surfaces financial insights, suggests markups, reviews approvals, and powers filtering. Alcove is a Menlo Ventures portfolio company. As of this enrichment pass it publishes a marketing site and web application but no public API, developer documentation, or SDKs.
image: https://www.alcove.co/assets/alcove-og-image.jpeg
layout: provider
modified: '2026-07-17'
name: Alcove
nav: Providers
network: true
overview: 'Alcove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Project Management, Interior Design, and Purchasing.


  Alcove''s developer surface includes pricing, signup flow, and 10 more developer resources.'
plans:
- name: Alcove Plans Pricing
  plan_count: 2
  slug: alcove-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alcove/alcove-2026-07-25T195548.png
security:
- kind: domain-security
  name: Alcove Domain Security
  slug: alcove-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: alcove
tags:
- Company
- Procurement
- Project Management
- Interior Design
- Purchasing
- Order Tracking
- Artificial Intelligence
- Software-as-a-Service
website: https://alcove.co
---
