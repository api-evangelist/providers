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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://liveflow.com
- group: commercial
  title: ''
  type: Pricing
  url: https://liveflow.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://liveflow.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.liveflow.io/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveflow.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveflow.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/liveflow/security/liveflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liveflow-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.liveflow.com/
- group: auth
  href: https://artifacts.apis.io/liveflow/security/liveflow-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/liveflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liveflow/security/liveflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/liveflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liveflow/security/liveflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveflow-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/liveflow/terms/liveflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liveflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liveflow/privacy/liveflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liveflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liveflow/eligibility/liveflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liveflow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/liveflow/data-license/liveflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liveflow-data-license.yml
created: '2026-07-17'
description: LiveFlow is an agentic accounting and FP&A platform that connects accounting systems such as QuickBooks and Xero to real-time financial reporting, consolidation, and forecasting. Its Flow product automates month-end close, reconciliation, accounts-receivable management, and journal entries across multiple entities, while LiveFlow FP&A automates consolidation, reporting, and forecasting on a company's existing systems. The platform targets complex, multi-location businesses in construction, healthcare, food & beverage, and retail. LiveFlow is backed by Seedcamp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liveflow.png
layout: provider
modified: '2026-07-20'
name: LiveFlow
nav: Providers
network: true
overview: 'LiveFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Financial Reporting, FP&A, and Fintech.


  LiveFlow''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 19.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveflow/liveflow-2026-07-25T225352.png
security:
- kind: domain-security
  name: LiveFlow Domain Security
  slug: liveflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LiveFlow Vulnerability Disclosure
  slug: liveflow-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: LiveFlow Trust Center
  slug: liveflow-trust-center
  summary_line: SOC 2, GDPR
slug: liveflow
tags:
- Company
- Accounting
- Financial Reporting
- FP&A
- Fintech
- Consolidation
- Forecasting
- Accounting Automation
- Spreadsheets
website: https://liveflow.com
---
