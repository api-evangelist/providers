---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: AgencyZoom Agentic Access
  operation_count: 117
  slug: agencyzoom-agentic-access
  summary_line: 117 operations · 64 acting
api_count: 2
apis:
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Authentication API from AgencyZoom — 3 operation(s) for authentication.
  name: AgencyZoom Authentication API
  slug: agencyzoom-authentication-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Business Classifications API from AgencyZoom — 1 operation(s) for business classifications.
  name: AgencyZoom Business Classifications API
  slug: agencyzoom-business-classifications-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Configuration and Settings API from AgencyZoom — 17 operation(s) for configuration and settings.
  name: AgencyZoom Configuration and Settings API
  slug: agencyzoom-configuration-and-settings-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Contact Management API from AgencyZoom — 1 operation(s) for contact management.
  name: AgencyZoom Contact Management API
  slug: agencyzoom-contact-management-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Customer Management API from AgencyZoom — 14 operation(s) for customer management.
  name: AgencyZoom Customer Management API
  slug: agencyzoom-customer-management-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Dashboard API from AgencyZoom — 1 operation(s) for dashboard.
  name: AgencyZoom Dashboard API
  slug: agencyzoom-dashboard-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Department and Groups API from AgencyZoom — 1 operation(s) for department and groups.
  name: AgencyZoom Department and Groups API
  slug: agencyzoom-department-and-groups-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Lead Management API from AgencyZoom — 21 operation(s) for lead management.
  name: AgencyZoom Lead Management API
  slug: agencyzoom-lead-management-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Life and Health Lead Management API from AgencyZoom — 1 operation(s) for life and health lead management.
  name: AgencyZoom Life and Health Lead Management API
  slug: agencyzoom-life-and-health-lead-management-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Opportunity Management API from AgencyZoom — 12 operation(s) for opportunity management.
  name: AgencyZoom Opportunity Management API
  slug: agencyzoom-opportunity-management-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Pipeline API from AgencyZoom — 3 operation(s) for pipeline.
  name: AgencyZoom Pipeline API
  slug: agencyzoom-pipeline-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Service Center API from AgencyZoom — 6 operation(s) for service center.
  name: AgencyZoom Service Center API
  slug: agencyzoom-service-center-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Task Management API from AgencyZoom — 6 operation(s) for task management.
  name: AgencyZoom Task Management API
  slug: agencyzoom-task-management-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The Thread API from AgencyZoom — 10 operation(s) for thread.
  name: AgencyZoom Thread API
  slug: agencyzoom-thread-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: The User Management API from AgencyZoom — 1 operation(s) for user management.
  name: AgencyZoom User Management API
  slug: agencyzoom-user-management-api
- baseURL: https://api.agencyzoom.com
  baseurl_source: declared
  description: Use V4 sso code to login.
  name: AgencyZoom V4SSO Authentication API
  slug: agencyzoom-v4sso-authentication-api
artifact_total: 89
collections:
- collection_type: open
  name: AgencyZoom Authentication API
  slug: open-agencyzoom-authentication-api
- collection_type: open
  name: AgencyZoom Authentication Configuration API
  slug: open-agencyzoom-configuration-api
- collection_type: open
  name: AgencyZoom Authentication Customers API
  slug: open-agencyzoom-customers-api
- collection_type: open
  name: AgencyZoom Authentication Email API
  slug: open-agencyzoom-email-api
- collection_type: open
  name: AgencyZoom Authentication Leads API
  slug: open-agencyzoom-leads-api
- collection_type: open
  name: AgencyZoom Authentication Opportunities API
  slug: open-agencyzoom-opportunities-api
- collection_type: open
  name: AgencyZoom Authentication Pipelines API
  slug: open-agencyzoom-pipelines-api
- collection_type: open
  name: AgencyZoom Authentication Policies API
  slug: open-agencyzoom-policies-api
- collection_type: open
  name: AgencyZoom API
  slug: open-agencyzoom
common:
- group: commercial
  href: https://artifacts.apis.io/agencyzoom/plans/agencyzoom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agencyzoom-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agencyzoom/rules/agencyzoom-rules.yml
  title: ''
  type: Spectral
  url: rules/agencyzoom-rules.yml
- group: design
  href: https://artifacts.apis.io/agencyzoom/json-ld/agencyzoom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agencyzoom-context.jsonld
- group: design
  href: https://artifacts.apis.io/agencyzoom/vocabulary/agencyzoom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agencyzoom-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agencyzoom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agencyzoom/data-model/agencyzoom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agencyzoom-data-model.yml
