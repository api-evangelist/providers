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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: partial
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Oracle Primavera Agentic Access
  operation_count: 13
  slug: oracle-primavera-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- description: Oracle Primavera Gateway provides integration APIs for connecting Primavera P6 with other Oracle and third-party applications. Enables bi-directional data exchange for projects, resources, cost accoun
  name: Oracle Primavera Gateway Integration API
  slug: oracle-primavera-gateway-integration-api
- description: Oracle Primavera Analytics provides reporting and business intelligence APIs for portfolio performance insights, project health dashboards, resource utilization analysis, and earned value management r
  name: Oracle Primavera Analytics API
  slug: oracle-primavera-analytics-api
- description: Oracle Primavera P6 provides project scheduling and portfolio management APIs for construction, engineering, and capital projects. REST and XML APIs enable access to WBS structures, activity schedules
  name: Oracle Primavera P6 Scheduling API
  slug: oracle-primavera-p6-scheduling-api
- baseURL: https://{host}/p6ws/rest/v1
  baseurl_source: declared
  description: Activity scheduling and management
  name: Oracle Primavera Activities API
  slug: oracle-primavera-activities-api
- baseURL: https://{host}/p6ws/rest/v1
  baseurl_source: declared
  description: Project baseline operations
  name: Oracle Primavera Baselines API
  slug: oracle-primavera-baselines-api
- baseURL: https://{host}/p6ws/rest/v1
  baseurl_source: declared
  description: Project management operations
  name: Oracle Primavera Projects API
  slug: oracle-primavera-projects-api
- baseURL: https://{host}/p6ws/rest/v1
  baseurl_source: declared
  description: Resource and role management
  name: Oracle Primavera Resources API
  slug: oracle-primavera-resources-api
- baseURL: https://{host}/p6ws/rest/v1
  baseurl_source: declared
  description: Work Breakdown Structure management
  name: Oracle Primavera WBS API
  slug: oracle-primavera-wbs-api
- baseURL: https://{host}/p6ws/rest/v1
  baseurl_source: declared
  description: Resource assignment operations
  name: Oracle Primavera Resource Assignments API
  slug: oracle-primavera-resource-assignments-api
artifact_total: 43
collections:
- collection_type: postman
  name: Oracle Primavera P6 EPPM REST Activities API
  slug: postman-oracle-primavera-activities-api
- collection_type: postman
  name: Oracle Primavera P6 EPPM REST Activities Baselines API
  slug: postman-oracle-primavera-baselines-api
- collection_type: postman
  name: Oracle Primavera P6 EPPM REST Activities Projects API
  slug: postman-oracle-primavera-projects-api
- collection_type: postman
  name: Oracle Primavera P6 EPPM REST Activities ResourceAssignments API
  slug: postman-oracle-primavera-resourceassignments-api
- collection_type: postman
  name: Oracle Primavera P6 EPPM REST Activities Resources API
  slug: postman-oracle-primavera-resources-api
- collection_type: postman
  name: Oracle Primavera P6 EPPM REST Activities WBS API
  slug: postman-oracle-primavera-wbs-api
- collection_type: open
  name: Oracle Primavera P6 EPPM REST Activities API
  slug: open-oracle-primavera-activities-api
- collection_type: open
  name: Oracle Primavera P6 EPPM REST Activities Baselines API
  slug: open-oracle-primavera-baselines-api
- collection_type: open
  name: Oracle Primavera P6 EPPM REST API
  slug: open-oracle-primavera-p6-eppm
- collection_type: open
  name: Oracle Primavera P6 EPPM REST Activities Projects API
  slug: open-oracle-primavera-projects-api
- collection_type: open
  name: Oracle Primavera P6 EPPM REST Activities ResourceAssignments API
  slug: open-oracle-primavera-resourceassignments-api
- collection_type: open
  name: Oracle Primavera P6 EPPM REST Activities Resources API
  slug: open-oracle-primavera-resources-api
- collection_type: open
  name: Oracle Primavera P6 EPPM REST Activities WBS API
  slug: open-oracle-primavera-wbs-api
common:
- group: agent
  href: https://artifacts.apis.io/oracle-primavera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle-primavera/rules/oracle-primavera-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-primavera-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-primavera/rules/oracle-primavera-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-primavera-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-primavera/json-ld/oracle-primavera-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-primavera-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-primavera/vocabulary/oracle-primavera-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-primavera-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-primavera/data-model/oracle-primavera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-primavera-data-model.yml
- group: design
  href: https://artifacts.apis.io/oracle-primavera/errors/oracle-primavera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-primavera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-primavera/conformance/oracle-primavera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-primavera-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oracle-primavera/well-known/oracle-primavera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oracle-primavera-well-known.yml
- group: other
  href: https://artifacts.apis.io/oracle-primavera/hosts/oracle-primavera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-primavera-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-primavera/vendors/oracle-primavera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-primavera-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-primavera/plans/oracle-primavera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-primavera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-primavera/rate-limits/oracle-primavera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-primavera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-primavera/finops/oracle-primavera-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-primavera-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-primavera/capabilities/oracle-primavera-capability-edges.yml
  title: Oracle Primavera Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-primavera-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-primavera/overview
