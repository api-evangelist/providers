---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Commodity Futures Trading Commission Agentic Access
  operation_count: 7
  slug: commodity-futures-trading-commission-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: 'The CFTC oversees Swap Data Repositories (SDRs) that collect and maintain swap transaction records as required by the Dodd-Frank Act. SDRs publish certain real-time public data and the CFTC publishes '
  name: CFTC Swap Data Repositories
  slug: cftc-swap-data-repositories
- description: The CFTC publishes monthly Bank Participation reports and other aggregate large trader reports that complement the weekly COT data. These reports are released as PDFs and HTML tables on cftc.gov.
  name: CFTC Bank Participation and Large Trader Reports
  slug: cftc-large-trader-reporting
- baseURL: https://publicreporting.cftc.gov/resource
  baseurl_source: declared
  conformant_ops: 3
  description: Commitments of Traders datasets
  name: Commodity Futures Trading Commission COT API
  slug: commodity-futures-trading-commission-cot-api
artifact_total: 20
collections:
- collection_type: open
  name: CFTC Commitments of Traders (COT) SODA API
  slug: open-cftc-cot
- collection_type: open
  name: CFTC Commitments of Traders () SODA COT API
  slug: open-commodity-futures-trading-commission-cot-api
- collection_type: open
  name: CFTC Commitments of Traders () SODA COT Disaggregated API
  slug: open-commodity-futures-trading-commission-disaggregated-api
- collection_type: open
  name: CFTC Commitments of Traders () SODA COT Legacy API
  slug: open-commodity-futures-trading-commission-legacy-api
- collection_type: open
  name: CFTC Commitments of Traders () SODA COT Supplemental API
  slug: open-commodity-futures-trading-commission-supplemental-api
- collection_type: open
  name: CFTC Commitments of Traders () SODA COT TFF API
  slug: open-commodity-futures-trading-commission-tff-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cftc.gov/Privacy
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/rules/commodity-futures-trading-commission-rules.yml
  title: ''
  type: Spectral
  url: rules/commodity-futures-trading-commission-rules.yml
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/rules/commodity-futures-trading-commission-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/commodity-futures-trading-commission-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/rules/cftc-cot-rules.yml
  title: ''
  type: Spectral
  url: rules/cftc-cot-rules.yml
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/json-ld/commodity-futures-trading-commission-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commodity-futures-trading-commission-context.jsonld
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/vocabulary/commodity-futures-trading-commission-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commodity-futures-trading-commission-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/data-model/commodity-futures-trading-commission-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commodity-futures-trading-commission-data-model.yml
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/conformance/commodity-futures-trading-commission-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commodity-futures-trading-commission-conformance.yml
- group: other
  href: https://artifacts.apis.io/commodity-futures-trading-commission/hosts/commodity-futures-trading-commission-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commodity-futures-trading-commission-hosts.yml
- group: build
  href: https://artifacts.apis.io/commodity-futures-trading-commission/integrations/commodity-futures-trading-commission-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commodity-futures-trading-commission-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commodity-futures-trading-commission/vendors/commodity-futures-trading-commission-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commodity-futures-trading-commission-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cftc.gov/media/13361/cftcorgchart030326/download
- group: company
  title: ''
  type: Blog
  url: https://www.cftc.gov/exit/index.htm?https://tradingpithistory.com/blog/
- group: commercial
  href: https://artifacts.apis.io/commodity-futures-trading-commission/plans/commodity-futures-trading-commission-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commodity-futures-trading-commission-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commodity-futures-trading-commission/rate-limits/commodity-futures-trading-commission-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commodity-futures-trading-commission-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commodity-futures-trading-commission/finops/commodity-futures-trading-commission-finops.yml
  title: ''
  type: FinOps
  url: finops/commodity-futures-trading-commission-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cftc.gov/rss.xml
- group: agent
  href: https://artifacts.apis.io/commodity-futures-trading-commission/agentic-access/commodity-futures-trading-commission-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commodity-futures-trading-commission-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/commodity-futures-trading-commission/security/commodity-futures-trading-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commodity-futures-trading-commission-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commodity-futures-trading-commission
