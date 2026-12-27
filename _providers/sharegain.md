---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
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
  score: 35.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Portfolio Analysis API provides endpoints for analyzing investment portfolios.
  name: Sharegain API
  slug: sharegain-api-2
- baseURL: https://api.sharegain.com
  baseurl_source: declared
  description: Sharegain API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Sharegain API
  slug: sharegain-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/sharegain/rate-limits/sharegain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sharegain-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sharegain/rules/sharegain-rules.yml
  title: ''
  type: Spectral
  url: rules/sharegain-rules.yml
- group: design
  href: https://artifacts.apis.io/sharegain/json-ld/sharegain-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sharegain-context.jsonld
- group: design
  href: https://artifacts.apis.io/sharegain/vocabulary/sharegain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sharegain-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sharegain/data-model/sharegain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharegain-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sharegain/authentication/sharegain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sharegain-authentication.yml
- group: design
  href: https://artifacts.apis.io/sharegain/conformance/sharegain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharegain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharegain/llms/sharegain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharegain-llms.txt
- group: agent
  href: https://artifacts.apis.io/sharegain/well-known/sharegain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharegain-well-known.yml
- group: other
  href: https://artifacts.apis.io/sharegain/hosts/sharegain-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sharegain-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharegain.com/terms-policies/
- group: start
  title: ''
  type: SignUp
  url: https://sharegain.com/register-your-interest-thank-you/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharegain.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://sharegain.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://sharegain.com/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sharegain
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sharegain.com/getting-started.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sharegain.com/
- group: auth
  href: https://artifacts.apis.io/sharegain/security/sharegain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharegain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharegain.com
coverage:
  checked: '2026-12-21'
  detail: Documentation pages are HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.sharegain.com/api/portfolio-analysis.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sharegain provides securities lending as a service, enabling online brokers, private banks, asset managers and digital wealth managers to monetize idle securities holdings. The platform offers end‑to‑end solutions, including SLaaS, SLTech, and data hubs, with customizable workflows and integration options for institutional clients.
image: https://sharegain.com/wp-content/uploads/2022/10/sg_brand_rec.png
json_schemas:
- name: GetPublicPortfolioAnalysisQuotaResponse
  property_count: 3
  slug: sharegain-get-public-portfolio-analysis-quota-response
- name: PostApiV1IncomeDistributionRequest
  property_count: 6
  slug: sharegain-post-api-v1-income-distribution-request
- name: PostApiV1PositionsRequest
  property_count: 7
  slug: sharegain-post-api-v1-positions-request
- name: PostPublicPortfolioAnalysisHotStocksRequest
  property_count: 4
  slug: sharegain-post-public-portfolio-analysis-hot-stocks-request
- name: PostPublicPortfolioAnalysisHotStocksResponse
  property_count: 3
  slug: sharegain-post-public-portfolio-analysis-hot-stocks-response
- name: PostPublicPortfolioAnalysisRequest
  property_count: 3
  slug: sharegain-post-public-portfolio-analysis-request
jsonld:
- class_count: 11
  name: Sharegain Context
  property_count: 18
  slug: sharegain-context
layout: provider
modified: '2026-12-21'
name: Sharegain
nav: Providers
network: true
overview: 'Sharegain is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Securities Lending, Broker Services, Wealth Management, Asset Management, and Private Banking.


  The Sharegain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sharegain''s developer surface includes authentication, signup flow, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 3
  name: Sharegain Rate Limits
  slug: sharegain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Sharegain API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: sharegain-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 20.6
      score: 17.7
      weight: 0.15
    base: 34.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.68
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sharegain Authentication
  slug: sharegain-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sharegain Domain Security
  slug: sharegain-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sharegain
tags:
- Securities Lending
- Broker Services
- Wealth Management
- Asset Management
- Private Banking
- FinTech Platform
website: https://sharegain.com
---
