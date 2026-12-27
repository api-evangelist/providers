---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.collective.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.collective.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.collective.com/plans-and-pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.collective.com/plans-and-pricing
- group: start
  title: ''
  type: Login
  url: https://app.collective.com/
- group: company
  title: ''
  type: Blog
  url: https://www.collective.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.collective.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.collective.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.collective.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.collective.com/
- group: auth
  href: https://artifacts.apis.io/collective/security/collective-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collective-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/collective/terms/collective-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collective-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collective/privacy/collective-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collective-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collective/compliance/collective-compliance.yml
  title: ''
  type: Attestations
  url: compliance/collective-compliance.yml
- group: other
  href: https://artifacts.apis.io/collective/eligibility/collective-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collective-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collective/ai-preferences/collective-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collective-ai-preferences.yml
created: '2026-07-17'
description: Collective is an all-in-one financial back-office platform built for self-employed entrepreneurs, solopreneurs, and businesses-of-one. It bundles S Corp formation and election, bookkeeping, payroll (as a Gusto partner), business and personal tax preparation and filing, quarterly tax planning, and a dedicated accounting team into a single membership. Roughly 12,000 members use Collective to optimize self-employment taxes, with members reporting average annual business-tax savings around $10,000. Collective is a private fintech company backed by General Catalyst, Kindred Ventures, and QED Investors. It currently exposes no public developer API, SDK, or documentation surface; this profile captures its public web, security, and compliance footprint for the API Evangelist network.
image: https://www.collective.com/_next/static/media/opengraph-image.22d22c62.png
layout: provider
modified: '2026-10-06'
name: Collective
nav: Providers
network: true
overview: 'Collective is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Tax, and Payroll.


  Collective''s developer surface includes pricing, signup flow, engineering blog, support, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/collective/collective-2026-07-25T210045.png
security:
- kind: domain-security
  name: Collective Domain Security
  slug: collective-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Collective Trust Center
  slug: collective-trust-center
  summary_line: trust center published
slug: collective
tags:
- Company
- Fintech
- Accounting
- Tax
- Payroll
- Bookkeeping
- Self-Employed
- Financial Services
- Small Business
website: https://www.collective.com/
---
