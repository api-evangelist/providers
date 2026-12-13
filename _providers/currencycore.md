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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CurrencyCore Agentic Access
  operation_count: 15
  slug: currencycore-agentic-access
  summary_line: 15 operations
api_count: 2
apis:
- description: Edge-native currency exchange, PPP, and FX analytics API.
  name: CurrencyCore API
  slug: currencycore-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: Natural-language currency questions answered from the same deterministic reference data and tools.
  name: CurrencyCore AI API
  slug: currencycore-ai-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: 'Quantitative FX analytics: annualized volatility, Pearson correlation, maximum drawdown, safe-haven scoring, and mean reversion.'
  name: CurrencyCore Analytics API
  slug: currencycore-analytics-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: Convert an amount between two currencies, optionally adjusted for purchasing power parity.
  name: CurrencyCore Conversion API
  slug: currencycore-conversion-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: The CurrencyCore API from CurrencyCore — 15 operation(s) for currencycore.
  name: CurrencyCore Currency Core API
  slug: currencycore-currencycore-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: Dense historical FX series and analysis (trend, change, strength, movers) back to 1949 where the pair exists.
  name: CurrencyCore History API
  slug: currencycore-history-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: IMF World Economic Outlook PPP conversion factors, historical factors, and country comparisons.
  name: CurrencyCore Purchasing power parity API
  slug: currencycore-purchasing-power-parity-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: Current reference-rate snapshots for USD or any base currency, sourced from the European Central Bank.
  name: CurrencyCore Rates API
  slug: currencycore-rates-api
- baseURL: https://api.currency-core.com/v1
  baseurl_source: declared
  description: Public, unmetered ISO 4217 currencies and ISO 3166 countries with their official currencies.
  name: CurrencyCore Reference data API
  slug: currencycore-reference-data-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/currencycore/agentic-access/currencycore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/currencycore-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/currencycore/mcp/currencycore-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/currencycore-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/currencycore/well-known/currencycore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/currencycore-security.txt
- group: auth
  href: https://artifacts.apis.io/currencycore/security/currencycore-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/currencycore-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/currencycore/security/currencycore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/currencycore-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/currencycore/rules/currencycore-provider-rules.yml
  title: ''
  type: Spectral
  url: rules/currencycore-provider-rules.yml
- group: design
  href: https://artifacts.apis.io/currencycore/vocabulary/currencycore-provider-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/currencycore-provider-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/currencycore/conformance/currencycore-provider-conformance.yml
  title: ''
  type: Conformance
  url: conformance/currencycore-provider-conformance.yml
- group: other
  href: https://artifacts.apis.io/currencycore/overlays/currencycore-provider-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/currencycore-provider-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.currency-core.com
- group: docs
  title: ''
  type: APIReference
  url: https://currency-core.com/docs/openapi/
- group: auth
  title: ''
  type: Authentication
  url: https://currency-core.com/authentication/currencycore-authentication.yml
- group: auth
  title: ''
  type: OAuthScopes
  url: https://currency-core.com/authentication/currencycore-oauth-scopes.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://currency-core.com/rate-limits/currencycore-rate-limits.yml
- group: design
  title: ''
  type: ErrorCatalog
  url: https://currency-core.com/errors/currencycore-problem-types.yml
- group: commercial
  title: ''
  type: Plans
  url: https://currency-core.com/plans/currencycore-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.currency-core.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.currency-core.com/login
- group: start
  title: ''
  type: Console
  url: https://app.currency-core.com/dashboard
- group: operate
  title: ''
  type: Deprecation
  url: https://currency-core.com/deprecation/
- group: operate
  title: ''
  type: DeprecationSchedule
  url: https://currency-core.com/deprecation/currencycore-deprecation-schedule.yml
- group: auth
  title: ''
  type: Security
  url: https://currency-core.com/security/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://currency-core.com/.well-known/security.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://currency-core.com/trust/
- group: auth
  title: ''
  type: Compliance
  url: https://currency-core.com/trust/#compliance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CurrencyCore
- group: operate
  title: ''
  type: Support
  url: https://currency-core.com/docs/guides/support/
- group: build
  title: ''
  type: SDK
  url: https://www.npmjs.com/package/@currencycore/sdk
- group: build
  title: ''
  type: SDK
  url: https://pypi.org/project/currencycore/
