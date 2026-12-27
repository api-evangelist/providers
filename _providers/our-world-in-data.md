---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Our World in Data Agentic Access
  operation_count: 12
  slug: our-world-in-data-agentic-access
  summary_line: 12 operations
api_count: 3
apis:
- description: 'File-based access to the tables Our World in Data data scientists use to build public charts: every ETL catalog table is published as Parquet and Feather at catalog.ourworldindata.org/[channel]/[datas'
  name: Our World in Data Tables API
  slug: tables-api
- baseURL: https://ourworldindata.org
  baseurl_source: declared
  description: The Charts API from Our World in Data, for charts.
  name: Our World in Data Charts API
  slug: our-world-in-data-charts-api
- baseURL: https://ourworldindata.org
  baseurl_source: declared
  description: The Data API from Our World in Data, for data.
  name: Our World in Data Data API
  slug: our-world-in-data-data-api
- baseURL: https://search.owid.io
  baseurl_source: declared
  description: The Health API from Our World in Data, for health.
  name: Our World in Data Health API
  slug: our-world-in-data-health-api
- baseURL: https://ourworldindata.org
  baseurl_source: declared
  description: The Images API from Our World in Data, for images.
  name: Our World in Data Images API
  slug: our-world-in-data-images-api
- baseURL: https://search.owid.io
  baseurl_source: declared
  description: The Indicators API from Our World in Data, for indicators.
  name: Our World in Data Indicators API
  slug: our-world-in-data-indicators-api
- baseURL: https://ourworldindata.org
  baseurl_source: declared
  description: The Metadata API from Our World in Data, for metadata.
  name: Our World in Data Metadata API
  slug: our-world-in-data-metadata-api
- baseURL: https://ourworldindata.org/api
  baseurl_source: declared
  description: The Search API from Our World in Data, for search.
  name: Our World in Data Search API
  slug: our-world-in-data-search-api
artifact_total: 20
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://ourworldindata.org/trust
- group: agent
  href: https://artifacts.apis.io/our-world-in-data/agentic-access/our-world-in-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/our-world-in-data-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/our-world-in-data/rules/our-world-in-data-rules.yml
  title: ''
  type: Spectral
  url: rules/our-world-in-data-rules.yml
- group: design
  href: https://artifacts.apis.io/our-world-in-data/json-ld/our-world-in-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/our-world-in-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/our-world-in-data/vocabulary/our-world-in-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/our-world-in-data-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/our-world-in-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/our-world-in-data/data-model/our-world-in-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/our-world-in-data-data-model.yml
- group: design
  href: https://artifacts.apis.io/our-world-in-data/conventions/our-world-in-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/our-world-in-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/our-world-in-data/lifecycle/our-world-in-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/our-world-in-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/our-world-in-data/errors/our-world-in-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/our-world-in-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/our-world-in-data/conformance/our-world-in-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/our-world-in-data-conformance.yml
- group: other
  href: https://artifacts.apis.io/our-world-in-data/hosts/our-world-in-data-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/our-world-in-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/our-world-in-data/vendors/our-world-in-data-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/our-world-in-data-vendors.yml
- group: build
  href: https://artifacts.apis.io/our-world-in-data/packages/our-world-in-data-packages.yml
  title: ''
  type: SDKs
  url: packages/our-world-in-data-packages.yml
- group: build
  href: https://artifacts.apis.io/our-world-in-data/packages/our-world-in-data-packages.yml
  title: ''
  type: Packages
  url: packages/our-world-in-data-packages.yml
- group: company
  title: ''
  type: Website
  url: https://ourworldindata.org/
- group: auth
  href: https://artifacts.apis.io/our-world-in-data/security/our-world-in-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/our-world-in-data-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.owid.io/projects/etl/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.owid.io/projects/etl/api/chart-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/owid
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/owid/owid-grapher
- group: build
  title: ETL source code
  type: SourceCode
  url: https://github.com/owid/etl
- group: company
  title: ''
  type: Blog
  url: https://ourworldindata.org/latest
- group: company
  title: ''
  type: BlogRSS
  url: https://ourworldindata.org/atom.xml
- group: operate
  title: ''
  type: Support
  url: https://ourworldindata.org/feedback
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ourworldindata.org/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://ourworldindata.org/team
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ourworldindata.org/privacy-policy
created: '2026-12-23'
description: Our World in Data (OWID) is a non-profit online publication, run by Global Change Data Lab with researchers at the University of Oxford, that publishes research and open data on the world's largest problems -- health, population, poverty, energy, climate and more -- under CC BY 4.0. It exposes its data to developers through the Grapher Chart API (chart data as CSV/JSON, metadata, config and images at ourworldindata.org/grapher), a site Search API for charts and articles, a semantic Indicators search API at search.owid.io, and a Tables API of Parquet/Feather files in the ETL catalog, all public and unauthenticated, with the owid-catalog Python library wrapping them.
image: https://ourworldindata.org/default-thumbnail.png
json_schemas:
- name: ChartSearchResponse
  property_count: 9
  slug: our-world-in-data-chart-search-response
- name: PageSearchResponse
  property_count: 8
  slug: our-world-in-data-page-search-response
- name: SemanticSearchResponse
  property_count: 3
  slug: our-world-in-data-semantic-search-response
jsonld:
- class_count: 22
  name: Our World In Data Context
  property_count: 118
  slug: our-world-in-data-context
layout: provider
modified: '2026-12-23'
name: Our World in Data
nav: Providers
network: true
overview: 'Our World in Data publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Charts API, Data API, Health API, and 5 more. Tagged areas include Open Data, Research, Statistics, Data Visualization, and Global Development.


  The Our World in Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Our World in Data''s developer surface includes documentation, API reference, engineering blog, support, and 25 more developer resources.'
plans:
- name: Our World in Data Plans Pricing
  plan_count: 0
  slug: our-world-in-data-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Our World in Data Rate Limits
  slug: our-world-in-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Our World in Data API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 9
  slug: our-world-in-data-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 13.3
      score: 20.0
      weight: 0.15
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.37
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Our World in Data Authentication
  slug: our-world-in-data-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Our World in Data Domain Security
  slug: our-world-in-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: fetch-chart-data
  slug: our-world-in-data-fetch-chart-data
  url: https://artifacts.apis.io/our-world-in-data/skills/our-world-in-data-fetch-chart-data.md
- name: find-indicators
  slug: our-world-in-data-find-indicators
  url: https://artifacts.apis.io/our-world-in-data/skills/our-world-in-data-find-indicators.md
slug: our-world-in-data
tags:
- Open Data
- Research
- Statistics
- Data Visualization
- Global Development
- Public Health
- Climate
- Non-Profit
website: https://ourworldindata.org/
---
