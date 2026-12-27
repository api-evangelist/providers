---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Worldcastr Agentic Access
  operation_count: 90
  slug: worldcastr-com-agentic-access
  summary_line: 90 operations · 2 acting
api_count: 1
apis:
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: API key management and usage tracking
  name: Worldcastr Auth API
  slug: worldcastr-com-auth-api
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: Public benchmark catalogs, forecast vintages, score tables, and provenance manifests
  name: Worldcastr Benchmarks API
  slug: worldcastr-com-benchmarks-api
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: Canonical discovery surfaces for data assets, schemas, provenance, and reviewed artifacts
  name: Worldcastr Data API
  slug: worldcastr-com-data-api
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: Source readiness metadata for permit, zoning, and settlement-style workflows
  name: Worldcastr Data Readiness API
  slug: worldcastr-com-data-readiness-api
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: Probabilistic home value forecasts at every geographic level
  name: Worldcastr Forecasts API
  slug: worldcastr-com-forecasts-api
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: Internal analytics and ML training data (non-demo API key required)
  name: Worldcastr Internal API
  slug: worldcastr-com-internal-api
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: API health and metadata
  name: Worldcastr Meta API
  slug: worldcastr-com-meta-api
- baseURL: https://worldcastr.com
  baseurl_source: declared
  description: The Permit and zoning data API from Worldcastr, for permit and zoning data.
  name: Worldcastr Permit and zoning data API
  slug: worldcastr-com-permit-and-zoning-data-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/worldcastr-com/capabilities/worldcastr-com-capability-edges.yml
  title: Worldcastr Business Capability Map
  type: CapabilityMap
  url: capabilities/worldcastr-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://worldcastr.com/docs/integrations
- group: agent
  href: https://artifacts.apis.io/worldcastr-com/agentic-access/worldcastr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldcastr-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/worldcastr-com/rules/worldcastr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/worldcastr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/worldcastr-com/json-ld/worldcastr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldcastr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldcastr-com/vocabulary/worldcastr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldcastr-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/worldcastr-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/worldcastr-com/data-model/worldcastr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldcastr-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/worldcastr-com/security/worldcastr-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/worldcastr-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/worldcastr-com/errors/worldcastr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worldcastr-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/worldcastr-com/conformance/worldcastr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldcastr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/worldcastr-com/llms/worldcastr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldcastr-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/worldcastr-com/well-known/worldcastr-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/worldcastr-com-security.txt
- group: agent
  href: https://artifacts.apis.io/worldcastr-com/well-known/worldcastr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/worldcastr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/worldcastr-com/hosts/worldcastr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worldcastr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/worldcastr-com/vendors/worldcastr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worldcastr-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://worldcastr.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dhardestylewis
- group: auth
  href: https://artifacts.apis.io/worldcastr-com/authentication/worldcastr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldcastr-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/worldcastr-com/security/worldcastr-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/worldcastr-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/worldcastr-com/security/worldcastr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldcastr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldcastr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://worldcastr.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://worldcastr.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://worldcastr.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worldcastr.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worldcastr.com/terms
created: '2026-11-28'
description: Worldcastr provides infrastructure for major land decision-making, offering APIs that deliver spatial forecasts, scenario modeling, and data on property values across the United States. Users can explore neighborhoods, view historical and projected housing trends, and integrate these insights into portfolios or planning tools. The platform supports public access to forecasts and detailed documentation for developers.
image: https://worldcastr.com/logos/worldcastr-social-card.png
json_schemas:
- name: DataAssetRecord
  property_count: 27
  slug: worldcastr-com-data-asset-record
- name: DataCoverageSummary
  property_count: 15
  slug: worldcastr-com-data-coverage-summary
- name: DataSourceCoverageRecord
  property_count: 32
  slug: worldcastr-com-data-source-coverage-record
- name: DataSourceRecord
  property_count: 30
  slug: worldcastr-com-data-source-record
- name: PublicRecordsAcquisitionRecord
  property_count: 19
  slug: worldcastr-com-public-records-acquisition-record
- name: SourceCoverageMap
  property_count: 4
  slug: worldcastr-com-source-coverage-map
jsonld:
- class_count: 49
  name: Worldcastr Com Context
  property_count: 322
  slug: worldcastr-com-context
layout: provider
modified: '2026-11-28'
name: Worldcastr
nav: Providers
network: true
overview: 'Worldcastr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Benchmarks API, Data API, and 5 more. Tagged areas include Company, Real Estate, Spatial Data, and Forecasting.


  The Worldcastr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Worldcastr''s developer surface includes getting-started guide, authentication, documentation, API reference, support, and 22 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Worldcastr API Rules
  rule_count: 71
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 11
  slug: worldcastr-com-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.53
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Worldcastr Authentication
  slug: worldcastr-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Worldcastr Domain Security
  slug: worldcastr-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Worldcastr Vulnerability Disclosure
  slug: worldcastr-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: worldcastr-com-auth-get-usage
  slug: worldcastr-com-auth-get-usage
  url: https://artifacts.apis.io/worldcastr-com/skills/worldcastr-com-auth-get-usage.md
slug: worldcastr-com
tags:
- Company
- Real Estate
- Spatial Data
- Forecasting
website: https://worldcastr.com/
---
