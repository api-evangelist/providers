---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: RelativityOne Agentic Access
  operation_count: 13
  slug: relativityone-agentic-access
  summary_line: 13 operations · 9 acting
api_count: 1
apis:
- description: The Object Manager API provides CRUD operations for documents and Relativity Dynamic Objects (RDOs). It supports bulk read, create, update, and delete operations with filtering and search capabilities
  name: Object Manager API
  slug: object-manager-api
- description: The Workspace Manager API provides CRUD operations for Relativity workspaces, including workspace creation, configuration, application installation, and environment management.
  name: Workspace Manager API
  slug: workspace-manager-api
- description: APIs for search and analytics operations in RelativityOne including dtSearch index management, keyword search, Analytics Conceptual Index for LSI and concept discovery, and Pivot queries for data anal
  name: Search and Analytics API
  slug: search-analytics-api
- description: APIs for identity and access management in RelativityOne. Includes user CRUD operations, permission assignment and management, group administration, and client management.
  name: User and Permission Manager API
  slug: user-permission-manager-api
- description: Import and Export Services API for handling document and Relativity Dynamic Object (RDO) transfers, including bulk import operations for large data sets.
  name: Import and Export API
  slug: import-export-api
- baseURL: https://relativity.rest/api
  baseurl_source: declared
  description: Operations for legal hold communications and notifications
  name: RelativityOne Communications API
  slug: relativityone-communications-api
- baseURL: https://relativity.rest/api
  baseurl_source: declared
  description: Operations for managing legal hold custodians
  name: RelativityOne Custodians API
  slug: relativityone-custodians-api
- baseURL: https://relativity.rest/api
  baseurl_source: declared
  description: Operations for managing HR entities and employees
  name: RelativityOne Entities API
  slug: relativityone-entities-api
- baseURL: https://relativity.rest/api
  baseurl_source: declared
  description: Operations for managing legal hold projects
  name: RelativityOne Legal Hold Projects API
  slug: relativityone-legal-hold-projects-api
- baseURL: https://relativity.rest/api
  baseurl_source: declared
  description: Operations for data preservation and releases
  name: RelativityOne Preservation API
  slug: relativityone-preservation-api
- baseURL: https://relativity.rest/api
  baseurl_source: declared
  description: Operations for legal hold task management
  name: RelativityOne Tasks API
  slug: relativityone-tasks-api
artifact_total: 51
collections:
- collection_type: open
  name: RelativityOne Legal Hold Communications API
  slug: open-relativityone-communications-api
- collection_type: open
  name: RelativityOne Legal Hold Communications Custodians API
  slug: open-relativityone-custodians-api
- collection_type: open
  name: RelativityOne Legal Hold Communications Entities API
  slug: open-relativityone-entities-api
- collection_type: open
  name: RelativityOne Legal Hold Communications Legal Hold Projects API
  slug: open-relativityone-legal-hold-projects-api
- collection_type: open
  name: RelativityOne Legal Hold API
  slug: open-relativityone-legal-hold
- collection_type: open
  name: RelativityOne Legal Hold Communications Preservation API
  slug: open-relativityone-preservation-api
- collection_type: open
  name: RelativityOne Legal Hold Communications Tasks API
  slug: open-relativityone-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/relativityone/plans/relativityone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relativityone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/relativityone/rate-limits/relativityone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/relativityone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/relativityone/finops/relativityone-finops.yml
  title: ''
  type: FinOps
  url: finops/relativityone-finops.yml
- group: other
  href: https://artifacts.apis.io/relativityone/capabilities/relativityone-capability-edges.yml
  title: RelativityOne Business Capability Map
  type: CapabilityMap
  url: capabilities/relativityone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/relativityone/agentic-access/relativityone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relativityone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/relativityone/security/relativityone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/relativityone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/relativityone/security/relativityone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relativityone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relativityone/security/relativityone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relativityone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/relativityone/authentication/relativityone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relativityone-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/relativityhq
- group: company
  title: ''
  type: Website
  url: https://www.relativity.com
- group: docs
  title: ''
  type: Documentation
  url: https://platform.relativity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.relativity.com/RelativityOne/Content/Relativity_Platform/index.htm
- group: docs
  title: ''
  type: APIReference
  url: https://platform.relativity.com/RelativityOne/Content/Relativity_Platform/Relativity_API_reference.htm
