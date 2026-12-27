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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/scalable-cfo/security/scalable-cfo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalable-cfo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thescalablecfo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thescalablecfo.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.thescalablecfo.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.thescalablecfo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thescalablecfo.com/terms_conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thescalablecfo.com/terms_conditions/
- group: commercial
  href: https://artifacts.apis.io/scalable-cfo/terms/scalable-cfo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scalable-cfo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scalable-cfo/privacy/scalable-cfo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scalable-cfo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scalable-cfo/eligibility/scalable-cfo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scalable-cfo-eligibility.yml
created: '2026-07-17'
description: The Scalable CFO is an Abu Dhabi (ADGM) based financial-operations platform for small and medium-sized enterprises. Its MADI software delivers real-time cash-flow forecasting, "what-if" scenario simulation, bill-payment planning and invoice-collection tracking, syncing with accounting systems such as Xero and QuickBooks. Alongside the software it runs a marketplace connecting businesses to 6,300+ pre-vetted fractional CFOs and accountants for accounts cleanup, tax compliance, margin optimization and fundraising readiness. The Scalable CFO is a 500 Global portfolio company. As of this enrichment pass no public API, developer portal, or developer documentation is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scalable-cfo.png
layout: provider
modified: '2026-07-21'
name: Scalable CFO
nav: Providers
network: true
overview: 'Scalable CFO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Fintech, CFO, and Cash Flow.


  Scalable CFO''s developer surface includes pricing, signup flow, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scalable-cfo/scalable-cfo-2026-09-02T154538.png
security:
- kind: domain-security
  name: Scalable CFO Domain Security
  slug: scalable-cfo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scalable-cfo
tags:
- Company
- Finance
- Fintech
- CFO
- Cash Flow
- Forecasting
- Accounting
- Small Business
- Marketplace
website: https://thescalablecfo.com
---
