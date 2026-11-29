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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: U.S. Treasury Fiscal Data Agentic Access
  operation_count: 15
  slug: fiscaldata-agentic-access
  summary_line: 15 operations
api_count: 3
apis:
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Daily federal cash and debt operations.
  name: U.S. Treasury Fiscal Data Daily Treasury Statement API
  slug: fiscaldata-daily-treasury-statement-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: National debt outstanding and interest expense on the debt.
  name: U.S. Treasury Fiscal Data Debt API
  slug: fiscaldata-debt-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Treasury reporting rates of exchange for foreign currencies.
  name: U.S. Treasury Fiscal Data Exchange Rates API
  slug: fiscaldata-exchange-rates-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Average interest rates on U.S. Treasury securities.
  name: U.S. Treasury Fiscal Data Interest Rates API
  slug: fiscaldata-interest-rates-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Monthly federal receipts, outlays, and the budget deficit.
  name: U.S. Treasury Fiscal Data Monthly Treasury Statement API
  slug: fiscaldata-monthly-treasury-statement-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 0
  description: Treasury securities auction results.
  name: U.S. Treasury Fiscal Data Securities API
  slug: fiscaldata-securities-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  conformant_ops: 3
  description: Federal debt, public debt outstanding, and interest rate data.
  name: U.S. Treasury Fiscal Data National Debt API
  slug: fiscaldata-national-debt-api
- baseURL: https://api.fiscaldata.treasury.gov/services/api/fiscal_service
  baseurl_source: declared
  description: Daily and monthly Treasury financial statements.
  name: U.S. Treasury Fiscal Data Treasury Statements API
  slug: fiscaldata-treasury-statements-api
artifact_total: 20
collections:
- collection_type: open
  name: U.S. Treasury Fiscal Data Daily Treasury Statement API
  slug: open-fiscaldata-daily-treasury-statement-api
- collection_type: open
  name: U.S. Treasury Fiscal Data Daily Treasury Statement Debt API
  slug: open-fiscaldata-debt-api
- collection_type: open
  name: U.S. Treasury Fiscal Data Daily Treasury Statement Exchange Rates API
  slug: open-fiscaldata-exchange-rates-api
- collection_type: open
  name: U.S. Treasury Fiscal Data Daily Treasury Statement Interest Rates API
  slug: open-fiscaldata-interest-rates-api
- collection_type: open
  name: U.S. Treasury Fiscal Data Daily Treasury Statement Monthly Treasury Statement API
  slug: open-fiscaldata-monthly-treasury-statement-api
- collection_type: open
  name: U.S. Treasury Fiscal Data Daily Treasury Statement Securities API
  slug: open-fiscaldata-securities-api
- collection_type: open
  name: U.S. Treasury Fiscal Data API
  slug: open-fiscaldata
common:
- group: other
  href: https://artifacts.apis.io/fiscaldata/capabilities/fiscaldata-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fiscaldata-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fiscaldata/agentic-access/fiscaldata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fiscaldata-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://fiscaldata.treasury.gov
- group: docs
  title: ''
  type: Documentation
  url: https://fiscaldata.treasury.gov/api-documentation/
- group: operate
  title: ''
  type: Support
  url: https://api-community.fiscal.treasury.gov/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fedspendingtransparency/fiscal-data
- group: commercial
  href: https://artifacts.apis.io/fiscaldata/plans/fiscaldata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiscaldata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fiscaldata/rate-limits/fiscaldata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiscaldata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fiscaldata/finops/fiscaldata-finops.yml
  title: ''
  type: FinOps
  url: finops/fiscaldata-finops.yml
created: '2026-07-11'
description: U.S. Treasury Fiscal Data is a free, public source for federal government financial data published by the Bureau of the Fiscal Service. Its REST API serves machine-readable government reports and economic indicators - the national debt, average interest rates on Treasury securities, daily and monthly Treasury statements of federal revenue and spending, Treasury reporting rates of exchange, and Treasury securities auctions - as JSON, CSV, or XML. Every dataset endpoint responds from a single database table and supports field selection, filtering, sorting, and pagination. No registration, API key, or authentication is required, and the data is in the public domain.
finops:
- has_sources: true
  method: generated
  name: U.S. Treasury Fiscal Data Finops
  primary_unit: ''
  service_category: Government Open Data
  slug: fiscaldata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fiscaldata.png
layout: provider
modified: '2026-07-11'
name: U.S. Treasury Fiscal Data
nav: Providers
network: true
overview: 'U.S. Treasury Fiscal Data publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Daily Treasury Statement API, Debt API, Exchange Rates API, and 5 more. Tagged areas include Government Data, Treasury, Economic Indicators, Interest Rates, and Open Data.


  The U.S. Treasury Fiscal Data catalog on APIs.io includes 1 Spectral governance ruleset.


  U.S. Treasury Fiscal Data''s developer surface includes documentation, support, and 7 more developer resources.'
plans:
- name: U.S. Treasury Fiscal Data Plans Pricing
  plan_count: 1
  slug: fiscaldata-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: U.S. Treasury Fiscal Data Rate Limits
  slug: fiscaldata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: U.S. Treasury Fiscal Data API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: fiscaldata-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 31.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 34.5
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 25.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fiscaldata/fiscaldata-2026-07-25T214629.png
slug: fiscaldata
tags:
- Government Data
- Treasury
- Economic Indicators
- Interest Rates
- Open Data
- National Debt
- Government Reports
- Public Domain
- Federal Finance
website: https://fiscaldata.treasury.gov
---