- group: operate
  title: ''
  type: ChangeLog
  url: https://platform.relativity.com/RelativityOne/Content/What_s_new/What_s_new.htm
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/relativityone/refs/heads/main/json-ld/relativityone-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/relativityone/refs/heads/main/vocabulary/relativityone-vocabulary.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/relativityone/refs/heads/main/rules/relativityone-rules.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relativitydev
- group: build
  title: ''
  type: Integrations
  url: https://www.relativity.com/partners/
- group: company
  title: ''
  type: Blog
  url: https://feeds.feedburner.com/relativity/blog
- group: other
  href: https://artifacts.apis.io/relativityone/compliance/relativityone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/relativityone-compliance.yml
created: '2025-03-01'
description: RelativityOne is a cloud-based eDiscovery and legal technology platform that provides comprehensive REST APIs for legal hold management, document processing, search and analytics, workspace management, identity and access control, and billing insights. The platform integrates with Microsoft 365 and Google Workspace for data preservation and legal hold workflows.
examples:
- key_count: 4
  name: RelativityOne Add Custodian Example
  slug: relativityone-add-custodian-example
- key_count: 4
  name: RelativityOne Create Legal Hold Project Example
  slug: relativityone-create-legal-hold-project-example
finops:
- has_sources: true
  method: generated
  name: RelativityOne Finops
  primary_unit: ''
  service_category: eDiscovery
  slug: relativityone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relativityone.png
json_schemas:
- name: ActiveCustodianSummary
  property_count: 6
  slug: relativityone-activecustodiansummary
- name: ActiveCustodianSummaryList
  property_count: 2
  slug: relativityone-activecustodiansummarylist
- name: AddCustodianRequest
  property_count: 2
  slug: relativityone-addcustodianrequest
- name: CreateCommunicationRequest
  property_count: 4
  slug: relativityone-createcommunicationrequest
- name: CreateEntityRequest
  property_count: 4
  slug: relativityone-createentityrequest
- name: CreateLegalHoldProjectRequest
  property_count: 4
  slug: relativityone-createlegalholdprojectrequest
- name: CreateTaskRequest
  property_count: 4
  slug: relativityone-createtaskrequest
- name: Legal Hold Custodian
  property_count: 6
  slug: relativityone-custodian
- name: CustodianList
  property_count: 2
  slug: relativityone-custodianlist
- name: Entity
  property_count: 5
  slug: relativityone-entity
- name: Legal Hold Project
  property_count: 7
  slug: relativityone-legal-hold-project
- name: LegalHoldProject
  property_count: 7
  slug: relativityone-legalholdproject
- name: LegalHoldProjectList
  property_count: 2
  slug: relativityone-legalholdprojectlist
- name: PreservationRequest
  property_count: 2
  slug: relativityone-preservationrequest
- name: ReleaseRequest
  property_count: 1
  slug: relativityone-releaserequest
- name: Task
  property_count: 5
  slug: relativityone-task
- name: UpdateEntityStatusRequest
  property_count: 1
  slug: relativityone-updateentitystatusrequest
- name: UpdateTaskRequest
  property_count: 2
  slug: relativityone-updatetaskrequest
json_structures:
- name: RelativityOne Legal Hold Structure
  property_count: 0
  slug: relativityone-legal-hold-structure
- name: RelativityOne Structure
  property_count: 0
  slug: relativityone-structure
jsonld:
- class_count: 0
  name: Relativityone Context
  property_count: 27
  slug: relativityone-context
layout: provider
modified: '2026-05-19'
name: RelativityOne
nav: Providers
network: true
overview: 'RelativityOne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Communications API, Custodians API, Entities API, and 8 more. Tagged areas include eDiscovery, Legal, Legal Hold, Document Management, and Compliance.


  The RelativityOne catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RelativityOne''s developer surface includes authentication, documentation, API reference, changelog, engineering blog, and 17 more developer resources.'
plans:
- name: RelativityOne Plans Pricing
  plan_count: 1
  slug: relativityone-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: RelativityOne Rate Limits
  slug: relativityone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RelativityOne — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: relativityone-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: RelativityOne API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 5
  slug: relativityone-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 65.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/relativityone/relativityone-2026-06-20T192820.png
security:
- kind: authentication
  name: RelativityOne Authentication
  slug: relativityone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RelativityOne Domain Security
  slug: relativityone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RelativityOne Vulnerability Disclosure
  slug: relativityone-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: RelativityOne Trust Center
  slug: relativityone-trust-center
  summary_line: FedRAMP, GDPR
slug: relativityone
tags:
- eDiscovery
- Legal
- Legal Hold
- Document Management
- Compliance
- Litigation
website: https://www.relativity.com
---
