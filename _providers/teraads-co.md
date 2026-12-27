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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/teraads-co/plans/teraads-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teraads-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/teraads-co/llms/teraads-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teraads-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/teraads-co/well-known/teraads-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teraads-co-security.txt
- group: agent
  href: https://artifacts.apis.io/teraads-co/well-known/teraads-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teraads-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/teraads-co/hosts/teraads-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teraads-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/teraads-co/vendors/teraads-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teraads-co-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://teraads.co/status
- group: auth
  title: ''
  type: Security
  url: https://teraads.co/connect/security
- group: start
  title: ''
  type: Login
  url: https://teraads.co/login
- group: auth
  href: https://artifacts.apis.io/teraads-co/security/teraads-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teraads-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teraads-co/security/teraads-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teraads-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teraads.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://teraads.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://teraads.co/blog
- group: operate
  title: ''
  type: Support
  url: https://teraads.co/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teraads.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teraads.co/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://teraads.co/mcp
  - status: 200
    url: https://teraads.co/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Tera Ads provides an AI‑powered ad management platform that integrates directly with Shopify stores to analyze ad spend, calculate real profit, and automate campaign optimization. Users can upload Meta, Google, or Shopify export data, run free store audits, and receive actionable insights such as true ROAS, POAS, and break‑even analysis. The service includes AI workflows, benchmark comparisons, and tools like CAPI payload validation and pixel verification, all accessible via a macOS app and web interface.
image: https://teraads.co/opengraph-image
layout: provider
modified: '2026-11-26'
name: Tera Ads
nav: Providers
network: true
overview: 'Tera Ads is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Shopify, Artificial Intelligence, Meta Ads, and Google Ads.


  Tera Ads'' developer surface includes pricing, engineering blog, support, and 14 more developer resources.'
plans:
- name: Tera Ads Plans Pricing
  plan_count: 5
  slug: teraads-co-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 24.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tera Ads Domain Security
  slug: teraads-co-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Tera Ads Vulnerability Disclosure
  slug: teraads-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teraads-co
tags:
- Shopify
- Artificial Intelligence
- Meta Ads
- Google Ads
website: https://teraads.co/
---
