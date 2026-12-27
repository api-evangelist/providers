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
  href: https://artifacts.apis.io/monograph/security/monograph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monograph-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monograph.com
- group: operate
  title: ''
  type: Support
  url: https://support.monograph.com/en/
- group: company
  title: ''
  type: Blog
  url: https://monograph.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://monograph.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://monograph.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.monograph.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://monograph.canny.io/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monograph.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monograph.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/monograph/terms/monograph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monograph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monograph/privacy/monograph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monograph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monograph/eligibility/monograph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monograph-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monograph/ai-preferences/monograph-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monograph-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monograph/data-license/monograph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monograph-data-license.yml
created: '2026-07-17'
description: Monograph is firm-management software purpose-built for architecture and engineering (A&E) practices, unifying project management, resourcing and staffing, time tracking, budgeting, invoicing and client payments in one connected system. Used by thousands of US-based A&E firms, it integrates with QuickBooks Online, Stripe, Google Workspace and Microsoft 365, but publishes no public developer API, webhooks, or SDKs. Backed by Homebrew and Index Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monograph.png
layout: provider
modified: '2026-07-20'
name: Monograph
nav: Providers
network: true
overview: 'Monograph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Architecture, Engineering, and AEC.


  Monograph''s developer surface includes support, engineering blog, pricing, getting-started guide, changelog, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 19.8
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
screenshot: https://apis.io/screenshots/monograph/monograph-2026-08-07T184211.png
security:
- kind: domain-security
  name: Monograph Domain Security
  slug: monograph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monograph
tags:
- Company
- Developer Tools
- Architecture
- Engineering
- AEC
- Firm Management
- Project Management
- Time Tracking
- Invoicing
- Software-as-a-Service
website: https://monograph.com
---
