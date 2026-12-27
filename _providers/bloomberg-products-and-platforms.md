---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Cross-platform API providing access to the full Bloomberg data ecosystem including real-time, reference, and historical data with SDKs for Python, Java, C++, and other languages.
  name: Bloomberg Open API (BLPAPI)
  slug: blpapi
- description: Enterprise data distribution platform for delivering Bloomberg data at scale to multiple applications and users within an institution using a managed entitlement and authorization framework.
  name: Bloomberg B-PIPE
  slug: bpipe
- description: Bloomberg's Electronic Order Management System (EMSX) enabling electronic order routing to brokers across equities, fixed income, FX, and derivatives. Provides FIX connectivity, algorithmic trading, a
  name: Bloomberg EMSX (Electronic Order Management)
  slug: emsx
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/authentication/bloomberg-products-and-platforms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomberg-products-and-platforms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/well-known/bloomberg-products-and-platforms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-products-and-platforms-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/well-known/bloomberg-products-and-platforms-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-products-and-platforms-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/well-known/bloomberg-products-and-platforms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-products-and-platforms-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/hosts/bloomberg-products-and-platforms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-products-and-platforms-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/vendors/bloomberg-products-and-platforms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-products-and-platforms-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/packages/bloomberg-products-and-platforms-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomberg-products-and-platforms-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/packages/bloomberg-products-and-platforms-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-products-and-platforms-packages.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/plans/bloomberg-products-and-platforms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-products-and-platforms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/rate-limits/bloomberg-products-and-platforms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-products-and-platforms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/finops/bloomberg-products-and-platforms-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-products-and-platforms-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/security/bloomberg-products-and-platforms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-products-and-platforms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/security/bloomberg-products-and-platforms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-products-and-platforms-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: start
  title: ''
  type: SignUp
  url: https://service.blpprofessional.com/portal/product/ureg?referrer=bdev
- group: start
  title: ''
  type: Login
  url: https://developer.bloomberg.com/wisp/login
- group: docs
  title: ''
  type: APIReference
  url: https://bloomberg.github.io/blpapi-docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/terms/bloomberg-products-and-platforms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-products-and-platforms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/eligibility/bloomberg-products-and-platforms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-products-and-platforms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/ai-preferences/bloomberg-products-and-platforms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-products-and-platforms-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-products-and-platforms/data-license/bloomberg-products-and-platforms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-products-and-platforms-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: developer.bloomberg.com says "Sign in to access developer resources and technical documentation for Bloomberg APIs", and the Data License REST host api.bloomberg.com/eap answers 401 demanding a JWT, so no contract is public; only the BLPAPI SDK reference and packages are open.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 401
    url: https://api.bloomberg.com/eap
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: Bloomberg Products and Platforms covers the breadth of Bloomberg's integrated offerings spanning the Bloomberg Terminal, Enterprise data products, API platforms, trading systems, analytics, messaging, media, and government intelligence solutions. Bloomberg serves financial professionals with an interconnected ecosystem of products and platforms for data, analytics, and communication.
features:
- description: Professional workstation integrating data, analytics, news, and messaging.
  name: Bloomberg Terminal
- description: B-PIPE for institution-wide Bloomberg data sharing.
  name: Enterprise Data Distribution
- description: EMSX for electronic order routing and execution management.
  name: Electronic Trading
- description: Cloud-native Bloomberg data and analytics via cloud connectivity.
  name: Cloud Products
- description: Bloomberg Anywhere for mobile and remote product access.
  name: Mobile Access
finops:
- has_sources: false
  method: generated
  name: Bloomberg Products and Platforms Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-products-and-platforms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-products-and-platforms.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Products and Platforms
nav: Providers
network: true
overview: 'Bloomberg Products and Platforms is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Product, Platform, Terminal, Enterprise, and Financial Data.


  Bloomberg Products and Platforms'' developer surface includes authentication, developer portal, documentation, signup flow, API reference, support, and 23 more developer resources.'
plans:
- name: Bloomberg Products and Platforms Plans Pricing
  plan_count: 3
  slug: bloomberg-products-and-platforms-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Bloomberg Products and Platforms Rate Limits
  slug: bloomberg-products-and-platforms-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 28.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 30.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-products-and-platforms/bloomberg-products-and-platforms-2026-06-20T173513.png
security:
- kind: authentication
  name: Bloomberg Products and Platforms Authentication
  slug: bloomberg-products-and-platforms-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Bloomberg Products and Platforms Domain Security
  slug: bloomberg-products-and-platforms-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Products and Platforms Vulnerability Disclosure
  slug: bloomberg-products-and-platforms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-products-and-platforms
tags:
- Product
- Platform
- Terminal
- Enterprise
- Financial Data
- Analytics
- Bloomberg
use_cases:
- description: End-to-end data, analytics, and trading workflow for asset managers.
  name: Buy-Side Investment Workflows
- description: Data and trading tools for bank trading desks and market makers.
  name: Sell-Side Market Making
- description: Bloomberg Intelligence and data for research teams.
  name: Financial Research
- description: Risk data and analytics integration for risk management operations.
  name: Risk Operations
website: https://bloomberg.com
---
