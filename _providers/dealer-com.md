---
access_model:
  confidence: high
  label: Public docs, registration required
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://developer.inv.dealer.com/content/home.html
  - https://coxautoinc.mashery.com/member/register
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Dealership account information for dealers who have a relationship with Dealer.com. GET /accounts/search returns a filterable, paginated list; GET /accounts/id/{accountId} returns one account. Payload
  name: Dealer.com Accounts API
  slug: dealer-com-accounts-api
- description: Manufacturer and dealer incentive offers. GET /incentives returns a filterable, paginated list; GET /incentives/id/{uniqueId} returns one offer, keyed by a composite accountID_incentiveID. Each incent
  name: Dealer.com Incentives API
  slug: dealer-com-incentives-api
- description: 'Vehicle inventory available for sale at Dealer.com dealerships in the United States and Canada. GET /vehicles/search returns a filterable, paginated list; GET /vehicles/id/{uuid} returns one vehicle, '
  name: Dealer.com Vehicle API
  slug: dealer-com-vehicle-api
- description: Equipment and option data for vehicles in Dealer.com inventory, exposed as its own resource alongside the Vehicle API. GET /vehicles/equipment returns a paginated list and GET /vehicles/equipment/id/{
  name: Dealer.com Equipment API
  slug: dealer-com-equipment-api
- description: Vehicle price data for Dealer.com inventory, exposed as its own resource within the Inventory family alongside the Vehicle and Equipment APIs. Complements the twenty price fields already selectable on
  name: Dealer.com Price API
  slug: dealer-com-price-api
- description: 'Browser-side JavaScript API that lets Integrated Partner Program partners place and control experiences on Dealer.com dealer websites. A partner hosts one script on their own CDN; Dealer.com loads it '
  name: Dealer.com Website Integration API
  slug: dealer-com-website-integration-api
- description: Lead generation and management capability - pre-qualification, messaging, and customer-engagement tools that capture website leads and route them into dealer CRM and Cox Automotive systems (Dealertrac
  name: Dealer.com Leads API
  provenance: modeled
  slug: dealer-com-leads-api
artifact_total: 13
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.inv.dealer.com/content/home.html
- group: auth
  href: https://artifacts.apis.io/dealer-com/security/dealer-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dealer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealer-com/security/dealer-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dealer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealer-com/security/dealer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealer-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dealer-com/well-known/dealer-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dealer-com-security.txt
- group: agent
  href: https://artifacts.apis.io/dealer-com/well-known/dealer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dealer-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dealer-com/authentication/dealer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dealer-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/dealer-com/conventions/dealer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealer-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/dealer-com/errors/dealer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dealer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dealer-com/lifecycle/dealer-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dealer-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://coxautoapi.statuspage.io
- group: operate
  href: https://artifacts.apis.io/dealer-com/changelog/dealer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dealer-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/dealer-com/conformance/dealer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dealer-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/dealer-com/data-model/dealer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dealer-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dealer-com/components/dealer-com-components.yml
  title: ''
  type: Components
  url: components/dealer-com-components.yml
- group: start
  href: https://artifacts.apis.io/dealer-com/sandbox/dealer-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dealer-com-sandbox.yml
- group: build
  href: https://artifacts.apis.io/dealer-com/packages/dealer-com-packages.yml
  title: ''
  type: Packages
  url: packages/dealer-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/dealer-com/llms/dealer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealer-com-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dealer-com
- group: company
  title: ''
  type: Website
  url: https://www.dealer.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.inv.dealer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.inv.dealer.com/content/accounts/accounts-home.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.dealer.com/products/integrated-partner-program
- group: docs
  title: ''
  type: Documentation
  url: https://developer.coxautoinc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dealerdotcom.github.io/web-integration-api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.inv.dealer.com/content/home.html
- group: start
  title: ''
  type: SignUp
  url: https://coxautoinc.mashery.com/member/register
- group: operate
  title: ''
  type: Support
  url: https://www.dealer.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DealerDotCom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dealer.com/company/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dealer.com/company/dealer-com-privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/dealer-com/plans/dealer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealer-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dealer-com/rate-limits/dealer-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealer-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dealer-com/finops/dealer-com-finops.yml
  title: ''
  type: FinOps
  url: finops/dealer-com-finops.yml
- group: other
  title: ''
  type: ProductPage
  url: https://www.dealer.com/integrations/
- group: company
  title: ''
  type: News
  url: https://www.dealer.com/company-news/data-integration-unlocks-website-personalization-press-release/
- group: commercial
  href: https://artifacts.apis.io/dealer-com/terms/dealer-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dealer-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dealer-com/privacy/dealer-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dealer-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dealer-com/eligibility/dealer-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dealer-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dealer-com/ai-preferences/dealer-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dealer-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dealer-com/data-license/dealer-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dealer-com-data-license.yml
created: '2026-07-10'
description: Dealer.com, a Cox Automotive brand, builds automotive dealership websites, digital advertising, and digital marketing technology used by thousands of franchise and independent dealers across North America. It publishes two distinct developer surfaces. The Dealer Developer Portal at developer.inv.dealer.com documents a read-only REST family — Accounts, Incentives and Inventory (Vehicle, Equipment, Price) — authenticated with a single self-registered API key, with published quotas of 2 calls/second and 5,000 calls/day, offset pagination, sparse fieldsets via a repeatable select parameter, and HAL-style hypermedia links. The Website Integration API, documented in public git at github.com/DealerDotCom, is a browser-side JavaScript API that lets Integrated Partner Program partners subscribe to page and vehicle events and insert markup, CTAs and gallery content into named locations on dealer sites, with content-delivery authentication built on signed JWTs validated against a live
  JWK Set. Platform-level lead, deal and digital-retail data flows separately through the OAuth-gated Cox Automotive Integration Platform at developer.coxautoinc.com. Both Dealer.com surfaces are documented in public; the credentials, not the contracts, are what is gated. The published REST surface is decaying, though — the documented base host api.dealer.com no longer resolves, and the five Swagger documents the portal's own API Explorer loads have contained an AWS API Gateway error string since February 2020.
finops:
- has_sources: true
  method: derived
  name: Dealer.com Finops
  primary_unit: ''
  service_category: ''
  slug: dealer-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dealer-com.png
layout: provider
modified: '2026-08-12'
name: Dealer.com
nav: Providers
network: true
overview: 'Dealer.com is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealership, Digital Marketing, Website Platform, and Inventory.


  Dealer.com''s developer surface includes pricing, authentication, changelog, sandbox, documentation, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: Dealer.com Plans Pricing
  plan_count: 3
  slug: dealer-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Dealer.com Rate Limits
  slug: dealer-com-rate-limits
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 44.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.61
  coverage:
    artifact_dirs: 29
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 70.0
    operational_transparency: 71.4
  previous_composite: 46.6
  provenance:
    conformance: derived
    mcp: third-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dealer-com/dealer-com-2026-07-25T211507.png
security:
- kind: authentication
  name: Dealer.com Authentication
  slug: dealer-com-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Dealer.com Domain Security
  slug: dealer-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dealer.com Vulnerability Disclosure
  slug: dealer-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dealer-com
tags:
- Automotive
- Dealership
- Digital Marketing
- Website Platform
- Inventory
- Vehicle Data
- Incentives
- Leads
- Digital Advertising
- Cox Automotive
- Partner Programs
website: https://www.dealer.com
---
