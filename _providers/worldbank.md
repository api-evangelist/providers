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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: World Bank Agentic Access
  operation_count: 12
  slug: worldbank-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: Provides information about thousands of development-relevant datasets available through the World Bank Data Catalog. Supports searching, listing, viewing dataset metadata, and downloading resource fil
  name: World Bank Data Catalog API
  slug: worldbank-data-catalog
- description: Provides access to World Bank operations data including active, pipeline, and closed projects. Returns project details including financial commitments, status, country classification, themes, and team
  name: World Bank Projects API
  slug: worldbank-projects
- description: Provides programmatic access to World Bank financial data including loans, credits, trust funds, budget data, and financial statements. Delivered through the Finances One platform with support for JSO
  name: World Bank Finances API
  slug: worldbank-finances
- description: Provides access to World Bank development data in SDMX (Statistical Data and Metadata eXchange) format, the international standard for statistical data sharing. Supports World Development Indicators (
  name: World Bank SDMX API
  slug: worldbank-sdmx
- baseURL: https://api.worldbank.org/v2
  baseurl_source: declared
  description: The Classifications API from World Bank — 2 operation(s) for classifications.
  name: World Bank Classifications API
  slug: worldbank-classifications-api
- baseURL: https://api.worldbank.org/v2
  baseurl_source: declared
  description: The Countries API from World Bank — 2 operation(s) for countries.
  name: World Bank Countries API
  slug: worldbank-countries-api
- baseURL: https://api.worldbank.org/v2
  baseurl_source: declared
  description: The Indicators API from World Bank — 5 operation(s) for indicators.
  name: World Bank Indicators API
  slug: worldbank-indicators-api
- baseURL: https://api.worldbank.org/v2
  baseurl_source: declared
  description: The Regions API from World Bank — 1 operation(s) for regions.
  name: World Bank Regions API
  slug: worldbank-regions-api
- baseURL: https://api.worldbank.org/v2
  baseurl_source: declared
  description: The Sources API from World Bank — 1 operation(s) for sources.
  name: World Bank Sources API
  slug: worldbank-sources-api
- baseURL: https://api.worldbank.org/v2
  baseurl_source: declared
  description: The Topics API from World Bank — 2 operation(s) for topics.
  name: World Bank Topics API
  slug: worldbank-topics-api
- description: World Data
  name: World Bank
  slug: world-bank
artifact_total: 27
collections:
- collection_type: open
  name: World Bank Indicators Classifications API
  slug: open-worldbank-classifications-api
- collection_type: open
  name: World Bank Indicators Classifications Countries API
  slug: open-worldbank-countries-api
- collection_type: open
  name: World Bank Classifications Indicators API
  slug: open-worldbank-indicators-api
- collection_type: open
  name: World Bank Indicators Classifications Regions API
  slug: open-worldbank-regions-api
- collection_type: open
  name: World Bank Indicators Classifications Sources API
  slug: open-worldbank-sources-api
- collection_type: open
  name: World Bank Indicators Classifications Topics API
  slug: open-worldbank-topics-api
common:
- group: agent
  href: https://artifacts.apis.io/worldbank/agentic-access/worldbank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldbank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/worldbank/security/worldbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.worldbank.org
- group: docs
  title: ''
  type: Documentation
  url: https://datahelpdesk.worldbank.org/knowledgebase/articles/889386-developer-information-overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/worldbank
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/showcase/world-bank-development-economics
- group: company
  title: ''
  type: Blog
  url: https://blogs.worldbank.org/opendata
- group: commercial
  title: ''
  type: Pricing
  url: https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets
- group: other
  title: ''
  type: X
  url: https://x.com/worldbankdata
- group: commercial
  href: https://artifacts.apis.io/worldbank/plans/worldbank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worldbank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/worldbank/rate-limits/worldbank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worldbank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldbank/finops/worldbank-finops.yml
  title: ''
  type: FinOps
  url: finops/worldbank-finops.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/worldbank/open-source-kit
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/worldbank/data360-mcp
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/worldbank/geoPovLearn
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/worldbank/ai4data
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/worldbank/ai4coding
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/worldbank/microdata-archivist-guide
created: '2026-06-13'
description: World Bank open data platform providing REST APIs for accessing global development data including GDP, poverty indicators, health metrics, education statistics, country profiles, financial data, climate information, and project operations. All data is freely available under Creative Commons Attribution 4.0 licensing with no authentication required for most endpoints.
finops:
- has_sources: false
  method: generated
  name: World Bank Finops
  primary_unit: ''
  service_category: ''
  slug: worldbank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/worldbank.png
json_schemas:
- name: Country
  property_count: 10
  slug: country
- name: IndicatorValue
  property_count: 8
  slug: indicator-value
- name: PaginationData
  property_count: 7
  slug: pagination
jsonld:
- class_count: 21
  name: Worldbank Context
  property_count: 22
  slug: worldbank-context
layout: provider
modified: '2026-06-13'
name: World Bank
nav: Providers
network: true
overview: 'World Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Classifications API, Countries API, Indicators API, and 8 more. Tagged areas include Development Data, Global Economics, GDP, Poverty, and Health Metrics.


  The World Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World Bank''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: World Bank Plans Pricing
  plan_count: 1
  slug: worldbank-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 9
  name: World Bank Rate Limits
  slug: worldbank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: World Bank — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: worldbank-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.3
      score: 4.9
      weight: 0.15
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 55.8
    developer_ergonomics: 17.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/worldbank/worldbank-2026-06-20T201620.png
security:
- kind: domain-security
  name: World Bank Domain Security
  slug: worldbank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: worldbank
tags:
- Development Data
- Global Economics
- GDP
- Poverty
- Health Metrics
- Education
- Climate
- Finance
- World Bank
- Open Data
- Country Data
- Indicators
- Government Data
website: https://data.worldbank.org
---
