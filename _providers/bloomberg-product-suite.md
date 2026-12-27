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
- description: The core API providing programmatic access to the Bloomberg data ecosystem including real-time prices, reference data, news, analytics, and Terminal functions.
  name: Bloomberg Open API (BLPAPI)
  slug: blpapi
- description: Enterprise bulk data delivery platform for acquiring Bloomberg reference data, pricing, corporate actions, and analytics at scale for data management and downstream applications.
  name: Bloomberg Data License
  slug: data-license
- description: Remote access service extending Bloomberg Terminal capabilities to any internet-connected device, enabling mobile and remote access to Bloomberg data, analytics, and messaging.
  name: Bloomberg Anywhere
  slug: bloomberg-anywhere
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-product-suite/well-known/bloomberg-product-suite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-product-suite-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-product-suite/well-known/bloomberg-product-suite-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-product-suite-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-product-suite/well-known/bloomberg-product-suite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-product-suite-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-product-suite/hosts/bloomberg-product-suite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-product-suite-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-product-suite/vendors/bloomberg-product-suite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-product-suite-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-product-suite/packages/bloomberg-product-suite-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomberg-product-suite-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-product-suite/packages/bloomberg-product-suite-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-product-suite-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-product-suite/security/bloomberg-product-suite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-product-suite-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-product-suite/plans/bloomberg-product-suite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-product-suite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-product-suite/rate-limits/bloomberg-product-suite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-product-suite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-product-suite/finops/bloomberg-product-suite-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-product-suite-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-product-suite/security/bloomberg-product-suite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-product-suite-domain-security.yml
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
  href: https://artifacts.apis.io/bloomberg-product-suite/terms/bloomberg-product-suite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-product-suite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-product-suite/eligibility/bloomberg-product-suite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-product-suite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-product-suite/ai-preferences/bloomberg-product-suite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-product-suite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-product-suite/data-license/bloomberg-product-suite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-product-suite-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: developer.bloomberg.com exposes only a Log In link (wisp/login) and api.bloomberg.com/mcp answers 401; the only public material is the BLPAPI SDK reference on bloomberg.github.io with no OpenAPI.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 401
    url: https://api.bloomberg.com/mcp
  - status: 200
    url: https://bloomberg.github.io/blpapi-docs/
  reason: partner-login
  state: gated
created: '2024-01-01'
description: Bloomberg's Product Suite encompasses the complete portfolio of Bloomberg professional products including the Bloomberg Terminal, data products, analytics solutions, trading platforms, media, and technology infrastructure. The suite serves financial professionals across asset management, banking, insurance, government, and corporate sectors with integrated data, analytics, and workflow tools.
features:
- description: Professional financial workstation with data, analytics, and messaging.
  name: Bloomberg Terminal
- description: B-PIPE and Data License for enterprise-wide data distribution.
  name: Enterprise Data
- description: PORT and multi-asset analytics for portfolio management.
  name: Portfolio Analytics
- description: EMSX and Tradebook for electronic order routing and execution.
  name: Trading Solutions
- description: Credit and market risk analytics across asset classes.
  name: Risk Solutions
- description: Bloomberg Intelligence research and analytics.
  name: Research Solutions
finops:
- has_sources: false
  method: generated
  name: Bloomberg Product Suite Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-product-suite-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-product-suite.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Product Suite
nav: Providers
network: true
overview: 'Bloomberg Product Suite is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Product Suite, Terminal, Data, Analytics, and Trading.


  Bloomberg Product Suite''s developer surface includes developer portal, documentation, support, and 22 more developer resources.'
plans:
- name: Bloomberg Product Suite Plans Pricing
  plan_count: 3
  slug: bloomberg-product-suite-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Bloomberg Product Suite Rate Limits
  slug: bloomberg-product-suite-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 20.6
      score: 31.2
      weight: 0.15
    base: 22.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.53
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 24.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-product-suite/bloomberg-product-suite-2026-06-20T173456.png
security:
- kind: domain-security
  name: Bloomberg Product Suite Domain Security
  slug: bloomberg-product-suite-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Product Suite Vulnerability Disclosure
  slug: bloomberg-product-suite-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-product-suite
tags:
- Product Suite
- Terminal
- Data
- Analytics
- Trading
- Financial Technology
- Bloomberg
use_cases:
- description: Full-lifecycle investment data and analytics for portfolio managers.
  name: Investment Management
- description: Order management and execution across equities, fixed income, FX, and derivatives.
  name: Trading and Execution
- description: Integrated risk analytics and regulatory compliance solutions.
  name: Risk and Compliance
- description: M&A, capital markets, and corporate treasury data and analytics.
  name: Corporate Finance
website: https://bloomberg.com
---
