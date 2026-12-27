---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/storefront/security/storefront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storefront-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thestorefront.com
- group: company
  title: ''
  type: About
  url: https://www.thestorefront.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thestorefront.com/go/how-it-works/
- group: company
  title: ''
  type: Blog
  url: https://www.thestorefront.com/mag/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.thestorefront.com/en
- group: operate
  title: ''
  type: Support
  url: https://www.thestorefront.com/go/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://www.thestorefront.com/go/list-your-space/
- group: start
  title: ''
  type: Login
  url: https://www.thestorefront.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thestorefront.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thestorefront.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/storefront/terms/storefront-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/storefront-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/storefront/privacy/storefront-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/storefront-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/storefront/eligibility/storefront-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/storefront-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/storefront/ai-preferences/storefront-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/storefront-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/storefront/data-license/storefront-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/storefront-data-license.yml
created: '2026-07-17'
description: Storefront (thestorefront.com) is an online marketplace for renting short-term commercial retail space, connecting brands, e-commerce businesses, and artists with space owners to launch pop-up shops, showrooms, galleries, product launches, and events. The platform lists tens of thousands of spaces across 50+ cities in North America, Europe, and Asia, with flexible day/week/month rentals and a secure booking-and-payment flow, 24-hour support, and a Priority Pass membership. Storefront was surfaced as a portfolio company of 500 Global and Point Nine and added to the API Evangelist network. As of this enrichment pass the company exposes no public developer API, SDKs, or developer portal (api.thestorefront.com is private/401), so this profile captures company identity and public web properties only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storefront.png
layout: provider
modified: '2026-07-21'
name: Storefront
nav: Providers
network: true
overview: 'Storefront is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Retail, Pop-Up Retail, and Real Estate.


  Storefront''s developer surface includes getting-started guide, engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.2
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
screenshot: https://apis.io/screenshots/storefront/storefront-2026-09-02T160928.png
security:
- kind: domain-security
  name: Storefront Domain Security
  slug: storefront-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: storefront
tags:
- Company
- Marketplace
- Retail
- Pop-Up Retail
- Real Estate
- Event
- Commercial Space Rental
- E-Commerce
website: https://www.thestorefront.com
---