- group: company
  title: ''
  type: Website
  url: https://www.cftc.gov/
- group: operate
  title: ''
  type: Support
  url: https://www.cftc.gov/Contact/index.htm
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/json-ld/cftc-cot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cftc-cot-context.jsonld
- group: docs
  href: https://artifacts.apis.io/commodity-futures-trading-commission/json-schema/cftc-cot-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cftc-cot-schema.json
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/vocabulary/cftc-cot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cftc-cot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/commodity-futures-trading-commission/rules/cftc-cot-rules.yml
  title: ''
  type: SpectralRules
  url: rules/cftc-cot-rules.yml
- group: docs
  title: ''
  type: Documentation
  url: https://publicreporting.cftc.gov/
- group: docs
  title: ''
  type: Reference
  url: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
coverage:
  checked: '2026-12-08'
  detail: Public reporting site returns 404 for all attempted OpenAPI spec URLs, and no other contract formats are available.
  evidence:
  - status: 404
    url: https://publicreporting.cftc.gov/openapi.json
  - status: 404
    url: https://publicreporting.cftc.gov/openapi.yaml
  - status: 404
    url: https://publicreporting.cftc.gov/swagger.json
  - status: 404
    url: https://publicreporting.cftc.gov/v1/openapi.json
  - status: 404
    url: https://publicreporting.cftc.gov/api-docs
  - status: 404
    url: https://publicreporting.cftc.gov/docs
  - status: 404
    url: https://publicreporting.cftc.gov/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-12-03'
description: The Commodity Futures Trading Commission (CFTC) is the U.S. federal regulator for commodity futures and options markets. The CFTC publishes the weekly Commitments of Traders (COT) report and other public data through a Socrata Open Data API at publicreporting.cftc.gov, providing programmatic access to Legacy, Disaggregated, Traders in Financial Futures, and Supplemental Commodity Index Trader datasets, as well as swap data and large trader reports.
finops:
- has_sources: false
  method: generated
  name: Commodity Futures Trading Commission Finops
  primary_unit: request
  service_category: API
  slug: commodity-futures-trading-commission-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commodity-futures-trading-commission.png
json_schemas:
- name: CFTC Commitments of Traders Row
  property_count: 7
  slug: cftc-cot
jsonld:
- class_count: 0
  name: Cftc Cot Context
  property_count: 5
  slug: cftc-cot-context
- class_count: 4
  name: Commodity Futures Trading Commission Context
  property_count: 29
  slug: commodity-futures-trading-commission-context
layout: provider
modified: '2026-10-06'
name: Commodity Futures Trading Commission
nav: Providers
network: true
overview: 'Commodity Futures Trading Commission publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including COT API, and 2 more. Tagged areas include CFTC, Commitments of Traders, Federal Government, Finance, and Futures.


  The Commodity Futures Trading Commission catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Commodity Futures Trading Commission''s developer surface includes engineering blog, support, documentation, and 25 more developer resources.'
plans:
- name: Commodity Futures Trading Commission Plans Pricing
  plan_count: 3
  slug: commodity-futures-trading-commission-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Commodity Futures Trading Commission Rate Limits
  slug: commodity-futures-trading-commission-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Commodity Futures Trading Commission — cftc cot rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 2
  slug: cftc-cot-rules
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Commodity Futures Trading Commission — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: commodity-futures-trading-commission-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Commodity Futures Trading Commission API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: commodity-futures-trading-commission-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.3
      score: 9.1
      weight: 0.15
    base: 30.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.26
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 57.3
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/commodity-futures-trading-commission/commodity-futures-trading-commission-2026-06-20T174817.png
security:
- kind: domain-security
  name: Commodity Futures Trading Commission Domain Security
  slug: commodity-futures-trading-commission-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: commodity-futures-trading-commission
tags:
- CFTC
- Commitments of Traders
- Federal Government
- Finance
- Futures
- Open Data
- SODA
- Trading
website: https://www.cftc.gov/
---
