---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Frankfurter Agentic Access
  operation_count: 13
  slug: frankfurter-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.frankfurter.dev/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Supported currency reference data
  name: Frankfurter Currencies API
  phrasing_intents:
  - id: getCurrencies
    intent: List available currencies
    question: Which currencies are available for exchange rate queries?
  phrasing_ops: 1
  slug: frankfurter-currencies-api
- baseURL: https://api.frankfurter.dev/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Central-bank and institutional data providers
  name: Frankfurter Providers API
  phrasing_intents:
  - id: getProvider
    intent: Look up one exchange rate provider
    question: Which provider publishes the exchange rate for a given currency pair?
  - id: getProviderRates
    intent: Get a provider's exchange rates
    question: What exchange rates does a specific provider publish?
  - id: getProviderRate
    intent: Get one currency pair from a provider
    question: What is the exchange rate between two currencies from a specific provider?
  - id: getProviders
    intent: List available exchange rate providers
    question: Which data providers publish exchange rates?
  phrasing_ops: 4
  slug: frankfurter-providers-api
- baseURL: https://api.frankfurter.dev/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Blended currency exchange rates
  name: Frankfurter Rates API
  phrasing_intents:
  - id: getRates
    intent: Get blended exchange rates
    question: What is the current exchange rate from EUR to USD?
  phrasing_ops: 1
  slug: frankfurter-rates-api
- baseURL: https://api.frankfurter.dev/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Coverage API from Frankfurter — 1 operation(s) for coverage.
  name: Frankfurter Coverage API
  phrasing_intents:
  - id: getCoverage
    intent: Check the date range of available rate history
    question: What is the earliest and latest date I can query exchange rates for?
  phrasing_ops: 1
  slug: frankfurter-coverage-api
- baseURL: https://api.frankfurter.dev/v2
  baseurl_source: declared
  description: The Currency API from Frankfurter — 1 operation(s) for currency.
  name: Frankfurter Currency API
  phrasing_intents:
  - id: getCurrency
    intent: Get a currency's details
    question: What does a single currency code mean, including its provider and peg?
  phrasing_ops: 1
  slug: frankfurter-currency-api
- baseURL: https://api.frankfurter.dev/v2
  baseurl_source: declared
  description: The Rate API from Frankfurter — 1 operation(s) for rate.
  name: Frankfurter Rate API
  phrasing_intents:
  - id: getRate
    intent: Get a single exchange rate
    question: What is the exchange rate from USD to EUR today?
  phrasing_ops: 1
  slug: frankfurter-rate-api
- baseURL: https://api.frankfurter.dev/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The current-rates API from Frankfurter — 1 operation(s) for current-rates.
  name: Frankfurter Current Rates API
  slug: frankfurter-current-rates-api
artifact_total: 94
collections:
- collection_type: open
  name: Frankfurter Currencies API
  slug: open-frankfurter-currencies-api
- collection_type: open
  name: Frankfurter Currencies current-rates API
  slug: open-frankfurter-current-rates-api
- collection_type: open
  name: Frankfurter Currencies historical-rates API
  slug: open-frankfurter-historical-rates-api
- collection_type: open
  name: Frankfurter Currencies metadata API
  slug: open-frankfurter-metadata-api
- collection_type: open
  name: Frankfurter Currencies Providers API
  slug: open-frankfurter-providers-api
- collection_type: open
  name: Frankfurter Currencies Rates API
  slug: open-frankfurter-rates-api
- collection_type: open
  name: Frankfurter API
  slug: open-frankfurter-v1
- collection_type: open
  name: Frankfurter API
  slug: open-frankfurter-v2
common:
- group: docs
  title: ''
  type: APIReference
  url: https://frankfurter.dev/
- group: design
  href: https://artifacts.apis.io/frankfurter/rules/frankfurter-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/frankfurter-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/frankfurter/rules/frankfurter-rules.yml
  title: ''
  type: Spectral
  url: rules/frankfurter-rules.yml
