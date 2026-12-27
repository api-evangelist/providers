---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.tradedatahub.net
  baseurl_source: spec
  description: x402 TESTNET paid retrieval. Mainnet is NOT enabled.
  name: TradeDataHub Public API Commerce API
  slug: tradedatahub-commerce-api
- baseURL: https://www.tradedatahub.net
  baseurl_source: spec
  conformant_ops: 4
  description: Dataset metadata, pricing, masked previews.
  name: TradeDataHub Public API Datasets API
  slug: tradedatahub-datasets-api
- baseURL: https://www.tradedatahub.net
  baseurl_source: spec
  conformant_ops: 5
  description: Zero-knowledge inventory discovery (coverage, states, trades, cities).
  name: TradeDataHub Public API Discovery API
  slug: tradedatahub-discovery-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/tradedatahub/mcp/tradedatahub-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tradedatahub-hosted-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.tradedatahub.net/
- group: auth
  href: https://artifacts.apis.io/tradedatahub/security/tradedatahub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradedatahub-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tradedatahub.net/developers/
- group: operate
  title: ''
  type: Support
  url: https://www.tradedatahub.net/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradedatahub.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradedatahub.net/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tradedatahub.net/faq/
- group: agent
  href: https://artifacts.apis.io/tradedatahub/llms/tradedatahub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradedatahub-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tradedatahub/plans/tradedatahub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradedatahub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradedatahub/rate-limits/tradedatahub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradedatahub-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/tradedatahub/authentication/tradedatahub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradedatahub-authentication.yml
- group: design
  href: https://artifacts.apis.io/tradedatahub/errors/tradedatahub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradedatahub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradedatahub/conventions/tradedatahub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tradedatahub-conventions.yml
- group: design
  href: https://artifacts.apis.io/tradedatahub/lifecycle/tradedatahub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradedatahub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradedatahub/conformance/tradedatahub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradedatahub-conformance.yml
- group: design
  href: https://artifacts.apis.io/tradedatahub/data-model/tradedatahub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradedatahub-data-model.yml
- group: start
  href: https://artifacts.apis.io/tradedatahub/sandbox/tradedatahub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tradedatahub-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/tradedatahub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/tradedatahub/packages/tradedatahub-packages.yml
  title: ''
  type: Packages
  url: packages/tradedatahub-packages.yml
- group: other
  href: https://artifacts.apis.io/tradedatahub/overlays/tradedatahub-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tradedatahub-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/tradedatahub/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: commercial
  href: https://artifacts.apis.io/tradedatahub/terms/tradedatahub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradedatahub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradedatahub/privacy/tradedatahub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradedatahub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradedatahub/eligibility/tradedatahub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradedatahub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tradedatahub/data-license/tradedatahub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradedatahub-data-license.yml
created: '2026-08-29'
description: A marketplace API for downloadable CSV datasets of verified U.S. contractor and trade-business listings. Offers a free, unauthenticated REST discovery API under /api/v1/ (coverage, states, trades, cities, datasets, previews, pricing) plus paid dataset retrieval via x402 (testnet-only, Base Sepolia). Backed by an OpenAPI 3.1.0 contract and llms.txt/llms-full.txt agent guides.
examples:
- key_count: 3
  name: TradeDataHub Public API Cities Texas Response
  slug: tradedatahub-cities-texas-response
- key_count: 9
  name: TradeDataHub Public API Coverage Response
  slug: tradedatahub-coverage-response
- key_count: 12
  name: TradeDataHub Public API Dataset Detail Response
  slug: tradedatahub-dataset-detail-response
- key_count: 3
  name: TradeDataHub Public API Datasets Response
  slug: tradedatahub-datasets-response
- key_count: 2
  name: TradeDataHub Public API Error 404 Response
  slug: tradedatahub-error-404-response
- key_count: 7
  name: TradeDataHub Public API Preview Response
  slug: tradedatahub-preview-response
- key_count: 12
  name: TradeDataHub Public API Price Response
  slug: tradedatahub-price-response
- key_count: 2
  name: TradeDataHub Public API States Response
  slug: tradedatahub-states-response
- key_count: 2
  name: TradeDataHub Public API Teaser Response
  slug: tradedatahub-teaser-response
- key_count: 2
  name: TradeDataHub Public API Trades Response
  slug: tradedatahub-trades-response
finops:
- has_sources: true
  method: derived
  name: TradeDataHub Public API Finops
  primary_unit: csv dataset
  service_category: ''
  slug: tradedatahub-finops
  template: false
layout: provider
modified: '2026-08-29'
name: TradeDataHub Public API
nav: Providers
network: true
overview: 'TradeDataHub Public API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Commerce API, Datasets API, and Discovery API. Tagged areas include contractor data, B2B Data, Business Listings, Datasets, and CSV.


  The TradeDataHub Public API catalog on APIs.io includes 1 Spectral governance ruleset.


  TradeDataHub Public API''s developer surface includes support, pricing, authentication, sandbox, code examples, and 21 more developer resources.'
plans:
- name: TradeDataHub Public API Plans Pricing
  plan_count: 5
  slug: tradedatahub-plans-pricing
- name: TradeDataHub Public API Price Estimates
  plan_count: 0
  slug: tradedatahub-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: TradeDataHub Public API Rate Limits
  slug: tradedatahub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: TradeDataHub Public API API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: tradedatahub-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 44.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.23
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 12.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 43.6
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 45.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tradedatahub/tradedatahub-2026-09-02T164042.png
security:
- kind: authentication
  name: TradeDataHub Public API Authentication
  slug: tradedatahub-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: TradeDataHub Public API Domain Security
  slug: tradedatahub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: tradedatahub-enumerate-catalog
  slug: tradedatahub-enumerate-catalog
  url: https://artifacts.apis.io/tradedatahub/skills/tradedatahub-enumerate-catalog.md
- name: tradedatahub-price-and-preview-before-buying
  slug: tradedatahub-price-and-preview-before-buying
  url: https://artifacts.apis.io/tradedatahub/skills/tradedatahub-price-and-preview-before-buying.md
slug: tradedatahub
tags:
- contractor data
- B2B Data
- Business Listings
- Datasets
- CSV
- Lead Generation
- Sales Intelligence
- x402
- Agent-Native
- llms.txt
- OpenAPI
website: https://www.tradedatahub.net/
---
