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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/angel-co/well-known/angel-co-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angel-co-status-security.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://wellfound.com/recruit/pricing
- group: commercial
  href: https://artifacts.apis.io/angel-co/plans/angel-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/angel-co-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/angel-co/well-known/angel-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angel-co-security.txt
- group: agent
  href: https://artifacts.apis.io/angel-co/well-known/angel-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angel-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/angel-co/hosts/angel-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/angel-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/angel-co/vendors/angel-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/angel-co-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wellfound.com
- group: start
  title: ''
  type: Login
  url: https://wellfound.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.wellfound.com/collection/415-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.wellfound.com/
- group: auth
  href: https://artifacts.apis.io/angel-co/security/angel-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angel-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellfound.com
- group: company
  title: ''
  type: Blog
  url: https://wellfound.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellfound.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellfound.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://wellfound.com/contact
- group: commercial
  href: https://artifacts.apis.io/angel-co/terms/angel-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/angel-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/angel-co/privacy/angel-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/angel-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/angel-co/eligibility/angel-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/angel-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/angel-co/ai-preferences/angel-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/angel-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/angel-co/data-license/angel-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/angel-co-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://wellfound.com/api/mcp
  - status: 403
    url: https://angel.co/mcp
  - status: 200
    url: https://angel.co
  reason: partner-login
  state: gated
created: '2026-10-25'
description: AngelList, now operating as Wellfound, is a platform that connects startups with investors and talent. It offers job listings, fundraising tools, and a network for founders and investors to discover opportunities. The service provides APIs for accessing startup data, job postings, and investor information, supporting integration with third‑party applications and services.
image: https://reach.wellfound.com/assets/marketing/og/homepage-2fb80e2936cb06211fa7702e4b089510c772d1b887166b884b4720f73445e875.png
layout: provider
modified: '2026-10-25'
name: AngelList
nav: Providers
network: true
overview: 'AngelList is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Startups, Recruiting, Job Board, Venture Capital, and Platform.


  AngelList''s developer surface includes pricing, getting-started guide, documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: AngelList Plans Pricing
  plan_count: 7
  slug: angel-co-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 29.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.07
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 23.8
  previous_composite: 31.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/angel-co/angel-co-2026-11-03T120839.png
security:
- kind: domain-security
  name: AngelList Domain Security
  slug: angel-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: angel-co
tags:
- Startups
- Recruiting
- Job Board
- Venture Capital
- Platform
website: https://wellfound.com
---