- group: design
  href: https://artifacts.apis.io/agencyzoom/errors/agencyzoom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agencyzoom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agencyzoom/conformance/agencyzoom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agencyzoom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agencyzoom/llms/agencyzoom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agencyzoom-llms.txt
- group: auth
  href: https://artifacts.apis.io/agencyzoom/well-known/agencyzoom-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agencyzoom-support-security.txt
- group: agent
  href: https://artifacts.apis.io/agencyzoom/well-known/agencyzoom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agencyzoom-well-known.yml
- group: other
  href: https://artifacts.apis.io/agencyzoom/hosts/agencyzoom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agencyzoom-hosts.yml
- group: build
  href: https://artifacts.apis.io/agencyzoom/integrations/agencyzoom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agencyzoom-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agencyzoom/vendors/agencyzoom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agencyzoom-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.agencyzoom.com/en/
- group: start
  title: ''
  type: Login
  url: https://app.agencyzoom.com/login
- group: other
  href: https://artifacts.apis.io/agencyzoom/capabilities/agencyzoom-capability-edges.yml
  title: AgencyZoom Business Capability Map
  type: CapabilityMap
  url: capabilities/agencyzoom-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agencyzoom/agentic-access/agencyzoom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agencyzoom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agencyzoom/security/agencyzoom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agencyzoom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agencyzoom/authentication/agencyzoom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agencyzoom-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agencyzoom
- group: company
  title: ''
  type: Website
  url: https://agencyzoom.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.agencyzoom.com/openapi/
- group: commercial
  title: ''
  type: Pricing
  url: https://agencyzoom.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.agencyzoom.com/signup
created: '2026-05-11'
description: AgencyZoom is a sales automation and customer retention platform built specifically for property and casualty insurance agencies, combining lead management, sales pipelines, automated onboarding, and producer performance analytics in one workflow. The platform integrates with major agency management systems and rating engines to consolidate prospect and policy data. AgencyZoom exposes a REST API documented via OpenAPI for accessing contacts, policies, pipeline, and activity data.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agencyzoom.png
json_schemas:
- name: AmsPolicy
  property_count: 20
  slug: agencyzoom-ams-policy
- name: BatchContactDataRequest
  property_count: 1
  slug: agencyzoom-batch-contact-data-request
- name: BusinessClassificationRequest
  property_count: 6
  slug: agencyzoom-business-classification-request
- name: BusinessClassificationResponse
  property_count: 3
  slug: agencyzoom-business-classification-response
- name: CreateOpportunityRequest
  property_count: 11
  slug: agencyzoom-create-opportunity-request
- name: CustomFieldDef
  property_count: 5
  slug: agencyzoom-custom-field-def
- name: CustomerSearchRequest
  property_count: 20
  slug: agencyzoom-customer-search-request
- name: CustomerUpdateRequest
  property_count: 25
  slug: agencyzoom-customer-update-request
- name: DashboardDataRequest
  property_count: 6
  slug: agencyzoom-dashboard-data-request
- name: DashboardData
  property_count: 3
  slug: agencyzoom-dashboard-data
- name: DepartmentGroupsRequest
  property_count: 1
  slug: agencyzoom-department-groups-request
- name: DepartmentGroups
  property_count: 2
  slug: agencyzoom-department-groups
- name: DriverRequest
  property_count: 9
  slug: agencyzoom-driver-request
- name: Employee
  property_count: 12
  slug: agencyzoom-employee
- name: GenericSuccessResponse
  property_count: 3
  slug: agencyzoom-generic-success-response
- name: GetDriverDto
  property_count: 10
  slug: agencyzoom-get-driver-dto
- name: LeadChangeStatusRequest
  property_count: 11
  slug: agencyzoom-lead-change-status-request
- name: LeadDetail
  property_count: 77
  slug: agencyzoom-lead-detail
- name: LeadOpportunityUpdateRequest
  property_count: 10
  slug: agencyzoom-lead-opportunity-update-request
- name: LeadSearchRequest
  property_count: 21
  slug: agencyzoom-lead-search-request
- name: LeadSource
  property_count: 4
  slug: agencyzoom-lead-source
- name: LifeProfessional
  property_count: 6
  slug: agencyzoom-life-professional
- name: LifeSearchRequest
  property_count: 20
  slug: agencyzoom-life-search-request
- name: LifeSearchResponse
  property_count: 4
  slug: agencyzoom-life-search-response
- name: LoginRequest
  property_count: 3
  slug: agencyzoom-login-request
- name: LoginResponse
  property_count: 5
  slug: agencyzoom-login-response
- name: Opportunity
  property_count: 10
  slug: agencyzoom-opportunity
