---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BIS Agentic Access
  operation_count: 18
  slug: bis-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://stats.bis.org/api/v1
  baseurl_source: declared
  description: The Item queries API from BIS — 4 operation(s) for item queries.
  name: BIS Item queries API
  slug: bis-item-queries-api
- baseURL: https://stats.bis.org/api/v1
  baseurl_source: declared
  description: The Structure queries API from BIS — 12 operation(s) for structure queries.
  name: BIS Structure queries API
  slug: bis-structure-queries-api
- baseURL: https://stats.bis.org/api/v1
  baseurl_source: declared
  description: The Data availability queries API from BIS, for data availability queries.
  name: BIS Data availability queries API
  slug: bis-data-availability-queries-api
- baseURL: https://stats.bis.org/api/v1
  baseurl_source: declared
  description: The Data queries API from BIS, for data queries.
  name: BIS Data queries API
  slug: bis-data-queries-api
artifact_total: 20
collections:
- collection_type: open
  name: SDMX RESTful Data availability queries API
  slug: open-bis-data-availability-queries-api
- collection_type: open
  name: SDMX RESTful Data availability queries Data queries API
  slug: open-bis-data-queries-api
- collection_type: open
  name: SDMX RESTful Data availability queries Item queries API
  slug: open-bis-item-queries-api
- collection_type: open
  name: SDMX RESTful Data availability queries Structure queries API
  slug: open-bis-structure-queries-api
common:
- group: commercial
  href: https://artifacts.apis.io/bis/finops/bis-finops.yml
  title: ''
  type: FinOps
  url: finops/bis-finops.yml
- group: operate
  href: https://artifacts.apis.io/bis/rate-limits/bis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bis/plans/bis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bis-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bis/rules/bis-rules.yml
  title: ''
  type: Spectral
  url: rules/bis-rules.yml
- group: design
  href: https://artifacts.apis.io/bis/rules/bis-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bis-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bis/vocabulary/bis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bis/errors/bis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bis/conformance/bis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bis/llms/bis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bis-llms.txt
- group: agent
  href: https://artifacts.apis.io/bis/well-known/bis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bis-well-known.yml
- group: other
  href: https://artifacts.apis.io/bis/hosts/bis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bis-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bis.org/about/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bis.org/about/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.bis.org/media
- group: other
  title: ''
  type: Leadership
  url: https://www.bis.org/speeches/management
- group: agent
  href: https://artifacts.apis.io/bis/agentic-access/bis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bis/security/bis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bis.org/
- group: docs
  title: ''
  type: Documentation
  url: https://stats.bis.org/api-doc/v1/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/bis-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bis
- group: company
  title: ''
  type: Blog
  url: https://www.bis.org/rss/index.htm
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bis.org/terms_statistics.htm
- group: operate
  title: ''
  type: StatusPage
  url: https://data.bis.org/
- group: other
  title: ''
  type: X
  url: https://twitter.com/BIS_org
created: '2026-06-13'
description: The Bank for International Settlements (BIS) provides a free SDMX RESTful API offering programmatic access to global financial statistics, international banking data, derivatives market statistics, property prices, exchange rates, and central bank research data. The API follows the SDMX REST v1.4.0 specification and supports JSON, XML, and CSV response formats with no authentication required.
examples:
- key_count: 4
  name: Get Availability Example
  slug: get-availability-example
- key_count: 4
  name: Get Data Example
  slug: get-data-example
- key_count: 4
  name: Get Dataflow Example
  slug: get-dataflow-example
finops:
- has_sources: false
  method: generated
  name: BIS Finops
  primary_unit: ''
  service_category: ''
  slug: bis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bis.png
json_schemas:
- name: BIS Stats API Schema
  property_count: 0
  slug: bis-stats-api
jsonld:
- class_count: 0
  name: Bis Stats Api Context
  property_count: 0
  slug: bis-stats-api
layout: provider
modified: '2026-06-13'
name: BIS
nav: Providers
network: true
overview: 'BIS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Item queries API, Structure queries API, Data availability queries API, and 1 more. Tagged areas include Financial Statistics, Banking Data, Derivatives, Exchange Rates, and Central Bank.


  The BIS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BIS''s developer surface includes documentation, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: BIS Plans Pricing
  plan_count: 1
  slug: bis-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: BIS Rate Limits
  slug: bis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BIS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bis-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: BIS API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: bis-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    base: 34.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.71
  coverage:
    artifact_dirs: 27
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 51.9
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 23.8
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bis/bis-2026-06-20T173300.png
security:
- kind: domain-security
  name: BIS Domain Security
  slug: bis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bis
tags:
- Financial Statistics
- Banking Data
- Derivatives
- Exchange Rates
- Central Bank
- SDMX
- Open Data
- International Finance
website: https://www.bis.org/
---
