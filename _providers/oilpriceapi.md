---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Account profile, usage, and entitlement metadata.
  name: Oil Price API Account API
  slug: oilpriceapi-account-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Create, list, rotate, and revoke API keys.
  name: Oil Price API API Key Management API
  slug: oilpriceapi-api-key-management-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Discover commodity codes, availability, provenance, cadence, and coverage.
  name: Oil Price API Commodities API
  slug: oilpriceapi-commodities-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Keyless representative responses for evaluation.
  name: Oil Price API Demo (No Auth) API
  slug: oilpriceapi-demo-no-auth-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Diesel price datasets and regional views.
  name: Oil Price API Diesel Prices API
  slug: oilpriceapi-diesel-prices-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: No-key representative sample endpoints for API discovery.
  name: Oil Price API Discovery API
  slug: oilpriceapi-discovery-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Rig, permit, frac-spread, and drilling activity datasets.
  name: Oil Price API Drilling Intelligence API
  slug: oilpriceapi-drilling-intelligence-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Electricity price datasets.
  name: Oil Price API Electricity Prices API
  slug: oilpriceapi-electricity-prices-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Published carrier fuel-surcharge schedules and history.
  name: Oil Price API Fuel Surcharge API
  slug: oilpriceapi-fuel-surcharge-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Futures curves, contracts, and historical settlements.
  name: Oil Price API Futures API
  slug: oilpriceapi-futures-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Gasoline price datasets and regional views.
  name: Oil Price API Gasoline Prices API
  slug: oilpriceapi-gasoline-prices-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: The Indicators API from Oil Price API — 10 operation(s) for indicators.
  name: Oil Price API Indicators API
  slug: oilpriceapi-indicators-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Marine and bunker fuel prices.
  name: Oil Price API Marine Fuels API
  slug: oilpriceapi-marine-fuels-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Source-aware market summaries.
  name: Oil Price API Market Brief API
  slug: oilpriceapi-market-brief-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: The Plan Metadata API from Oil Price API — 1 operation(s) for plan metadata.
  name: Oil Price API Plan Metadata API
  slug: oilpriceapi-plan-metadata-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Endpoints requiring a paid dataset entitlement.
  name: Oil Price API Premium API
  slug: oilpriceapi-premium-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Latest, windowed, and historical commodity prices.
  name: Oil Price API Prices API
  slug: oilpriceapi-prices-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: The Spreads API from Oil Price API — 15 operation(s) for spreads.
  name: Oil Price API Spreads API
  slug: oilpriceapi-spreads-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Petroleum and natural-gas storage datasets.
  name: Oil Price API Storage API
  slug: oilpriceapi-storage-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Subscription lifecycle and billing state.
  name: Oil Price API Subscriptions API
  slug: oilpriceapi-subscriptions-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Webhook endpoint configuration and delivery history.
  name: Oil Price API Webhooks API
  slug: oilpriceapi-webhooks-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Well lifecycle availability, cohorts, and state coverage.
  name: Oil Price API Well Lifecycle API
  slug: oilpriceapi-well-lifecycle-api
- baseURL: https://api.oilpriceapi.com
  baseurl_source: declared
  description: Well production data and operational analytics.
  name: Oil Price API Well Production API
  slug: oilpriceapi-well-production-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/oilpriceapi/capabilities/oilpriceapi-capability-edges.yml
  title: Oil Price API Business Capability Map
  type: CapabilityMap
  url: capabilities/oilpriceapi-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oilpriceapi.com/terms
- group: operate
  href: https://artifacts.apis.io/oilpriceapi/rate-limits/oilpriceapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oilpriceapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oilpriceapi/plans/oilpriceapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oilpriceapi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/oilpriceapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oilpriceapi/data-model/oilpriceapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oilpriceapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/oilpriceapi/conventions/oilpriceapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oilpriceapi-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.oilpriceapi.com/trust
- group: auth
  href: https://artifacts.apis.io/oilpriceapi/authentication/oilpriceapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oilpriceapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/oilpriceapi/lifecycle/oilpriceapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oilpriceapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oilpriceapi/errors/oilpriceapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oilpriceapi-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/oilpriceapi/llms/oilpriceapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oilpriceapi-llms.txt
- group: auth
  href: https://artifacts.apis.io/oilpriceapi/well-known/oilpriceapi-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oilpriceapi-api-security.txt
- group: agent
  href: https://artifacts.apis.io/oilpriceapi/well-known/oilpriceapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oilpriceapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/oilpriceapi/hosts/oilpriceapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oilpriceapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/oilpriceapi/vendors/oilpriceapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oilpriceapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/oilpriceapi/packages/oilpriceapi-packages.yml
  title: ''
  type: SDKs
  url: packages/oilpriceapi-packages.yml
- group: build
  href: https://artifacts.apis.io/oilpriceapi/packages/oilpriceapi-packages.yml
  title: ''
  type: Packages
  url: packages/oilpriceapi-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.oilpriceapi.com/features/webhooks
- group: operate
  title: ''
  type: Support
  url: https://www.oilpriceapi.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.oilpriceapi.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.oilpriceapi.com/playground
- group: company
  title: ''
  type: Newsroom
  url: https://www.oilpriceapi.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OilpriceAPI
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oilpriceapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/oilpriceapi/security/oilpriceapi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oilpriceapi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oilpriceapi/security/oilpriceapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oilpriceapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oilpriceapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oilpriceapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oilpriceapi.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oilpriceapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.oilpriceapi.com/auth/signup
- group: company
  title: ''
  type: Blog
  url: https://www.oilpriceapi.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oilpriceapi.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oilpriceapi.com/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oilpriceapi/mcp-server
created: '2026-11-09'
description: Oil Price API provides source‑timestamped crude oil, WTI, Brent, natural gas and fuel price data via a simple REST API. Developers can obtain free API keys without a credit card and access versioned, HTTPS‑secured endpoints for energy market data, including marine fuel prices, drilling intelligence, well permits and rig counts. The service targets developers, analysts and operations teams needing reliable, up‑to‑date commodity pricing.
image: https://www.oilpriceapi.com/api/og
layout: provider
modified: '2026-11-09'
name: Oil Price API
nav: Providers
network: true
overview: 'Oil Price API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Account API, API Key Management API, Commodities API, and 20 more. Tagged areas include Energy, Data, Commodities, and Oil.


  Oil Price API''s developer surface includes authentication, support, sandbox, changelog, documentation, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Oil Price API Plans Pricing
  plan_count: 6
  slug: oilpriceapi-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 11
  name: Oil Price API Rate Limits
  slug: oilpriceapi-rate-limits
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 13.2
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 55.7
    developer_ergonomics: 57.4
    discoverability: 76.8
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    contracts:
      callable: 95.8
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Oil Price API Authentication
  slug: oilpriceapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Oil Price API Domain Security
  slug: oilpriceapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Oil Price API Trust Center
  slug: oilpriceapi-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: get-prices
  slug: oilpriceapi-get-prices
  url: https://artifacts.apis.io/oilpriceapi/skills/oilpriceapi-get-prices.md
slug: oilpriceapi
tags:
- Energy
- Data
- Commodities
- Oil
website: https://www.oilpriceapi.com/
---