- name: PolicyUpdateRequest
  property_count: 22
  slug: agencyzoom-policy-update-request
- name: ProducersResponse
  property_count: 1
  slug: agencyzoom-producers-response
- name: ProductLine
  property_count: 4
  slug: agencyzoom-product-line
- name: RecycleEvents
  property_count: 2
  slug: agencyzoom-recycle-events
- name: RefreshTokenRequest
  property_count: 1
  slug: agencyzoom-refresh-token-request
- name: RefreshTokenResponse
  property_count: 5
  slug: agencyzoom-refresh-token-response
- name: SearchMessageRequest
  property_count: 9
  slug: agencyzoom-search-message-request
- name: SearchMessageResponse
  property_count: 2
  slug: agencyzoom-search-message-response
- name: SearchServiceTicketResponse
  property_count: 4
  slug: agencyzoom-search-service-ticket-response
- name: SearchServiceTicketsRequest
  property_count: 26
  slug: agencyzoom-search-service-tickets-request
- name: SearchThreadRequest
  property_count: 12
  slug: agencyzoom-search-thread-request
- name: ServiceTicketCompleteRequest
  property_count: 4
  slug: agencyzoom-service-ticket-complete-request
- name: ServiceTicketCreateRequest
  property_count: 15
  slug: agencyzoom-service-ticket-create-request
- name: ServiceTicketDetail
  property_count: 41
  slug: agencyzoom-service-ticket-detail
- name: TaskCreateRequest
  property_count: 12
  slug: agencyzoom-task-create-request
- name: Task
  property_count: 17
  slug: agencyzoom-task
- name: TaskSearchRequest
  property_count: 14
  slug: agencyzoom-task-search-request
- name: TaskSearchResponse
  property_count: 5
  slug: agencyzoom-task-search-response
- name: TaskUpdateRequest
  property_count: 13
  slug: agencyzoom-task-update-request
- name: UnreadThreadResponse
  property_count: 2
  slug: agencyzoom-unread-thread-response
- name: UpdateOpportunityRequest
  property_count: 10
  slug: agencyzoom-update-opportunity-request
- name: UpdateProfileRequest
  property_count: 4
  slug: agencyzoom-update-profile-request
- name: V4ssoAuthResponse
  property_count: 1
  slug: agencyzoom-v4sso-auth-response
- name: V4ssoLoginRequest
  property_count: 2
  slug: agencyzoom-v4sso-login-request
- name: VehicleRequest
  property_count: 5
  slug: agencyzoom-vehicle-request
- name: Workflow
  property_count: 6
  slug: agencyzoom-workflow
- name: WorkflowStage
  property_count: 4
  slug: agencyzoom-workflow-stage
- name: WrittenPolicy
  property_count: 21
  slug: agencyzoom-written-policy
jsonld:
- class_count: 120
  name: Agencyzoom Context
  property_count: 405
  slug: agencyzoom-context
layout: provider
modified: '2026-05-11'
name: AgencyZoom
nav: Providers
network: true
overview: 'AgencyZoom publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authentication API, Business Classifications API, Configuration and Settings API, and 13 more. Tagged areas include Insurance, Insurtech, CRM, Sales Automation, and Agency Management.


  The AgencyZoom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgencyZoom''s developer surface includes support, authentication, documentation, pricing, signup flow, and 20 more developer resources.'
plans:
- name: AgencyZoom Plans Pricing
  plan_count: 5
  slug: agencyzoom-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AgencyZoom API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 11
  slug: agencyzoom-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 16.6
      score: 16.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 27.3
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agencyzoom/agencyzoom-2026-06-20T165842.png
security:
- kind: authentication
  name: AgencyZoom Authentication
  slug: agencyzoom-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AgencyZoom Domain Security
  slug: agencyzoom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: agencyzoom-create-customer-with-note
  slug: agencyzoom-create-customer-with-note
  url: https://artifacts.apis.io/agencyzoom/skills/agencyzoom-create-customer-with-note.md
- name: agencyzoom-create-lead-with-note
  slug: agencyzoom-create-lead-with-note
  url: https://artifacts.apis.io/agencyzoom/skills/agencyzoom-create-lead-with-note.md
- name: agencyzoom-create-ticket-with-quote
  slug: agencyzoom-create-ticket-with-quote
  url: https://artifacts.apis.io/agencyzoom/skills/agencyzoom-create-ticket-with-quote.md
slug: agencyzoom
tags:
- Insurance
- Insurtech
- CRM
- Sales Automation
- Agency Management
- Customer Retention
website: https://agencyzoom.com
---
