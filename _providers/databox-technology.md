---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.databox.com
  baseurl_source: declared
  description: Databox Technology API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Databox Technology API
  slug: databox-technology-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/databox-technology/rate-limits/databox-technology-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/databox-technology-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/databox-technology/plans/databox-technology-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/databox-technology-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/databox-technology/rules/databox-technology-rules.yml
  title: ''
  type: Spectral
  url: rules/databox-technology-rules.yml
- group: design
  href: https://artifacts.apis.io/databox-technology/json-ld/databox-technology-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/databox-technology-context.jsonld
- group: design
  href: https://artifacts.apis.io/databox-technology/vocabulary/databox-technology-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/databox-technology-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/databox-technology/data-model/databox-technology-data-model.yml
  title: ''
  type: DataModel
  url: data-model/databox-technology-data-model.yml
- group: operate
  href: https://artifacts.apis.io/databox-technology/changelog/databox-technology-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/databox-technology-changelog.yml
- group: design
  href: https://artifacts.apis.io/databox-technology/conventions/databox-technology-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/databox-technology-conventions.yml
- group: design
  href: https://artifacts.apis.io/databox-technology/conventions/databox-technology-conventions.yml
  title: ''
  type: Conventions
  url: conventions/databox-technology-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.databox.com/
- group: auth
  href: https://artifacts.apis.io/databox-technology/security/databox-technology-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/databox-technology-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/databox-technology/authentication/databox-technology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/databox-technology-authentication.yml
- group: design
  href: https://artifacts.apis.io/databox-technology/errors/databox-technology-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/databox-technology-problem-types.yml
- group: design
  href: https://artifacts.apis.io/databox-technology/conformance/databox-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/databox-technology-conformance.yml
- group: agent
  href: https://artifacts.apis.io/databox-technology/llms/databox-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databox-technology-llms.txt
- group: other
  href: https://artifacts.apis.io/databox-technology/a2a/databox-technology-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/databox-technology-a2a.yml
- group: agent
  href: https://artifacts.apis.io/databox-technology/mcp/databox-technology-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/databox-technology-mcp.yml
- group: auth
  href: https://artifacts.apis.io/databox-technology/well-known/databox-technology-updates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/databox-technology-updates-security.txt
- group: auth
  href: https://artifacts.apis.io/databox-technology/well-known/databox-technology-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/databox-technology-security.txt
- group: auth
  href: https://artifacts.apis.io/databox-technology/well-known/databox-technology-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/databox-technology-app-security.txt
- group: auth
  href: https://artifacts.apis.io/databox-technology/well-known/databox-technology-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/databox-technology-api-security.txt
- group: agent
  href: https://artifacts.apis.io/databox-technology/well-known/databox-technology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/databox-technology-well-known.yml
- group: other
  href: https://artifacts.apis.io/databox-technology/hosts/databox-technology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/databox-technology-hosts.yml
- group: other
  href: https://artifacts.apis.io/databox-technology/vendors/databox-technology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/databox-technology-vendors.yml
- group: build
  href: https://artifacts.apis.io/databox-technology/packages/databox-technology-packages.yml
  title: ''
  type: SDKs
  url: packages/databox-technology-packages.yml
- group: build
  href: https://artifacts.apis.io/databox-technology/packages/databox-technology-packages.yml
  title: ''
  type: Packages
  url: packages/databox-technology-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.databox.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.databox.com
- group: start
  title: ''
  type: SignUp
  url: https://databox.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://databox.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.databox.com/docs/api/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.databox.com/docs/mcp/setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/databox
- group: auth
  href: https://artifacts.apis.io/databox-technology/security/databox-technology-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/databox-technology-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/databox-technology/security/databox-technology-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/databox-technology-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/databox-technology/security/databox-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databox-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://databox.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.databox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.databox.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.databox.com/docs/api/api.databox.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://databox.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://databox.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://databox.com/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://developers.databox.com/mcp
  - status: 200
    url: https://databox.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Databox Technology provides an agentic analytics platform enabling agencies and teams to integrate data, build AI-driven insights, and automate reporting. The platform offers a universal semantic layer, AI analyst, and a marketplace of skills to extend functionality. It emphasizes security with SOC 2 certification, GDPR compliance, and role‑based access controls. Databox serves customers across various industries, delivering customizable dashboards, KPI tracking, and data governance tools to drive predictable growth.
image: https://cdnwebsite.databox.com/wp-content/uploads/2026/09/07082959/databox-og-agentic-analytics-platform-2026.png
json_schemas:
- name: GetV1DatasetsDatasetidIngestionsResponse
  property_count: 1
  slug: databox-technology-get-v1-datasets-datasetid-ingestions-response
- name: PostV1DatasetsDatasetidDataRequest
  property_count: 1
  slug: databox-technology-post-v1-datasets-datasetid-data-request
- name: PostV1DatasetsDatasetidDataResponse
  property_count: 2
  slug: databox-technology-post-v1-datasets-datasetid-data-response
- name: PostV1DatasetsRequest
  property_count: 3
  slug: databox-technology-post-v1-datasets-request
- name: PostV2DataSourcesRequest
  property_count: 1
  slug: databox-technology-post-v2-data-sources-request
- name: PostV2DatasetsRequest
  property_count: 4
  slug: databox-technology-post-v2-datasets-request
jsonld:
- class_count: 15
  name: Databox Technology Context
  property_count: 8
  slug: databox-technology-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.databox.com.
  name: Databox Technology MCP Server
  slug: databox-technology-mcp-yml
modified: '2026-11-30'
name: Databox Technology
nav: Providers
network: true
overview: 'Databox Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Artificial Intelligence, Data Integration, and Dashboards.


  The Databox Technology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Databox Technology''s developer surface includes changelog, authentication, support, signup flow, pricing, getting-started guide, documentation, and 36 more developer resources.'
plans:
- name: Databox Technology Plans Pricing
  plan_count: 8
  slug: databox-technology-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Databox Technology Rate Limits
  slug: databox-technology-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Databox Technology API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: databox-technology-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.78
  coverage:
    artifact_dirs: 24
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 27.2
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Databox Technology Authentication
  slug: databox-technology-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Databox Technology Domain Security
  slug: databox-technology-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Databox Technology Vulnerability Disclosure
  slug: databox-technology-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Databox Technology Trust Center
  slug: databox-technology-trust-center
  summary_line: SOC 2, GDPR
slug: databox-technology
tags:
- Company
- Analytics
- Artificial Intelligence
- Data Integration
- Dashboards
- Software-as-a-Service
website: https://databox.com/
---
