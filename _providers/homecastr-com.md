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
  band: agent-ready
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: API key management and usage tracking
  name: Homecastr Auth API
  slug: homecastr-com-auth-api
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: Public benchmark catalogs, forecast vintages, score tables, and provenance manifests
  name: Homecastr Benchmarks API
  slug: homecastr-com-benchmarks-api
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: Canonical discovery surfaces for data assets, schemas, provenance, and reviewed artifacts
  name: Homecastr Data API
  slug: homecastr-com-data-api
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: Source readiness metadata for permit, zoning, and settlement-style workflows
  name: Homecastr Data Readiness API
  slug: homecastr-com-data-readiness-api
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: Probabilistic home value forecasts at every geographic level
  name: Homecastr Forecasts API
  slug: homecastr-com-forecasts-api
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: Internal analytics and ML training data (non-demo API key required)
  name: Homecastr Internal API
  slug: homecastr-com-internal-api
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: API health and metadata
  name: Homecastr Meta API
  slug: homecastr-com-meta-api
- baseURL: https://www.homecastr.com
  baseurl_source: declared
  description: The Permit and zoning data API from Homecastr — 5 operation(s) for permit and zoning data.
  name: Homecastr Permit and zoning data API
  slug: homecastr-com-permit-and-zoning-data-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/homecastr-com/capabilities/homecastr-com-capability-edges.yml
  title: Homecastr Business Capability Map
  type: CapabilityMap
  url: capabilities/homecastr-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/homecastr-com/data-model/homecastr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homecastr-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/homecastr-com/security/homecastr-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/homecastr-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/homecastr-com/errors/homecastr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/homecastr-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/homecastr-com/llms/homecastr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homecastr-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/homecastr-com/well-known/homecastr-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homecastr-com-security.txt
- group: auth
  href: https://artifacts.apis.io/homecastr-com/well-known/homecastr-com-homecastr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homecastr-com-homecastr-security.txt
- group: agent
  href: https://artifacts.apis.io/homecastr-com/well-known/homecastr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homecastr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/homecastr-com/hosts/homecastr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homecastr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/homecastr-com/vendors/homecastr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homecastr-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/homecastr-com/packages/homecastr-com-packages.yml
  title: ''
  type: SDKs
  url: packages/homecastr-com-packages.yml
- group: build
  href: https://artifacts.apis.io/homecastr-com/packages/homecastr-com-packages.yml
  title: ''
  type: Packages
  url: packages/homecastr-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/homecastr-com/security/homecastr-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homecastr-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homecastr-com/security/homecastr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homecastr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homecastr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://homecastr.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://homecastr.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://homecastr.com/api-docs#get-key
- group: operate
  title: ''
  type: Support
  url: https://homecastr.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://homecastr.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homecastr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homecastr.com/privacy
created: '2026-11-11'
description: Homecastr provides a foundation model for the built environment, offering parcel‑level and neighborhood‑level probabilistic home‑value forecasts across one‑to‑five‑year horizons. The platform delivers API access to forecast data, methodology, and model confidence metrics, supporting planners, public agencies, developers, investors, utilities, and data teams with free demo keys and scalable production usage.
image: https://www.homecastr.com/og-image.png
layout: provider
modified: '2026-11-11'
name: Homecastr
nav: Providers
network: true
overview: 'Homecastr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Benchmarks API, Data API, and 5 more. Tagged areas include Real Estate, Data, Forecasting, Artificial Intelligence, and Homecastr.


  Homecastr''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 58.9
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/homecastr-com/homecastr-com-2026-12-08T214903.png
security:
- kind: domain-security
  name: Homecastr Domain Security
  slug: homecastr-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Homecastr Vulnerability Disclosure
  slug: homecastr-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: homecastr-com
tags:
- Real Estate
- Data
- Forecasting
- Artificial Intelligence
- Homecastr
website: https://homecastr.com/
---