- group: build
  title: ''
  type: SDK
  url: https://pub.dev/packages/currencycore
- group: build
  title: ''
  type: SDK
  url: https://jitpack.io/#CurrencyCore/currencycore-kotlin
- group: build
  title: ''
  type: SDK
  url: https://github.com/CurrencyCore/currencycore-swift
- group: build
  title: ''
  type: Postman
  url: https://currency-core.com/postman_collection.json
- group: agent
  title: ''
  type: AgentSkill
  url: https://currency-core.com/skills/currencycore-fx-convert.md
- group: agent
  title: ''
  type: AgentSkill
  url: https://currency-core.com/skills/currencycore-ppp-localize.md
- group: agent
  title: ''
  type: AgentSkill
  url: https://currency-core.com/skills/currencycore-fx-analyze.md
- group: agent
  title: ''
  type: AgentSkills
  url: https://currency-core.com/skills/_index.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.currency-core.com/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://currency-core.com/mcp/currencycore-mcp.yml
- group: other
  title: ''
  type: APICatalog
  url: https://currency-core.com/.well-known/api-catalog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://currency-core.com/llms.txt
- group: build
  title: ''
  type: Examples
  url: https://currency-core.com/examples/
- group: design
  title: ''
  type: Spectral
  url: https://currency-core.com/rules/currencycore-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://currency-core.com/vocabulary/currencycore-vocabulary.yml
- group: design
  title: ''
  type: Conformance
  url: https://currency-core.com/conformance/currencycore-conformance.yml
- group: other
  title: ''
  type: Overlay
  url: https://currency-core.com/overlays/currencycore-overlay.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://currency-core.com/json-ld/currencycore-context.jsonld
- group: design
  title: ''
  type: Idempotency
  url: https://currency-core.com/idempotency/currencycore-idempotency.yml
- group: commercial
  title: ''
  type: DataLicense
  url: https://currency-core.com/data-license/
- group: other
  title: ''
  type: Eligibility
  url: https://currency-core.com/terms/#acceptable-use
- group: docs
  title: ''
  type: AIPreferences
  url: https://currency-core.com/ai-preferences/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://currency-core.com/privacy/#your-rights
- group: other
  title: ''
  type: Subprocessors
  url: https://currency-core.com/privacy/#subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://currency-core.com/privacy/#international-transfers
- group: operate
  title: ''
  type: IncidentNotification
  url: https://currency-core.com/trust/#incident-notification
- group: other
  title: ''
  type: ExitAssistance
  url: https://currency-core.com/trust/#exit
- group: operate
  title: ''
  type: SupportLifetime
  url: https://currency-core.com/deprecation/#support-lifetime
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://currency-core.com/ai-preferences/#training-data
- group: other
  title: ''
  type: AITransparency
  url: https://currency-core.com/docs/ai-grounding/
- group: other
  href: https://artifacts.apis.io/currencycore/capabilities/currencycore-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/currencycore-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/currencycore/json-ld/currencycore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/currencycore-context.jsonld
- group: design
  href: https://artifacts.apis.io/currencycore/vocabulary/currencycore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/currencycore-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/currencycore/conformance/currencycore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/currencycore-conformance.yml
- group: operate
  href: https://artifacts.apis.io/currencycore/rate-limits/currencycore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/currencycore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/currencycore/plans/currencycore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/currencycore-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/currencycore/data-model/currencycore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/currencycore-data-model.yml
- group: operate
  href: https://artifacts.apis.io/currencycore/changelog/currencycore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/currencycore-changelog.yml
- group: auth
  href: https://artifacts.apis.io/currencycore/authentication/currencycore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/currencycore-authentication.yml
- group: design
  href: https://artifacts.apis.io/currencycore/errors/currencycore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/currencycore-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/currencycore/llms/currencycore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/currencycore-llms.txt
- group: agent
  href: https://artifacts.apis.io/currencycore/well-known/currencycore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/currencycore-well-known.yml
- group: other
  href: https://artifacts.apis.io/currencycore/hosts/currencycore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/currencycore-hosts.yml
- group: other
  href: https://artifacts.apis.io/currencycore/vendors/currencycore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/currencycore-vendors.yml
- group: build
  href: https://artifacts.apis.io/currencycore/packages/currencycore-packages.yml
  title: ''
  type: SDKs
  url: packages/currencycore-packages.yml