- group: agent
  href: https://artifacts.apis.io/oracle-primavera/agentic-access/oracle-primavera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-primavera-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-primavera/security/oracle-primavera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-primavera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-primavera/authentication/oracle-primavera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-primavera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oracle-primavera/scopes/oracle-primavera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oracle-primavera-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/construction-engineering/primavera/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/industries/construction-engineering/primavera-p6-project/index.html
- group: docs
  title: ''
  type: Reference
  url: https://docs.oracle.com/cd/G48897_01/index.htm
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/cd/E64687_01/EPPM/EPPM_CFO.html
- group: start
  title: ''
  type: GettingStarted
  url: https://mylearn.oracle.com/construction
- group: operate
  title: ''
  type: Support
  url: https://www.oracle.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: docs
  href: https://artifacts.apis.io/oracle-primavera/openapi/_original/oracle-primavera-p6-eppm-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/oracle-primavera-p6-eppm-openapi.yml
- group: docs
  href: https://artifacts.apis.io/oracle-primavera/json-schema/oracle-primavera-project-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-primavera-project-schema.json
- group: docs
  href: https://artifacts.apis.io/oracle-primavera/json-schema/oracle-primavera-activity-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-primavera-activity-schema.json
- group: design
  href: https://artifacts.apis.io/oracle-primavera/json-ld/oracle-primavera-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/oracle-primavera-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/oracle-primavera/terms/oracle-primavera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-primavera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-primavera/privacy/oracle-primavera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-primavera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle-primavera/eligibility/oracle-primavera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-primavera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-primavera/ai-preferences/oracle-primavera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-primavera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-primavera/data-license/oracle-primavera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-primavera-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation pages on docs.oracle.com are JavaScript‑rendered and provide no downloadable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://docs.oracle.com/
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Oracle Primavera is a comprehensive suite of project portfolio management (PPM) applications tailored for the construction, engineering, and capital project industries. It offers both cloud‑based and on‑premises solutions that support advanced scheduling, resource allocation, cost control, and portfolio analytics. Enterprises can plan, execute, and monitor large‑scale projects with tools for risk management, earned value analysis, and multi‑project visibility, helping to improve delivery timelines, reduce costs, and enhance overall project performance across complex construction and engineering environments.
finops:
- has_sources: true
  method: generated
  name: Oracle Primavera Finops
  primary_unit: ''
  service_category: Project Management
  slug: oracle-primavera-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-primavera.png
json_schemas:
- name: ActivityCreate
  property_count: 7
  slug: oracle-primavera-activity-create
- name: Oracle Primavera P6 Activity
  property_count: 24
  slug: oracle-primavera-activity
- name: ActivityUpdate
  property_count: 5
  slug: oracle-primavera-activity-update
- name: Baseline
  property_count: 5
  slug: oracle-primavera-baseline
- name: ProjectCreate
  property_count: 5
  slug: oracle-primavera-project-create
- name: Oracle Primavera P6 Project
  property_count: 21
  slug: oracle-primavera-project
- name: ProjectUpdate
  property_count: 5
  slug: oracle-primavera-project-update
- name: ResourceAssignment
  property_count: 14
  slug: oracle-primavera-resource-assignment
- name: Resource
  property_count: 11
  slug: oracle-primavera-resource
- name: WBSElement
  property_count: 8
  slug: oracle-primavera-wbselement
jsonld:
- class_count: 0
  name: Oracle Primavera Context
  property_count: 26
  slug: oracle-primavera-context
layout: provider
modified: '2026-08-21'
name: Oracle Primavera
nav: Providers
network: true
overview: 'Oracle Primavera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activities API, Baselines API, Projects API, and 6 more. Tagged areas include Construction, Engineering, Project Management, Scheduling, and Oracle.


  The Oracle Primavera catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Oracle Primavera''s developer surface includes authentication, documentation, changelog, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Oracle Primavera Plans Pricing
  plan_count: 3
  slug: oracle-primavera-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Oracle Primavera Rate Limits
  slug: oracle-primavera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle Primavera — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: oracle-primavera-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Oracle Primavera API Rules
  rule_count: 71
  severity_counts:
    error: 68
    hint: 0
    info: 2
    warn: 1
  slug: oracle-primavera-rules
scopes:
- name: Oracle Primavera Scopes
  scope_count: 2
  slug: oracle-primavera-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.28
  coverage:
    artifact_dirs: 39
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 35.5
    discoverability: 57.1
    operational_transparency: 40.5
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oracle-primavera/oracle-primavera-2026-06-20T191153.png
security:
- kind: authentication
  name: Oracle Primavera Authentication
  slug: oracle-primavera-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Oracle Primavera Domain Security
  slug: oracle-primavera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: oracle-primavera-activities-create-and-retrieve
  slug: oracle-primavera-activities-create-and-retrieve
  url: https://artifacts.apis.io/oracle-primavera/skills/oracle-primavera-activities-create-and-retrieve.md
slug: oracle-primavera
tags:
- Construction
- Engineering
- Project Management
- Scheduling
- Oracle
- Project Portfolio Management
website: https://www.oracle.com/construction-engineering/primavera/
---
