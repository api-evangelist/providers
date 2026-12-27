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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://travelbank.com/
- group: start
  title: ''
  type: Login
  url: https://app.travelbank.com/
- group: operate
  title: ''
  type: Support
  url: https://support.travelbank.com/
- group: company
  title: ''
  type: Blog
  url: https://travelbank.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://travelbank.com/pricing-premium/
- group: build
  title: ''
  type: Integrations
  url: https://travelbank.com/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travelbank.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travelbank.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.travelbank.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/travelbank
- group: auth
  title: ''
  type: Compliance
  url: https://travelbank.com/security
- group: design
  href: https://artifacts.apis.io/travelbank/conformance/travelbank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/travelbank-conformance.yml
- group: design
  href: https://artifacts.apis.io/travelbank/lifecycle/travelbank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/travelbank-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/travelbank/packages/travelbank-packages.yml
  title: ''
  type: Packages
  url: packages/travelbank-packages.yml
- group: agent
  href: https://artifacts.apis.io/travelbank/llms/travelbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travelbank-llms.txt
- group: auth
  href: https://artifacts.apis.io/travelbank/security/travelbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelbank-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/travelbank/terms/travelbank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/travelbank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/travelbank/privacy/travelbank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/travelbank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/travelbank/compliance/travelbank-compliance.yml
  title: ''
  type: Attestations
  url: compliance/travelbank-compliance.yml
- group: other
  href: https://artifacts.apis.io/travelbank/eligibility/travelbank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/travelbank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/travelbank/ai-preferences/travelbank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/travelbank-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/travelbank/data-license/travelbank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/travelbank-data-license.yml
created: '2026-07-17'
description: 'TravelBank, a U.S. Bank company, is an all-in-one corporate travel, expense, and card management platform used by more than 45,000 companies. It combines travel booking for flights, hotels, and cars with expense tracking, corporate and virtual card reconciliation, approval workflows, and reporting, and ships pre-built integrations with QuickBooks, NetSuite, Xero, U.S. Bank, and Brex. TravelBank publishes no public developer API: its platform API at api.travelbank.com is private and undocumented, and integrations are pre-built or delivered as custom work.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/travelbank.png
layout: provider
modified: '2026-07-21'
name: TravelBank
nav: Providers
network: true
overview: 'TravelBank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Travel, Expense Management, and Corporate Cards.


  TravelBank''s developer surface includes support, engineering blog, pricing, and 19 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 19.5
      score: 19.3
      weight: 0.15
    base: 23.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 23.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/travelbank/travelbank-2026-09-02T164139.png
security:
- kind: domain-security
  name: TravelBank Domain Security
  slug: travelbank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travelbank
tags:
- Company
- Enterprise
- Travel
- Expense Management
- Corporate Cards
- Fintech
- Travel Booking
website: https://travelbank.com/
---