- group: design
  href: https://artifacts.apis.io/frankfurter/rules/frankfurter-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/frankfurter-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/frankfurter/json-ld/frankfurter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frankfurter-context.jsonld
- group: agent
  href: https://artifacts.apis.io/frankfurter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frankfurter/data-model/frankfurter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frankfurter-data-model.yml
- group: design
  href: https://artifacts.apis.io/frankfurter/errors/frankfurter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frankfurter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frankfurter/conformance/frankfurter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frankfurter-conformance.yml
- group: other
  href: https://artifacts.apis.io/frankfurter/overlays/frankfurter-coverage-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/frankfurter-coverage-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/frankfurter/llms/frankfurter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frankfurter-llms.txt
- group: build
  href: https://artifacts.apis.io/frankfurter/mcp/frankfurter-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/frankfurter-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/frankfurter/mcp/frankfurter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frankfurter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/frankfurter/well-known/frankfurter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frankfurter-well-known.yml
- group: other
  href: https://artifacts.apis.io/frankfurter/hosts/frankfurter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frankfurter-hosts.yml
- group: build
  href: https://artifacts.apis.io/frankfurter/integrations/frankfurter-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/frankfurter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/frankfurter/vendors/frankfurter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frankfurter-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://frankfurter.dev/playground/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.docker.com/accounts/organization/setup/orgs/
- group: other
  href: https://artifacts.apis.io/frankfurter/capabilities/frankfurter-capability-edges.yml
  title: Frankfurter Business Capability Map
  type: CapabilityMap
  url: capabilities/frankfurter-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/lineofflight/frankfurter/releases
- group: agent
  href: https://artifacts.apis.io/frankfurter/agentic-access/frankfurter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frankfurter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/frankfurter/security/frankfurter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frankfurter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frankfurter.dev
- group: docs
  title: ''
  type: Documentation
  url: https://frankfurter.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lineofflight
- group: build
  title: Frankfurter (canonical)
  type: GitHubRepository
  url: https://github.com/lineofflight/frankfurter
- group: build
  title: Frankfurter MCP Server
  type: GitHubRepository
  url: https://github.com/lineofflight/frankfurter-mcp
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/lineofflight/frankfurter/blob/main/LICENSE
- group: other
  title: Docker (Frankfurter)
  type: ContainerImage
  url: https://hub.docker.com/r/lineofflight/frankfurter
- group: other
  title: Docker (Frankfurter MCP)
  type: ContainerImage
  url: https://ghcr.io/lineofflight/frankfurter-mcp
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/lineofflight/frankfurter-mcp
- group: build
  title: Hosted MCP Endpoint
  type: Tools
  url: https://mcp.frankfurter.dev/
- group: build
  title: MCP Registry Listing
  type: Tools
  url: https://github.com/modelcontextprotocol/registry
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: operate
  title: ''
  type: Issues
  url: https://github.com/lineofflight/frankfurter/issues
- group: operate
  title: ''
  type: Forums
  url: https://github.com/lineofflight/frankfurter/discussions
- group: design
  href: https://artifacts.apis.io/frankfurter/rules/frankfurter-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/frankfurter-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/frankfurter/vocabulary/frankfurter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frankfurter-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/frankfurter/plans/frankfurter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frankfurter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/frankfurter/rate-limits/frankfurter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frankfurter-rate-limits.yml
created: '2026-05-28'
description: Frankfurter is an open-source (MIT) currency exchange rates API that blends foreign-exchange reference rates published by 50+ central banks and monetary authorities. It hosts a free, no-key public endpoint at api.frankfurter.dev (current v2 and frozen v1) and ships as a Docker image for unlimited self-hosting. Historical data extends back to 1948 and covers 201 currencies; the API serves JSON, NDJSON, and CSV.
examples:
- key_count: 4
  name: V1 Currencies Example
  slug: v1-currencies-example
- key_count: 3
  name: V1 Rates By Date Example
  slug: v1-rates-by-date-example
