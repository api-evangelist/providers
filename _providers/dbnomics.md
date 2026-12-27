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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DBnomics Agentic Access
  operation_count: 9
  slug: dbnomics-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- description: This is the documentation of DBnomics Web API. Each endpoint is listed below.
  name: DBnomics API
  slug: dbnomics-api
- baseURL: https://api.db.nomics.world/v22
  baseurl_source: declared
  conformant_ops: 1
  description: Full-text search across all datasets.
  name: DBnomics Search API
  slug: dbnomics-search-api
- baseURL: https://api.db.nomics.world/v22
  baseurl_source: declared
  description: Economic time series and their observations.
  name: DBnomics Series API
  slug: dbnomics-series-api
- baseURL: https://api.db.nomics.world/v22
  baseurl_source: declared
  description: The Last Updates API from DBnomics — 1 operation(s) for last updates.
  name: DBnomics Last Updates API
  slug: dbnomics-last-updates-api
- baseURL: https://api.db.nomics.world/v22
  baseurl_source: declared
  conformant_ops: 2
  description: Dataset metadata within a provider, plus the last-updates feed.
  name: DBnomics Datasets API
  slug: dbnomics-datasets-api
- baseURL: https://api.db.nomics.world/v22
  baseurl_source: declared
  conformant_ops: 2
  description: Statistical agencies, central banks, and institutions aggregated by DBnomics.
  name: DBnomics Providers API
  slug: dbnomics-providers-api
artifact_total: 23
collections:
- collection_type: open
  name: DBnomics Datasets API
  slug: open-dbnomics-datasets-api
- collection_type: open
  name: DBnomics Datasets Providers API
  slug: open-dbnomics-providers-api
- collection_type: open
  name: DBnomics Datasets Search API
  slug: open-dbnomics-search-api
- collection_type: open
  name: DBnomics Datasets Series API
  slug: open-dbnomics-series-api
- collection_type: open
  name: DBnomics API
  slug: open-dbnomics
common:
- group: design
  href: https://artifacts.apis.io/dbnomics/rules/dbnomics-rules.yml
  title: ''
  type: Spectral
  url: rules/dbnomics-rules.yml
- group: design
  href: https://artifacts.apis.io/dbnomics/json-ld/dbnomics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dbnomics-context.jsonld
- group: design
  href: https://artifacts.apis.io/dbnomics/vocabulary/dbnomics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dbnomics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dbnomics/data-model/dbnomics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dbnomics-data-model.yml
- group: design
  href: https://artifacts.apis.io/dbnomics/errors/dbnomics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dbnomics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dbnomics/conformance/dbnomics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dbnomics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dbnomics/llms/dbnomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dbnomics-llms.txt
- group: agent
  href: https://artifacts.apis.io/dbnomics/well-known/dbnomics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dbnomics-well-known.yml
- group: other
  href: https://artifacts.apis.io/dbnomics/hosts/dbnomics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dbnomics-hosts.yml
- group: other
  href: https://artifacts.apis.io/dbnomics/vendors/dbnomics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dbnomics-vendors.yml
- group: build
  href: https://artifacts.apis.io/dbnomics/packages/dbnomics-packages.yml
  title: ''
  type: SDKs
  url: packages/dbnomics-packages.yml
- group: build
  href: https://artifacts.apis.io/dbnomics/packages/dbnomics-packages.yml
  title: ''
  type: Packages
  url: packages/dbnomics-packages.yml
- group: agent
  href: https://artifacts.apis.io/dbnomics/agentic-access/dbnomics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dbnomics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dbnomics/security/dbnomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbnomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://db.nomics.world
- group: docs
  title: ''
  type: Documentation
  url: https://docs.db.nomics.world
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dbnomics
- group: commercial
  href: https://artifacts.apis.io/dbnomics/plans/dbnomics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dbnomics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dbnomics/rate-limits/dbnomics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dbnomics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dbnomics/finops/dbnomics-finops.yml
  title: ''
  type: FinOps
  url: finops/dbnomics-finops.yml
created: '2026-07-11'
description: DBnomics is the world's economic database - a free, open-source aggregator run by Cepremap that harvests macroeconomic time series from more than 90 national and international providers (IMF, ECB, Eurostat, World Bank, OECD, BLS, BEA, Banque de France, Federal Statistical Office Germany, and many more) into one standardized format. Hundreds of millions of series covering economic indicators, government statistics, prices, employment, trade, and finance are refreshed daily and served through a documented public REST API (api.db.nomics.world/v22) that requires no API key, plus official Python and R clients and community clients for Julia, Matlab, Stata, EViews, and Gretl.
finops:
- has_sources: true
  method: generated
  name: DBnomics Finops
  primary_unit: ''
  service_category: Analytics and Open Data
  slug: dbnomics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dbnomics.png
json_schemas:
- name: Dataset
  property_count: 10
  slug: dbnomics-dataset
- name: DatasetsResponse
  property_count: 2
  slug: dbnomics-datasets-response
- name: Meta
  property_count: 2
  slug: dbnomics-meta
- name: Provider
  property_count: 7
  slug: dbnomics-provider
- name: SeriesResponse
  property_count: 4
  slug: dbnomics-series-response
jsonld:
- class_count: 7
  name: Dbnomics Context
  property_count: 29
  slug: dbnomics-context
layout: provider
modified: '2026-07-11'
name: DBnomics
nav: Providers
network: true
overview: 'DBnomics publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Search API, Series API, Last Updates API, and 3 more. Tagged areas include Economic Indicators, Macroeconomics, Open Data, Statistics, and Time Series.


  The DBnomics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DBnomics'' developer surface includes documentation and 19 more developer resources.'
plans:
- name: DBnomics Plans Pricing
  plan_count: 2
  slug: dbnomics-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: DBnomics Rate Limits
  slug: dbnomics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: DBnomics API Rules
  rule_count: 38
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 3
  slug: dbnomics-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 13.3
      score: 11.3
      weight: 0.15
    base: 34.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dbnomics/dbnomics-2026-07-25T211453.png
security:
- kind: domain-security
  name: DBnomics Domain Security
  slug: dbnomics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dbnomics
tags:
- Economic Indicators
- Macroeconomics
- Open Data
- Statistics
- Time Series
- Government Data
website: https://db.nomics.world
---
