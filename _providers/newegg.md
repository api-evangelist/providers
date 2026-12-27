---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Seller integration API for the Newegg marketplaces covering item, order, shipping-label, RMA, datafeed, report, seller, and SBN management. Requests and responses are JSON or XML, authenticated with p
  name: Newegg Marketplace API
  slug: newegg-marketplace-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/newegg/security/newegg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newegg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.newegg.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.newegg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.newegg.com/newegg_marketplace_api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.newegg.com/newegg_marketplace_api/newegg-developers-quick-guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Newegg
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.newegg.com/status/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.newegg.com/whats-new/
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.newegg.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.newegg.com/sellers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kb.newegg.com/knowledge-base/privacy-policy-newegg/
- group: auth
  title: ''
  type: Security
  url: https://kb.newegg.com/knowledge-base/newegg-vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/newegg/authentication/newegg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newegg-authentication.yml
- group: design
  href: https://artifacts.apis.io/newegg/conventions/newegg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/newegg-conventions.yml
- group: build
  href: https://artifacts.apis.io/newegg/packages/newegg-packages.yml
  title: ''
  type: Packages
  url: packages/newegg-packages.yml
- group: build
  href: https://artifacts.apis.io/newegg/packages/newegg-packages.yml
  title: ''
  type: SDKs
  url: packages/newegg-packages.yml
- group: design
  href: https://artifacts.apis.io/newegg/lifecycle/newegg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/newegg-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/newegg/changelog/newegg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/newegg-changelog.yml
- group: agent
  href: https://artifacts.apis.io/newegg/well-known/newegg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newegg-well-known.yml
- group: auth
  href: https://artifacts.apis.io/newegg/well-known/newegg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/newegg-security.txt
- group: auth
  href: https://artifacts.apis.io/newegg/security/newegg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/newegg-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/newegg/llms/newegg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newegg-llms.txt
- group: other
  href: https://artifacts.apis.io/newegg/privacy/newegg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newegg-privacy-policy.yml
created: '2026-07-17'
description: Newegg is a leading global online retailer of computer hardware, consumer electronics, and technology products, operating the Newegg.com (US), NeweggBusiness.com (B2B), and Newegg.ca (Canada) marketplaces. For third-party sellers Newegg exposes the Newegg Marketplace API, an API-key-authenticated, REST-style interface (JSON or XML) covering item management, order management, shipping-label services, RMA/returns, datafeed batch processing, reports, seller management, and Shipped By Newegg (SBN) fulfillment. First-party .NET and Java SDKs, a developer portal, service-status page, and dated release notes support the integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newegg.png
layout: provider
modified: '2026-07-20'
name: Newegg
nav: Providers
network: true
overview: 'Newegg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Marketplace, and Retail.


  Newegg''s developer surface includes documentation, getting-started guide, changelog, signup flow, authentication, and 18 more developer resources.'
random_paper: 37
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 28.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 29.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newegg/newegg-2026-08-07T185106.png
security:
- kind: authentication
  name: Newegg Authentication
  slug: newegg-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Newegg Domain Security
  slug: newegg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Newegg Vulnerability Disclosure
  slug: newegg-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: newegg
tags:
- Company
- Consumer
- E-Commerce
- Marketplace
- Retail
- Electronics
- Sellers
- Order Management
- Fulfillment
website: http://www.newegg.com/
---
