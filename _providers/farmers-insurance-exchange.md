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
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/farmers-insurance-exchange/security/farmers-insurance-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmers-insurance-exchange-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/farmers-insurance
- group: company
  title: ''
  type: Website
  url: https://www.farmers.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.farmers.com/
- group: start
  title: ''
  type: Login
  url: https://www.farmers.com/css/login
- group: operate
  title: ''
  type: Support
  url: https://www.farmers.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://www.farmers.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.farmers.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.farmers.com/privacy-center/
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.farmers.com/
- group: build
  href: https://artifacts.apis.io/farmers-insurance-exchange/packages/farmers-insurance-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/farmers-insurance-exchange-packages.yml
- group: commercial
  href: https://artifacts.apis.io/farmers-insurance-exchange/plans/farmers-insurance-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farmers-insurance-exchange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/farmers-insurance-exchange/rate-limits/farmers-insurance-exchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farmers-insurance-exchange-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/farmers-insurance-exchange/llms/farmers-insurance-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farmers-insurance-exchange-llms.txt
- group: commercial
  href: https://artifacts.apis.io/farmers-insurance-exchange/terms/farmers-insurance-exchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/farmers-insurance-exchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/farmers-insurance-exchange/eligibility/farmers-insurance-exchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/farmers-insurance-exchange-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/farmers-insurance-exchange/ai-preferences/farmers-insurance-exchange-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/farmers-insurance-exchange-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/farmers-insurance-exchange/data-license/farmers-insurance-exchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/farmers-insurance-exchange-data-license.yml
coverage:
  checked: '2026-09-07'
  detail: Farmers runs a developer portal at developer.farmers.com whose page title is "Farmers Insurance APIs", but the whole portal is an Angular shell that loads an Okta sign-in widget and returns that same 785-byte login page for every path — /openapi.json, /swagger.json, /api-docs, /llms.txt and a control path that cannot exist all answer 200 with it — while the ePartner portal 303-redirects to SAML SSO at farmersinsurance.okta.com and www.farmers.com/robots.txt disallows /api/, so no contract, reference or discovery document is reachable without partner credentials.
  evidence:
  - status: 200
    url: https://developer.farmers.com/
  - status: 200
    url: https://developer.farmers.com/openapi.json
  - status: 200
    url: https://developer.farmers.com/.well-known/farmers-insurance-exchange-negative-control-7f3ab91c.json
  - status: 303
    url: https://epartner.farmersinsurance.com/
  - status: 404
    url: https://www.farmers.com/.well-known/api-catalog
  - status: 200
    url: https://www.farmers.com/robots.txt
  reason: partner-login
  state: gated
created: '2026-03-21'
description: 'Farmers Insurance Exchange is a Fortune 500 inter-insurance exchange and the largest of the three reciprocal exchanges that make up the Farmers Insurance Group of Companies, underwriting auto, home, specialty property, life and commercial lines across the United States and managed by Farmers Group, Inc. This repository captures any APIs, developer tools, and machine-readable API artifacts associated with Farmers Insurance Exchange. Farmers operates a developer portal at developer.farmers.com titled "Farmers Insurance APIs", but the entire portal is an Okta sign-in wall: no OpenAPI, API reference, quickstart or pricing page is reachable without partner credentials, and the same wall stands in front of the ePartner portal. No public API contract has been observed.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/farmers-insurance-exchange.png
layout: provider
modified: '2026-09-07'
name: Farmers Insurance Exchange
nav: Providers
network: true
overview: 'Farmers Insurance Exchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Insurance, Property and Casualty, Auto Insurance, and Home Insurance.


  Farmers Insurance Exchange''s developer surface includes support, FAQ, and 16 more developer resources.'
plans:
- name: Farmers Insurance Exchange Plans Pricing
  plan_count: 0
  slug: farmers-insurance-exchange-plans-pricing
press:
- date: ''
  title: Farmers Insurance® Adopts Innovative Technology by ...
  url: https://www.prnewswire.com/news-releases/farmers-insurance-adopts-innovative-technology-by-zestyai-to-increase-homes-eligible-for-insurance-in-high-wildfire-risk-areas-in-california-301311289.html
- date: ''
  title: Farmers Insurance hit by data breach, 1.1 million customers ...
  url: https://www.linkedin.com/posts/practical-cybersecurity_farmers-insurance-data-breach-impacts-11m-activity-7369048921878294528-Zdfg
- date: ''
  title: Farmers Insurance® Accelerates Digital Transformation to ...
  url: https://www.salesforce.com/news/press-releases/2017/05/02/farmers-insurance-accelerates-digital-transformation-to-deliver-products-and-services-faster-to-customers-3/
- date: ''
  title: News Releases - Farmers Newsroom
  url: https://newsroom.farmers.com/2019-05-01-Farmers-Insurance-R-and-Talespin-Announce-Collaboration-on-Leadership-and-Communication-Skills-Training-with-AI-Powered-Virtual-Human-Technology
- date: ''
  title: Farmers Insurance Exchange Outlook Revised To Pos
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3396101
random_paper: 5
rate_limits:
- limit_count: 0
  name: Farmers Insurance Exchange Rate Limits
  slug: farmers-insurance-exchange-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/farmers-insurance-exchange/farmers-insurance-exchange-2026-06-20T181045.png
security:
- kind: domain-security
  name: Farmers Insurance Exchange Domain Security
  slug: farmers-insurance-exchange-domain-security
  summary_line: TLSv1.3 · DMARC
slug: farmers-insurance-exchange
tags:
- Fortune 500
- Insurance
- Property and Casualty
- Auto Insurance
- Home Insurance
- Financial Services
- United States
website: https://www.farmers.com/
---
