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
  title: ''
  type: TermsOfService
  url: https://fyers.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fyers.in/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/fyers/plans/fyers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fyers-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fyers/llms/fyers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fyers-llms.txt
- group: auth
  href: https://artifacts.apis.io/fyers/well-known/fyers-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fyers-status-security.txt
- group: agent
  href: https://artifacts.apis.io/fyers/well-known/fyers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fyers-well-known.yml
- group: other
  href: https://artifacts.apis.io/fyers/hosts/fyers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fyers-hosts.yml
- group: other
  href: https://artifacts.apis.io/fyers/vendors/fyers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fyers-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fyers.in/
- group: company
  title: ''
  type: Newsroom
  url: https://fyers.in/media
- group: auth
  href: https://artifacts.apis.io/fyers/security/fyers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fyers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fyers.in
- group: docs
  title: ''
  type: APIReference
  url: https://fyers.in/api-docs
- group: operate
  title: ''
  type: Support
  url: https://fyers.in/contact-us
- group: company
  title: ''
  type: Blog
  url: https://fyers.in/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://fyers.in/pricing
- group: start
  title: ''
  type: SignUp
  url: https://signup.fyers.in
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/fyers/workspace
- group: commercial
  href: https://artifacts.apis.io/fyers/terms/fyers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fyers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fyers/privacy/fyers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fyers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fyers/eligibility/fyers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fyers-eligibility.yml
created: '2026-10-14'
description: 'Fyers is a company surfaced via the API Evangelist harvest backlog (source: tag-qc) and added to the network as a stub for full-pipeline profiling.'
image: https://assets.fyers.in/Marcom_Avatar/images/meta-image/home.jpg
layout: provider
modified: '2026-10-14'
name: Fyers
nav: Providers
network: true
overview: 'Fyers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Brokerage, and Fintech.


  Fyers'' developer surface includes API reference, support, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Fyers Plans Pricing
  plan_count: 3
  slug: fyers-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 20.6
      score: 20.7
      weight: 0.15
    base: 25.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 29.0
    catalog_earned_first_party: 12.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 23.8
  previous_composite: 25.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fyers/fyers-2026-11-03T132435.png
security:
- kind: domain-security
  name: Fyers Domain Security
  slug: fyers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fyers
tags:
- Company
- Trading
- Brokerage
- Fintech
website: https://fyers.in
---
