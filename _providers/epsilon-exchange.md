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
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for the Epsilon order engine on Robinhood Chain.
  name: Epsilon Public API
  slug: epsilon-public-api
- baseURL: https://api.epsilon.exchange
  baseurl_source: declared
  description: Public API for the Epsilon order engine on Robinhood Chain. Quotes, routes, market data, and EIP-712 signed order submission (limit, stop-loss, DCA, trailing). Authenticate with an API key (`X-API-Key
  name: Epsilon Public API API
  slug: epsilon-public-api-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/epsilon-exchange/rules/epsilon-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/epsilon-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/epsilon-exchange/json-ld/epsilon-exchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/epsilon-exchange-context.jsonld
- group: design
  href: https://artifacts.apis.io/epsilon-exchange/vocabulary/epsilon-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epsilon-exchange-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/epsilon-exchange/rate-limits/epsilon-exchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epsilon-exchange-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epsilon-exchange/plans/epsilon-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epsilon-exchange-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/epsilon-exchange/data-model/epsilon-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epsilon-exchange-data-model.yml
- group: auth
  href: https://artifacts.apis.io/epsilon-exchange/authentication/epsilon-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epsilon-exchange-authentication.yml
- group: design
  href: https://artifacts.apis.io/epsilon-exchange/errors/epsilon-exchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epsilon-exchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epsilon-exchange/conformance/epsilon-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epsilon-exchange-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epsilon-exchange/llms/epsilon-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epsilon-exchange-llms.txt
- group: agent
  href: https://artifacts.apis.io/epsilon-exchange/well-known/epsilon-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epsilon-exchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/epsilon-exchange/hosts/epsilon-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epsilon-exchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/epsilon-exchange/vendors/epsilon-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epsilon-exchange-vendors.yml
- group: build
  href: https://artifacts.apis.io/epsilon-exchange/packages/epsilon-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/epsilon-exchange-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.epsilon.exchange/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@epsilon-exchange/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.epsilon.exchange/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.epsilon.exchange/api/
- group: auth
  href: https://artifacts.apis.io/epsilon-exchange/security/epsilon-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epsilon-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epsilon.exchange/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.epsilon.exchange/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.epsilon.exchange/
- group: company
  title: ''
  type: Blog
  url: https://www.epsilon.exchange/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epsilon.exchange/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epsilon.exchange/privacy
created: '2026-11-07'
description: Epsilon is a trading platform on the Robinhood Chain offering advanced order types such as limit, stop loss, DCA, and trailing stops for memecoins and real‑world assets. It provides a self‑custodial wallet, real‑time market analytics, AI‑driven trade assistance, and a REST API for quotes, order routing, placement, and market data. Users can earn rewards, access a developer dashboard, and integrate via SDKs in TypeScript and Python.
image: https://epsilon.exchange/opengraph-image?caeb741fdfaa91c3
jsonld:
- class_count: 1
  name: Epsilon Exchange Context
  property_count: 2
  slug: epsilon-exchange-context
layout: provider
modified: '2026-11-07'
name: Epsilon
nav: Providers
network: true
overview: 'Epsilon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API API, and 1 more. Tagged areas include Trading, DeFi, Cryptocurrency, Advanced Orders, and Robinhood Chain.


  The Epsilon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Epsilon''s developer surface includes authentication, changelog, API reference, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Epsilon Plans Pricing
  plan_count: 3
  slug: epsilon-exchange-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: Epsilon Rate Limits
  slug: epsilon-exchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Epsilon API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 1
  slug: epsilon-exchange-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.24
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 46.4
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Epsilon Authentication
  slug: epsilon-exchange-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Epsilon Domain Security
  slug: epsilon-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epsilon-exchange
tags:
- Trading
- DeFi
- Cryptocurrency
- Advanced Orders
- Robinhood Chain
website: https://epsilon.exchange/
---