- key_count: 4
  name: V1 Rates Example
  slug: v1-rates-example
- key_count: 4
  name: V1 Rates On Date Example
  slug: v1-rates-on-date-example
- key_count: 6
  name: V2 Currency Detail Example
  slug: v2-currency-detail-example
- key_count: 6
  name: V2 Currency Example
  slug: v2-currency-example
- key_count: 11
  name: V2 Provider Example
  slug: v2-provider-example
- key_count: 5
  name: V2 Rate Example
  slug: v2-rate-example
features:
- description: Combines daily FX rates from 50+ central banks and monetary authorities into a consensus-filtered, outlier-rejecting blend.
  name: Blended Reference Rates
- description: JSON, NDJSON (streamed), and CSV from the same endpoint.
  name: Multi-Format Output
- description: Daily rates back to 1948 with optional week/month downsampling.
  name: Historical Time Series
- description: Active and legacy currency coverage with ISO 4217 metadata.
  name: 201 Currencies
- description: '`expand=providers` exposes each provider''s individual quote so callers can audit the blend, with `excluded: true` flags on outliers and peg overrides.'
  name: Per-Provider Expansion
- description: No keys, no accounts, no monthly or daily caps.
  name: No Authentication
- description: Single Docker image with optional SQLite volume mount.
  name: Self-Hostable
- description: Optional, no-cost provider keys for Bank Al-Maghrib, Banco de México, Banco Central de Chile, Bank of Thailand, US Federal Reserve, and the Turkish Central Bank widen self-hosted coverage.
  name: Free Upstream Provider Keys
- description: GET and OPTIONS allowed from any origin — direct browser use.
  name: Open CORS
- description: Full source on GitHub; community contributions and fork-friendly.
  name: Open Source (MIT)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frankfurter.png
integrations:
- description: Primary upstream provider (ECB reference rates).
  name: European Central Bank
- description: Optional upstream provider via free FED API key.
  name: US Federal Reserve
- description: Upstream provider (BOC) included in the blend.
  name: Bank of Canada
- description: Upstream provider (BCB).
  name: Banco Central do Brasil
- description: Optional upstream provider via free TCMB key.
  name: Turkish Central Bank
- description: Optional upstream provider via free BOT key.
  name: Bank of Thailand
- description: Optional upstream provider via free BCCh key.
  name: Banco Central de Chile
- description: Optional upstream provider via free Banxico key.
  name: Banco de México
- description: Optional upstream provider via free BAM key.
  name: Bank Al-Maghrib (Morocco)
- description: Official MCP server (lineofflight/frankfurter-mcp) registered at the MCP registry.
  name: Model Context Protocol
- description: Container distribution for self-hosting.
  name: Docker Hub / GHCR
- description: Community 'Show and Tell' for libraries and tools built on Frankfurter.
  name: GitHub Discussions
json_schemas:
- name: Coverage
  property_count: 5
  slug: frankfurter-coverage
- name: CurrencyDetail
  property_count: 6
  slug: frankfurter-currency-detail
- name: Rate
  property_count: 5
  slug: frankfurter-rate
- name: amount
  property_count: 0
  slug: v1-amount
- name: baseIn
  property_count: 0
  slug: v1-base-in
- name: base
  property_count: 0
  slug: v1-base
- name: currencies
  property_count: 0
  slug: v1-currencies
- name: date
  property_count: 0
  slug: v1-date
- name: ratesByDate
  property_count: 0
  slug: v1-rates-by-date
- name: ratesOnDate
  property_count: 4
  slug: v1-rates-on-date
- name: rates
  property_count: 0
  slug: v1-rates
- name: CurrencyDetail
  property_count: 6
  slug: v2-currency-detail
- name: Currency
  property_count: 6
  slug: v2-currency
- name: Provider
  property_count: 11
  slug: v2-provider
- name: Rate
  property_count: 5
  slug: v2-rate
json_structures:
- name: V1 Amount Structure
  property_count: 0
  slug: v1-amount-structure
