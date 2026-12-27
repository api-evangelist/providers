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
- group: company
  title: ''
  type: Website
  url: https://floatme.com
- group: company
  title: ''
  type: Blog
  url: https://floatme.com/blog
- group: operate
  title: ''
  type: Support
  url: https://floatme.zendesk.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floatme.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://floatme.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/floatme/security/floatme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floatme-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/floatme/terms/floatme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/floatme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/floatme/privacy/floatme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/floatme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/floatme/eligibility/floatme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/floatme-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/floatme/data-license/floatme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/floatme-data-license.yml
created: '2026-07-17'
description: FloatMe is a US fintech app offering interest-free cash advances ("Floats") to help members bridge income gaps between paychecks — new eligible members can request up to $50 and existing members up to $100, with no credit check and no reporting to credit bureaus. Beyond advances, FloatMe provides spending tracking and insights, low-balance alerts to help avoid overdraft fees, income and cash-flow forecasting, and an exclusive marketplace of deals on everyday essentials. The service runs on a $4.99/month membership, with optional instant-transfer fees. FloatMe operates a consumer mobile app and website; it does not currently publish a public developer API, SDKs, or API documentation.
image: https://cdn.prod.website-files.com/691f56a3269093c75f63da3f/693c8ecf19e9f987f2a5e386_og-graph.png
layout: provider
modified: '2026-07-19'
name: FloatMe
nav: Providers
network: true
overview: 'FloatMe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cash Advance, Personal Finance, and Banking.


  FloatMe''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/floatme/floatme-2026-07-25T214810.png
security:
- kind: domain-security
  name: FloatMe Domain Security
  slug: floatme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: floatme
tags:
- Company
- Fintech
- Cash Advance
- Personal Finance
- Banking
- Financial Wellness
- Consumer
website: https://floatme.com
---