- group: build
  href: https://artifacts.apis.io/currencycore/packages/currencycore-packages.yml
  title: ''
  type: Packages
  url: packages/currencycore-packages.yml
- group: company
  title: ''
  type: Website
  url: https://currency-core.com
- group: company
  title: ''
  type: Website
  url: https://currency-core.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://currency-core.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://currency-core.com/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://currency-core.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://currency-core.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://currency-core.com/docs/guides/changelog/
- group: company
  title: ''
  type: Blog
  url: https://currency-core.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://currency-core.com/docs/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://currency-core.com/docs/api/
- group: auth
  href: https://artifacts.apis.io/currencycore/security/currencycore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/currencycore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://currency-core.com
- group: docs
  title: ''
  type: Documentation
  url: https://currency-core.com/docs
created: '2026-12-04'
description: CurrencyCore provides an edge‑native currency exchange, purchasing power parity (PPP), and foreign exchange analytics platform covering over 170 currencies. It offers real‑time and historical rates, AI‑enhanced insights, and a streaming MCP interface for seamless integration into financial, e‑commerce, and data‑driven applications. The service delivers deterministic reference data, advanced analytics such as volatility, correlation, and safe‑haven scoring, as well as conversion tools adjusted for PPP, enabling developers to build robust financial products and pricing engines.
image: https://currency-core.com/og-image.png
json_schemas:
- name: AiResponse
  property_count: 5
  slug: currencycore-ai-response
- name: ConvertResponse
  property_count: 8
  slug: currencycore-convert-response
- name: CountriesResponse
  property_count: 0
  slug: currencycore-countries-response
- name: CurrenciesResponse
  property_count: 0
  slug: currencycore-currencies-response
- name: DrawdownResponse
  property_count: 7
  slug: currencycore-drawdown-response
- name: HistoryAnalysisResponse
  property_count: 9
  slug: currencycore-history-analysis-response
- name: MeanReversionResponse
  property_count: 5
  slug: currencycore-mean-reversion-response
- name: PppAnalysisResponse
  property_count: 6
  slug: currencycore-ppp-analysis-response
- name: RatesByBaseResponse
  property_count: 6
  slug: currencycore-rates-by-base-response
- name: RatesResponse
  property_count: 5
  slug: currencycore-rates-response
- name: SafeHavenResponse
  property_count: 6
  slug: currencycore-safe-haven-response
jsonld:
- class_count: 14
  name: Currencycore Context
  property_count: 31
  slug: currencycore-context
layout: provider
mcp_servers:
- description: ''
  name: CurrencyCore MCP server
  slug: currencycore-mcp-server
- description: ''
  name: CurrencyCore MCP manifest
  slug: currencycore-mcp-manifest
modified: '2026-12-04'
name: CurrencyCore
nav: Providers
network: true
overview: 'CurrencyCore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including AI API, Analytics API, Conversion API, and 6 more. Tagged areas include Finance, Currency, Exchange, and Analytics.


  The CurrencyCore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CurrencyCore''s developer surface includes API reference, authentication, signup flow, developer console, support, SDKs, code examples, and 81 more developer resources.'
plans:
- name: CurrencyCore Plans Pricing
  plan_count: 6
  slug: currencycore-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 12
  name: CurrencyCore Rate Limits
  slug: currencycore-rate-limits
rules:
- authorship: provider
  effective_rule_count: 8
  extends: []
  name: CurrencyCore — provider rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: currencycore-provider-rules
score:
  band: exemplar
  composite: 91.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.47
      facet: regulatory
      mean: 20.6
      score: 70.4
      weight: 0.15
    base: 83.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 91.08
  coverage:
    artifact_dirs: 29
    catalog_earned: 95.0
    catalog_earned_first_party: 39.0
    catalog_gap: 20.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 37.6
  facets:
    access_clarity: 80.9
    contract_governance: 75.8
    contract_quality: 84.7
    developer_ergonomics: 90.0
    discoverability: 83.3
    operational_transparency: 83.3
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 70.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CurrencyCore Authentication
  slug: currencycore-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CurrencyCore Domain Security
  slug: currencycore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CurrencyCore Vulnerability Disclosure
  slug: currencycore-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CurrencyCore Trust Center
  slug: currencycore-trust-center
  summary_line: trust center published
slug: currencycore
tags:
- Finance
- Currency
- Exchange
- Analytics
website: https://currency-core.com
---