- name: V1 Base In Structure
  property_count: 0
  slug: v1-base-in-structure
- name: V1 Base Structure
  property_count: 0
  slug: v1-base-structure
- name: V1 Currencies Structure
  property_count: 0
  slug: v1-currencies-structure
- name: V1 Date Structure
  property_count: 0
  slug: v1-date-structure
- name: V1 Rates By Date Structure
  property_count: 0
  slug: v1-rates-by-date-structure
- name: V1 Rates On Date Structure
  property_count: 4
  slug: v1-rates-on-date-structure
- name: V1 Rates Structure
  property_count: 0
  slug: v1-rates-structure
- name: V2 Currency Detail Structure
  property_count: 6
  slug: v2-currency-detail-structure
- name: V2 Currency Structure
  property_count: 6
  slug: v2-currency-structure
- name: V2 Provider Structure
  property_count: 11
  slug: v2-provider-structure
- name: V2 Rate Structure
  property_count: 5
  slug: v2-rate-structure
jsonld:
- class_count: 5
  name: Frankfurter Context
  property_count: 24
  slug: frankfurter-context
- class_count: 3
  name: Frankfurter V1 Context
  property_count: 4
  slug: frankfurter-v1-context
- class_count: 4
  name: Frankfurter V2 Context
  property_count: 22
  slug: frankfurter-v2-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.frankfurter.dev over HTTP; 4 tools listed.
  name: Frankfurter MCP Server
  slug: frankfurter
modified: '2026-05-29'
name: Frankfurter
nav: Providers
network: true
overview: 'Frankfurter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Currencies API, Providers API, Rates API, and 4 more. Tagged areas include Foreign Exchange, Open Source, MIT, Self-Hosted, and Public APIs.


  The Frankfurter catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  Frankfurter''s developer surface includes API reference, sandbox, getting-started guide, documentation, tooling, and 36 more developer resources.'
plans:
- name: Frankfurter Plans Pricing
  plan_count: 2
  slug: frankfurter-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Frankfurter Rate Limits
  slug: frankfurter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Frankfurter — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: frankfurter-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Frankfurter API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 1
  slug: frankfurter-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Frankfurter API Rules
  rule_count: 40
  severity_counts:
    error: 14
    hint: 0
    info: 6
    warn: 20
  slug: frankfurter-spectral-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: -1.92
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 44.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.05
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 79.1
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 25.0
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/frankfurter/frankfurter-2026-06-20T181506.png
security:
- kind: domain-security
  name: Frankfurter Domain Security
  slug: frankfurter-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-rates
  slug: get-rates
  url: https://artifacts.apis.io/frankfurter/skills/get-rates.md
slug: frankfurter
solutions:
- description: api.frankfurter.dev — no key, soft fair-use limits, ideal for prototypes and low-volume production.
  name: Public Hosted (Free)
- description: Run lineofflight/frankfurter via Docker; no application-level rate limit.
  name: Self-Hosted FOSS
- description: Drop the Frankfurter MCP server into any Claude / agent stack for natural-language FX access.
  name: MCP Tooling
tags:
- Foreign Exchange
- Open Source
- MIT
- Self-Hosted
- Public APIs
- Exchange Rates
use_cases:
- description: Embed blended FX rates into invoicing, payouts, and conversion.
  name: Treasury and Payments Pricing
- description: Convert displayed prices into the visitor's currency on page load.
  name: E-commerce Storefront Localization
- description: Backfill historical FX into BI dashboards and finance reports.
  name: Reporting and Analytics
- description: Sync ISO 4217 currency tables and provider metadata into ERPs.
  name: Reference Data Maintenance
- description: Equip Claude and other MCP-capable agents with the official Frankfurter MCP server (get_rates, convert, list_currencies, list_providers).
  name: AI Assistant Tooling
- description: Self-host inside a VPC for compliance-sensitive workloads.
  name: Private FX Service
- description: Long historical series for FX econometric studies.
  name: Academic and Research
website: https://frankfurter.dev
---
