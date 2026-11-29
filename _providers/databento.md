---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 91
  human_in_the_loop: 2
  name: Databento Agentic Access
  operation_count: 279
  slug: databento-agentic-access
  summary_line: 279 operations · 91 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: Discovery and cost-estimation endpoints for the historical catalog. List publishers, datasets, schemas, and fields; look up per-dataset date ranges and data-quality conditions; and pre-compute the rec
  name: Databento Metadata API
  slug: databento-metadata-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: Resolves symbols between Databento's symbology systems - raw symbol, instrument ID, parent, and continuous contract - for a dataset over a date range. Lets consumers map tickers, exchange instrument I
  name: Databento Symbology API
  slug: databento-symbology-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: 'Submits asynchronous batch jobs that materialize large historical requests into downloadable flat files (DBN, CSV, or JSON), optionally split by day, symbol, or size. Submit a job, list your jobs and '
  name: Databento Batch API
  slug: databento-batch-api
- description: 'Low-latency live market data delivered over a raw TCP binary streaming protocol using Databento Binary Encoding (DBN) - the same normalized schemas as the historical API. Sessions authenticate with a '
  name: Databento Live Streaming API
  slug: databento-live-streaming-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: Reference and non-price data that complements the market data feeds - a security master (instrument definitions and identifiers), corporate actions (splits, dividends, symbol changes, and other events
  name: Databento Reference API
  slug: databento-reference-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The adjustment_factors API from Databento — 1 operation(s) for adjustment_factors.
  name: Databento Adjustment Factors API
  slug: databento-adjustment-factors-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The analytics API from Databento — 1 operation(s) for analytics.
  name: Databento Analytics API
  slug: databento-analytics-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The auth API from Databento — 12 operation(s) for auth.
  name: Databento Auth API
  slug: databento-auth-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The billing API from Databento — 14 operation(s) for billing.
  name: Databento Billing API
  slug: databento-billing-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The corporate_actions API from Databento — 1 operation(s) for corporate_actions.
  name: Databento Corporate Actions API
  slug: databento-corporate-actions-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The Databento OpenAPI Specification API from Databento — 1 operation(s) for databento openapi specification.
  name: Databento OpenAPI Specification API
  slug: databento-databento-openapi-specification-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The dataset API from Databento — 17 operation(s) for dataset.
  name: Databento Dataset API
  slug: databento-dataset-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The display API from Databento — 1 operation(s) for display.
  name: Databento Display API
  slug: databento-display-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The docs API from Databento — 3 operation(s) for docs.
  name: Databento Docs API
  slug: databento-docs-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The instrument API from Databento — 3 operation(s) for instrument.
  name: Databento Instrument API
  slug: databento-instrument-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The latency API from Databento — 6 operation(s) for latency.
  name: Databento Latency API
  slug: databento-latency-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The licensing API from Databento — 12 operation(s) for licensing.
  name: Databento Licensing API
  slug: databento-licensing-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The log_post_param_vals API from Databento — 70 operation(s) for log_post_param_vals.
  name: Databento Log Post Param Vals API
  slug: databento-log-post-param-vals-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The registration API from Databento — 9 operation(s) for registration.
  name: Databento Registration API
  slug: databento-registration-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The security_master API from Databento — 2 operation(s) for security_master.
  name: Databento Security Master API
  slug: databento-security-master-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The teams API from Databento — 11 operation(s) for teams.
  name: Databento Teams API
  slug: databento-teams-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The usage API from Databento — 11 operation(s) for usage.
  name: Databento Usage API
  slug: databento-usage-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: The users API from Databento — 28 operation(s) for users.
  name: Databento Users API
  slug: databento-users-api
- baseURL: https://hist.databento.com/v0
  baseurl_source: declared
  description: Stream historical records for a symbol set over a time range.
  name: Databento Time Series API
  slug: databento-time-series-api
artifact_total: 48
collections:
- collection_type: postman
  name: Databento Historical and Reference Batch API
  slug: postman-databento-batch-api
- collection_type: postman
  name: Databento Historical and Reference Batch Metadata API
  slug: postman-databento-metadata-api
- collection_type: postman
  name: Databento Historical and Batch Reference API
  slug: postman-databento-reference-api
- collection_type: postman
  name: Databento Historical and Reference Batch Symbology API
  slug: postman-databento-symbology-api
- collection_type: postman
  name: Databento Historical and Reference Batch Timeseries API
  slug: postman-databento-timeseries-api
- collection_type: open
  name: Databento Historical and Reference Batch API
  slug: open-databento-batch-api
- collection_type: open
  name: Databento Historical and Reference Batch Metadata API
  slug: open-databento-metadata-api
- collection_type: open
  name: Databento OpenAPI specification
  slug: open-databento-platform-openapi-official
- collection_type: open
  name: Databento Historical and Batch Reference API
  slug: open-databento-reference-api
- collection_type: open
  name: Databento Historical and Reference Batch Symbology API
  slug: open-databento-symbology-api
- collection_type: open
  name: Databento Historical and Reference Batch Timeseries API
  slug: open-databento-timeseries-api
- collection_type: open
  name: Databento Historical and Reference API
  slug: open-databento
common:
- group: other
  href: https://artifacts.apis.io/databento/capabilities/databento-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/databento-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/databento/overview
- group: docs
  href: https://artifacts.apis.io/databento/openapi/_original/databento-platform-openapi-official.json
  title: ''
  type: OpenAPI
  url: openapi/_original/databento-platform-openapi-official.json
- group: other
  href: https://artifacts.apis.io/databento/overlays/databento-platform-official-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/databento-platform-official-overlay.yaml
- group: build
  href: https://artifacts.apis.io/databento/packages/databento-packages.yml
  title: ''
  type: Packages
  url: packages/databento-packages.yml
- group: build
  href: https://artifacts.apis.io/databento/packages/databento-packages.yml
  title: ''
  type: SDKs
  url: packages/databento-packages.yml
- group: agent
  href: https://artifacts.apis.io/databento/mcp/databento-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/databento-mcp.yml
- group: agent
  href: https://artifacts.apis.io/databento/llms/databento-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databento-llms.txt
- group: design
  href: https://artifacts.apis.io/databento/conformance/databento-conformance.yml
  title: ''
  type: Conformance
  url: conformance/databento-conformance.yml
- group: design
  href: https://artifacts.apis.io/databento/errors/databento-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/databento-problem-types.yml
- group: design
  href: https://artifacts.apis.io/databento/lifecycle/databento-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/databento-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.databento.com
- group: operate
  title: ''
  type: Deprecation
  url: https://databento.com/docs/api-reference-historical/basics/versioning
- group: design
  href: https://artifacts.apis.io/databento/conventions/databento-conventions.yml
  title: ''
  type: Conventions
  url: conventions/databento-conventions.yml
- group: operate
  href: https://artifacts.apis.io/databento/changelog/databento-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/databento-changelog.yml
- group: build
  href: https://artifacts.apis.io/databento/cli/databento-cli.yml
  title: ''
  type: CLI
  url: cli/databento-cli.yml
- group: design
  href: https://artifacts.apis.io/databento/data-model/databento-data-model.yml
  title: ''
  type: DataModel
  url: data-model/databento-data-model.yml
- group: agent
  href: https://artifacts.apis.io/databento/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.databento.com
- group: commercial
  title: ''
  type: Pricing
  url: https://databento.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://databento.com/support
- group: start
  title: ''
  type: SignUp
  url: https://databento.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.databento.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.databento.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://databento.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://databento.com/docs/api-reference-historical
- group: build
  href: https://artifacts.apis.io/databento/collections/databento.postman_collection.json
  title: ''
  type: Postman
  url: collections/databento.postman_collection.json
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://databento.com/docs/release-notes
- group: auth
  href: https://artifacts.apis.io/databento/security/databento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databento-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/databento/scopes/databento-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/databento-scopes.yml
- group: auth
  href: https://artifacts.apis.io/databento/authentication/databento-authentication.yml
  title: ''
  type: Authentication
  url: authentication/databento-authentication.yml
- group: agent
  href: https://artifacts.apis.io/databento/agentic-access/databento-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/databento-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/databento
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/databento
- group: company
  title: ''
  type: Website
  url: https://databento.com
- group: docs
  title: ''
  type: Documentation
  url: https://databento.com/docs
- group: commercial
  href: https://artifacts.apis.io/databento/plans/databento-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/databento-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/databento/rate-limits/databento-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/databento-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/databento/finops/databento-finops.yml
  title: ''
  type: FinOps
  url: finops/databento-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://databento.com/blog
- group: commercial
  href: https://artifacts.apis.io/databento/terms/databento-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/databento-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/databento/eligibility/databento-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/databento-eligibility.yml
created: '2026-07-11'
description: Databento is a market data platform that delivers historical and live financial market data through a single, normalized API. It covers equities, futures, options, and other asset classes across major venues, with full order book depth (MBO/MBP), trades, OHLCV bars, and reference data. Historical data is served over a REST HTTP API (hist.databento.com) with pay-as-you-go billing per byte streamed, while live data is delivered over a low-latency raw TCP binary protocol using Databento Binary Encoding (DBN). Official Python, C++, and Rust client libraries wrap both surfaces, and a Reference API provides security master, corporate actions, and adjustment factor data.
finops:
- has_sources: true
  method: derived
  name: Databento Finops
  primary_unit: license fees
  service_category: ''
  slug: databento-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/databento.png
layout: provider
modified: '2026-09-16'
name: Databento
nav: Providers
network: true
overview: 'Databento publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Metadata API, Symbology API, Batch API, and 21 more. Tagged areas include Market Data, Financial Data, Reference Data, Historical Market Data, and Trading.


  The Databento catalog on APIs.io includes 1 Spectral governance ruleset.


  Databento''s developer surface includes changelog, CLI, pricing, support, signup flow, getting-started guide, API reference, and 35 more developer resources.'
plans:
- name: Databento Plans Pricing
  plan_count: 4
  slug: databento-plans-pricing
- name: Databento Price Estimates
  plan_count: 0
  slug: databento-price-estimates
random_paper: 10
rate_limits:
- limit_count: 5
  name: Databento Rate Limits
  slug: databento-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Databento API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 14
  slug: databento-rules
scopes:
- name: Databento Scopes
  scope_count: 0
  slug: databento-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 20.6
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 64.9
    discoverability: 66.1
    operational_transparency: 52.4
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 21.7
      derived: 0
      marker_coverage: 78.3
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/databento/databento-2026-07-22T202314.png
security:
- kind: authentication
  name: Databento Authentication
  slug: databento-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Databento Domain Security
  slug: databento-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Batch download of large historical extracts
  slug: databento-batch-download
- name: Cost-aware historical data pull
  slug: databento-cost-aware-historical-pull
- name: Resolve symbology and enrich with reference data
  slug: databento-symbology-and-reference
slug: databento
tags:
- Market Data
- Financial Data
- Reference Data
- Historical Market Data
- Trading
website: https://databento.com
---
