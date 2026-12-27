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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mytime/security/mytime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mytime-domain-security.yml
- group: design
  href: https://artifacts.apis.io/mytime/lifecycle/mytime-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mytime-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mytime.com/
- group: company
  title: ''
  type: Website
  url: https://get.mytime.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://get.mytime.com/pricing/pricing-packages/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://get.mytime.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://get.mytime.com/terms/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://get.mytime.com/resource-center/blog/
- group: operate
  title: ''
  type: Support
  url: https://mytime.freshdesk.com/support/home
- group: start
  title: ''
  type: Login
  url: https://www.mytime.com/users/sign_in
- group: build
  title: ''
  type: Integrations
  url: https://get.mytime.com/features/integrations/
- group: commercial
  href: https://artifacts.apis.io/mytime/terms/mytime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mytime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mytime/privacy/mytime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mytime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mytime/eligibility/mytime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mytime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mytime/ai-preferences/mytime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mytime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mytime/data-license/mytime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mytime-data-license.yml
created: '2026-07-17'
description: MyTime is an all-in-one business management platform for retail service chains and franchises, combining point-of-sale (POS), online appointment scheduling, integrated payments, customer management, inventory, staff and payroll tools, loyalty, reputation management, and marketing automation across single- and multi-location operations. It serves beauty salons, barbershops, pet grooming, wellness spas, and learning services, offering omnichannel booking (web, Google Reserve, Instagram/Facebook, ClassPass) and analytics. MyTime runs a first-party API host (api.mytime.com) that backs its web and native iPhone/Android apps, and offers partner integrations (Stripe, QuickBooks, Shopify, ADP, Zapier), but does not publish a public developer API portal or OpenAPI definition. Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mytime.png
layout: provider
modified: '2026-07-20'
name: MyTime
nav: Providers
network: true
overview: 'MyTime is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scheduling, Appointments, Booking, and Point-of-Sale.


  MyTime''s developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mytime/mytime-2026-08-07T184548.png
security:
- kind: domain-security
  name: MyTime Domain Security
  slug: mytime-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mytime
tags:
- Company
- Scheduling
- Appointments
- Booking
- Point-of-Sale
- Payments
- Retail
- Franchise
- Business Management
- Salon Software
website: https://get.mytime.com/
---
