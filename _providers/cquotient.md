---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Salesforce B2C Commerce Einstein API, built on the CQuotient engine, captures shopper activities (views, add-to-cart, purchases) and returns Einstein product recommendations for Commerce Cloud sto
  name: B2C Commerce Einstein API (CQuotient)
  slug: einstein-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/cquotient/llms/cquotient-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cquotient-llms.txt
- group: agent
  href: https://artifacts.apis.io/cquotient/well-known/cquotient-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cquotient-well-known.yml
- group: other
  href: https://artifacts.apis.io/cquotient/hosts/cquotient-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cquotient-hosts.yml
- group: other
  href: https://artifacts.apis.io/cquotient/vendors/cquotient-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cquotient-vendors.yml
- group: build
  href: https://artifacts.apis.io/cquotient/packages/cquotient-packages.yml
  title: ''
  type: SDKs
  url: packages/cquotient-packages.yml
- group: build
  href: https://artifacts.apis.io/cquotient/packages/cquotient-packages.yml
  title: ''
  type: Packages
  url: packages/cquotient-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.salesforce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/terms-and-conditions-for-slackforce-promo-offer-in-fy26q4/
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/s/?language=en_US
- group: auth
  title: ''
  type: Security
  url: https://admin.salesforce.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: start
  title: ''
  type: Login
  url: https://iis.digital.salesforce.com/services/auth/login
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.salesforce.com/products/innovation/releases/
- group: company
  title: ''
  type: Blog
  url: https://admin.salesforce.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.salesforce.com/blog/onboard-employees-customer-journey/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesforce
- group: auth
  href: https://artifacts.apis.io/cquotient/security/cquotient-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cquotient-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cquotient/security/cquotient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cquotient-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/agentforce/pricing/?bc=OTH
- group: commercial
  href: https://artifacts.apis.io/cquotient/plans/cquotient-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cquotient-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/
- group: other
  title: Demandware
  type: ParentCompany
  url: https://apis.io/providers/demandware/
- group: docs
  title: B2C Commerce Einstein (CQuotient) API Documentation
  type: Documentation
  url: https://developer.salesforce.com/docs/commerce/einstein-api/overview
- group: docs
  title: B2C Commerce Einstein (CQuotient) API Reference
  type: APIReference
  url: https://developer.salesforce.com/docs/commerce/einstein-api/references
coverage:
  checked: '2026-11-25'
  detail: The Einstein (CQuotient) API reference on developer.salesforce.com renders client-side with no readable text, and its RAML AMF contract (einstein-activities.raml.amf.json) loads in the browser but answers 403 to a direct fetch.
  evidence:
  - status: 403
    url: https://developer.salesforce.com/docs/commerce/einstein-api/references
  - status: 403
    url: https://developer.salesforce.com/static/commercecloud/einstein-api/einstein-activities/einstein-activities.raml.amf.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: CQuotient is the artificial intelligence and shopper-data technology that powers personalization and predictive commerce for Salesforce B2C Commerce (Commerce Cloud) Einstein. Originally an independent commerce-personalization startup, CQuotient was acquired by Demandware in 2013, and Demandware was in turn acquired by Salesforce in 2016. Today the CQuotient engine underpins Einstein product recommendations, predictive sort, Einstein search dictionaries, and shopper activity capture. Its developer surface is the Salesforce B2C Commerce Einstein API (also referred to as the CQuotient API), documented within the Salesforce Developers documentation rather than on a standalone CQuotient portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cquotient.png
layout: provider
modified: '2026-11-25'
name: CQuotient
nav: Providers
network: true
overview: 'CQuotient is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Personalization, and Artificial Intelligence.


  CQuotient''s developer surface includes support, changelog, engineering blog, getting-started guide, pricing, documentation, API reference, and 20 more developer resources.'
plans:
- name: CQuotient Plans Pricing
  plan_count: 8
  slug: cquotient-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 35.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.46
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 76.8
    operational_transparency: 28.6
  previous_composite: 37.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cquotient/cquotient-2026-07-25T210636.png
security:
- kind: domain-security
  name: CQuotient Domain Security
  slug: cquotient-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CQuotient Vulnerability Disclosure
  slug: cquotient-vulnerability-disclosure
  summary_line: no policy recorded
slug: cquotient
tags:
- Company
- Commerce
- E-Commerce
- Personalization
- Artificial Intelligence
- Recommendations
- Retail
- Salesforce Commerce Cloud
website: https://www.salesforce.com/
---
