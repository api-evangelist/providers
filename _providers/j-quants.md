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
    agent_skills: documented
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: J-Quants Agentic Access
  operation_count: 21
  slug: j-quants-agentic-access
  summary_line: 21 operations · 2 acting
api_count: 1
apis:
- description: The J-Quants API (V2) is a data distribution service operated by Japan Exchange Group (JPX) that makes it easy to obtain cleansed financial data such as Japanese stock prices and financials in histori
  name: J-Quants API
  slug: j-quants-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Derivatives API from J-Quants — 2 operation(s) for derivatives.
  name: J-Quants Derivatives API
  slug: j-quants-derivatives-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Equities API from J-Quants — 1 operation(s) for equities.
  name: J-Quants Equities API
  slug: j-quants-equities-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Fins API from J-Quants — 4 operation(s) for fins.
  name: J-Quants Fins API
  slug: j-quants-fins-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Indices API from J-Quants — 1 operation(s) for indices.
  name: J-Quants Indices API
  slug: j-quants-indices-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Listed API from J-Quants — 1 operation(s) for listed.
  name: J-Quants Listed API
  slug: j-quants-listed-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Markets API from J-Quants — 7 operation(s) for markets.
  name: J-Quants Markets API
  slug: j-quants-markets-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Option API from J-Quants — 1 operation(s) for option.
  name: J-Quants Option API
  slug: j-quants-option-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Prices API from J-Quants — 2 operation(s) for prices.
  name: J-Quants Prices API
  slug: j-quants-prices-api
- baseURL: https://api.jquants.com/
  baseurl_source: declared
  description: The Token API from J-Quants — 2 operation(s) for token.
  name: J-Quants Token API
  slug: j-quants-token-api
artifact_total: 28
collections:
- collection_type: open
  name: J-Quants Derivatives API
  slug: open-j-quants-derivatives-api
- collection_type: open
  name: J-Quants Derivatives Equities API
  slug: open-j-quants-equities-api
- collection_type: open
  name: J-Quants Derivatives Fins API
  slug: open-j-quants-fins-api
- collection_type: open
  name: J-Quants Derivatives Indices API
  slug: open-j-quants-indices-api
- collection_type: open
  name: J-Quants Derivatives Listed API
  slug: open-j-quants-listed-api
- collection_type: open
  name: J-Quants Derivatives Markets API
  slug: open-j-quants-markets-api
- collection_type: open
  name: J-Quants Derivatives Option API
  slug: open-j-quants-option-api
- collection_type: open
  name: J-Quants Derivatives Prices API
  slug: open-j-quants-prices-api
- collection_type: open
  name: J-Quants Derivatives Token API
  slug: open-j-quants-token-api
- collection_type: open
  name: J-Quants API
  slug: open-j-quants
common:
- group: operate
  href: https://artifacts.apis.io/j-quants/changelog/j-quants-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/j-quants-changelog.yml
- group: design
  href: https://artifacts.apis.io/j-quants/rules/j-quants-rules.yml
  title: ''
  type: Spectral
  url: rules/j-quants-rules.yml
- group: design
  href: https://artifacts.apis.io/j-quants/vocabulary/j-quants-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/j-quants-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/j-quants/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/j-quants/conventions/j-quants-conventions.yml
  title: ''
  type: Conventions
  url: conventions/j-quants-conventions.yml
- group: design
  href: https://artifacts.apis.io/j-quants/conformance/j-quants-conformance.yml
  title: ''
  type: Conformance
  url: conformance/j-quants-conformance.yml
- group: agent
  href: https://artifacts.apis.io/j-quants/llms/j-quants-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/j-quants-llms.txt
- group: other
  href: https://artifacts.apis.io/j-quants/hosts/j-quants-hosts.yml
  title: ''
  type: Hosts
  url: hosts/j-quants-hosts.yml
- group: other
  href: https://artifacts.apis.io/j-quants/vendors/j-quants-vendors.yml
  title: ''
  type: Vendors
  url: vendors/j-quants-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://jpx-jquants.com/help
- group: start
  title: ''
  type: Login
  url: https://jpx-jquants.com/ja/login
- group: docs
  title: ''
  type: Documentation
  url: https://jpx-jquants.com/ja/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://jpx-jquants.com/ja/spec/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.jquants.com/v2/equities/master</code
- group: commercial
  href: https://artifacts.apis.io/j-quants/plans/j-quants-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/j-quants-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/j-quants/rate-limits/j-quants-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/j-quants-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/j-quants/finops/j-quants-finops.yml
  title: ''
  type: FinOps
  url: finops/j-quants-finops.yml
- group: agent
  href: https://artifacts.apis.io/j-quants/agentic-access/j-quants-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/j-quants-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/j-quants/security/j-quants-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/j-quants-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/j-quants/authentication/j-quants-authentication.yml
  title: ''
  type: Authentication
  url: authentication/j-quants-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/J-Quants
- group: company
  title: ''
  type: Website
  url: https://jpx-jquants.com/
- group: company
  title: ''
  type: Blog
  url: https://qiita.com/j_quants
- group: agent
  title: ''
  type: LlmsText
  url: https://jpx-jquants.com/llms.txt
coverage:
  checked: '2026-12-09'
  detail: Provider documentation is HTML pages without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://jpx-jquants.com/ja/spec/quickstart
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-12'
description: J-Quants, operated by the Japan Exchange Group (JPX), provides a professional‑grade financial data API that delivers clean, historical Japanese market data to retail investors, analysts, and developers. The service offers extensive stock price histories, financial statements, index information, and derivative data, all accessible via a simple REST interface with API‑key authentication. By handling data collection, cleaning, and normalization, J‑Quants enables users to focus on analysis, AI‑driven insights, and application development without the overhead of raw data sourcing. Plans include a free tier and paid options for higher data volumes and additional market coverage.
finops:
- has_sources: false
  method: generated
  name: J-Quants Finops
  primary_unit: request
  service_category: API
  slug: j-quants-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/j-quants.png
layout: provider
modified: '2026-04-28'
name: J-Quants
nav: Providers
network: true
overview: 'J-Quants publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Derivatives API, Equities API, Fins API, and 7 more. Tagged areas include Financial Data, Investment, Japan, Stock Market, and Data Platform.


  The J-Quants catalog on APIs.io includes 1 Spectral governance ruleset.


  J-Quants'' developer surface includes changelog, support, documentation, getting-started guide, authentication, engineering blog, and 18 more developer resources.'
plans:
- name: J-Quants Plans Pricing
  plan_count: 3
  slug: j-quants-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: J-Quants Rate Limits
  slug: j-quants-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: J-Quants API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: j-quants-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.46
  coverage:
    artifact_dirs: 27
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 51.8
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/j-quants/j-quants-2026-06-20T183644.png
security:
- kind: authentication
  name: J-Quants Authentication
  slug: j-quants-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: J-Quants Domain Security
  slug: j-quants-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: j-quants-token-refresh
  slug: j-quants-token-refresh
  url: https://artifacts.apis.io/j-quants/skills/j-quants-token-refresh.md
slug: j-quants
tags:
- Financial Data
- Investment
- Japan
- Stock Market
- Data Platform
website: https://jpx-jquants.com/
---
