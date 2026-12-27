---
access_model:
  confidence: high
  label: Paid seats with a free trial; API metered by a purchased quota pack
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - authentication
  - https://www.fxiaoke.com/ap/market-price/
  - https://developer.fxiaoke.com/openapi_v2/start/guide/rate.html
  trial: true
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
    error_semantics: documented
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
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Fxiaoke Open API v2 exposes CRM business objects (accounts, contacts, leads, opportunities, products, orders) and common services (approval workflows, directory/contact sync, business-data sync) a
  name: Fxiaoke Open API v2
  slug: fxiaoke-open-api-v2
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: http://www.fxiaoke.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.fxiaoke.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fxiaoke.com/openapi_v2/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.fxiaoke.com/openapi_v2/object/CommoditiesAndProducts/ProductObj/add.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fxiaoke.com/openapi_v2/start/quickstart/start.html
- group: operate
  title: ''
  type: Support
  url: https://help.fxiaoke.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fxiaoke.com/ap/market-price/
- group: company
  title: ''
  type: Blog
  url: https://www.fxiaoke.com/crm/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fxiaoke.com/protocols/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fxiaoke.com/secure/index.html
- group: auth
  href: https://artifacts.apis.io/fxiaoke/authentication/fxiaoke-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fxiaoke-authentication.yml
- group: design
  href: https://artifacts.apis.io/fxiaoke/conventions/fxiaoke-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fxiaoke-conventions.yml
- group: design
  href: https://artifacts.apis.io/fxiaoke/errors/fxiaoke-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fxiaoke-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fxiaoke/lifecycle/fxiaoke-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fxiaoke-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/fxiaoke/well-known/fxiaoke-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fxiaoke-well-known.yml
- group: design
  href: https://artifacts.apis.io/fxiaoke/conformance/fxiaoke-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fxiaoke-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fxiaoke/llms/fxiaoke-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxiaoke-llms.txt
- group: auth
  href: https://artifacts.apis.io/fxiaoke/security/fxiaoke-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxiaoke-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.fxiaoke.com/ap/reg/
- group: start
  title: ''
  type: Login
  url: https://www.fxiaoke.com/XV/User/Login
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fxiaoke.com/
- group: build
  href: https://artifacts.apis.io/fxiaoke/packages/fxiaoke-packages.yml
  title: ''
  type: Packages
  url: packages/fxiaoke-packages.yml
- group: build
  href: https://artifacts.apis.io/fxiaoke/packages/fxiaoke-packages.yml
  title: ''
  type: SDKs
  url: packages/fxiaoke-packages.yml
- group: design
  href: https://artifacts.apis.io/fxiaoke/components/fxiaoke-components.yml
  title: ''
  type: Components
  url: components/fxiaoke-components.yml
- group: operate
  href: https://artifacts.apis.io/fxiaoke/rate-limits/fxiaoke-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fxiaoke-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fxiaoke/plans/fxiaoke-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fxiaoke-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fxiaoke/data-model/fxiaoke-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fxiaoke-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fxiaoke/security/fxiaoke-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fxiaoke-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fxiaoke/security/fxiaoke-trust-center.yml
  title: ''
  type: Compliance
  url: security/fxiaoke-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/fxiaoke/terms/fxiaoke-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fxiaoke-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fxiaoke/privacy/fxiaoke-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fxiaoke-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fxiaoke/compliance/fxiaoke-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fxiaoke-compliance.yml
- group: other
  href: https://artifacts.apis.io/fxiaoke/eligibility/fxiaoke-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fxiaoke-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fxiaoke/data-license/fxiaoke-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fxiaoke-data-license.yml
created: '2026-07-17'
description: Fxiaoke (纷享销客 / Fenxiang) is a Chinese enterprise SaaS company providing a connected, AI-driven "Agentic CRM" platform that spans marketing, sales, and customer service for 6,000+ enterprise customers across manufacturing, consumer goods, healthcare, and technology. Its Open API v2 platform (developer.fxiaoke.com) exposes CRM business objects (accounts, contacts, leads, opportunities, products, orders) and common services such as approval workflows, contact/directory sync, and business-data sync over a JSON/HTTP RPC interface hosted at open.fxiaoke.com. Authentication uses a self-built enterprise application (appId + appSecret + permanentCode) exchanged for a corp/app access token, alongside a modern OAuth 2.1 authorization server (PKCE, dynamic client registration) discoverable via RFC 8414 metadata. Backed by DCM Ventures and Qiming Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Fxiaoke Finops
  primary_unit: 人/月
  service_category: ''
  slug: fxiaoke-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fxiaoke.png
layout: provider
modified: '2026-08-13'
name: Fxiaoke
nav: Providers
network: true
overview: 'Fxiaoke is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, CRM, Sales, and Marketing.


  Fxiaoke''s developer surface includes documentation, API reference, getting-started guide, support, pricing, engineering blog, authentication, and 27 more developer resources.'
plans:
- name: Fxiaoke Plans Pricing
  plan_count: 3
  slug: fxiaoke-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Fxiaoke Rate Limits
  slug: fxiaoke-rate-limits
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 46.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fxiaoke/fxiaoke-2026-07-25T215341.png
security:
- kind: authentication
  name: Fxiaoke Authentication
  slug: fxiaoke-authentication
  summary_line: oauth2/custom-token · 4 schemes
- kind: domain-security
  name: Fxiaoke Domain Security
  slug: fxiaoke-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fxiaoke Trust Center
  slug: fxiaoke-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 20000-1, ISO 9001, MLPS / 等级保护, SOC 1, SOC 2
slug: fxiaoke
tags:
- Company
- Enterprise
- CRM
- Sales
- Marketing
- Customer Service
- Software-as-a-Service
- China
- Platform-as-a-Service
website: http://www.fxiaoke.com/
---
