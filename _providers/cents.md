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
  href: https://artifacts.apis.io/cents/security/cents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cents-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trycents.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trycents.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trycents.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trycents.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.trycents.com/resources
- group: operate
  title: ''
  type: HelpCenter
  url: https://chathelp.trycents.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.trycents.com/contact
- group: operate
  title: ''
  type: Community
  url: https://www.trycents.com/community
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trycents.com/
- group: start
  title: ''
  type: Login
  url: https://app.trycents.com/login
- group: commercial
  href: https://artifacts.apis.io/cents/terms/cents-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cents-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cents/privacy/cents-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cents-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cents/eligibility/cents-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cents-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cents/ai-preferences/cents-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cents-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cents/data-license/cents-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cents-data-license.yml
created: '2026-07-17'
description: Cents is an all-in-one laundry business management platform for laundromats and dry cleaners. It combines point of sale, self-service machine payment systems, wash-and-fold order management, online ordering, pickup-and-delivery route management, memberships and recurring billing, inventory tracking, team management, marketing tools, customer-facing websites, commercial invoicing, and reporting and financial tools into a single operating system for local laundry businesses. Cents also offers an AI Receptionist team and laundry-first insurance, and has acquired Insight Systems and Laundroworks to extend support for dry cleaners and card-based self-service payment technology.
image: https://www.trycents.com/hubfs/Cents-web-preview%20(1).jpg
layout: provider
modified: '2026-07-18'
name: Cents
nav: Providers
network: true
overview: 'Cents is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Laundry, Point-of-Sale, and Payments.


  Cents'' developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.84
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cents/cents-2026-07-25T204951.png
security:
- kind: domain-security
  name: Cents Domain Security
  slug: cents-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cents
tags:
- Company
- Vertical Software
- Laundry
- Point-of-Sale
- Payments
- Business Management
- Pickup and Delivery
- Software-as-a-Service
- Small Business
website: https://www.trycents.com/
---
