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
    event_surface_described: verified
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: GUIDEcx, Inc. Agentic Access
  operation_count: 61
  slug: guidecx-agentic-access
  summary_line: 61 operations · 34 acting
api_count: 1
apis:
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Custom Fields API from GUIDEcx, Inc., for custom fields.
  name: GUIDEcx, Inc. Custom Fields API
  slug: guidecx-custom-fields-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Custom Merge Tags API from GUIDEcx, Inc., for custom merge tags.
  name: GUIDEcx, Inc. Custom Merge Tags API
  slug: guidecx-custom-merge-tags-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Milestones API from GUIDEcx, Inc., for milestones.
  name: GUIDEcx, Inc. Milestones API
  slug: guidecx-milestones-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Notes API from GUIDEcx, Inc., for notes.
  name: GUIDEcx, Inc. Notes API
  slug: guidecx-notes-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Project Tags API from GUIDEcx, Inc., for project tags.
  name: GUIDEcx, Inc. Project Tags API
  slug: guidecx-project-tags-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: A GUIDEcx Project is the main record for collaboration for your team. Projects can be managed with customers, individuals, or with internal teams.
  name: GUIDEcx, Inc. Projects API
  slug: guidecx-projects-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Task Groups API from GUIDEcx, Inc., for task groups.
  name: GUIDEcx, Inc. Task Groups API
  slug: guidecx-task-groups-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Task Tags API from GUIDEcx, Inc., for task tags.
  name: GUIDEcx, Inc. Task Tags API
  slug: guidecx-task-tags-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: Tasks are how you collaborate one work to be done with your customer. Tasks can be assigned to an internal team member, a customer, or a third party.
  name: GUIDEcx, Inc. Tasks API
  slug: guidecx-tasks-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Template API provides developers the ability to manage the library of project plan templates for your team to use when managing projects. These templates can be added to projects using the Project
  name: GUIDEcx, Inc. Templates API
  slug: guidecx-templates-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: Time tracking is how organizations record the working hours of employees and ensure those employees are compensated accurately for their time. GUIDEcx Time Tracking is a way that organizations and pro
  name: GUIDEcx, Inc. Time Management API
  slug: guidecx-time-management-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: The Users API from GUIDEcx, Inc., for users.
  name: GUIDEcx, Inc. Users API
  slug: guidecx-users-api
- baseURL: https://api.guidecx.com
  baseurl_source: declared
  description: '*Note*: this is an experimental feature. Not all events documented here are fully supported yet and event payloads may change without notice. A webhook is a user-defined callback over HTTP. You can us'
  name: GUIDEcx, Inc. Webhooks API
  slug: guidecx-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Guidecx Webhooks
  slug: guidecx-webhooks
common:
- group: other
  href: https://artifacts.apis.io/guidecx/capabilities/guidecx-capability-edges.yml
  title: GUIDEcx, Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/guidecx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/guidecx/agentic-access/guidecx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/guidecx-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/guidecx/plans/guidecx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guidecx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/guidecx/rules/guidecx-rules.yml
  title: ''
  type: Spectral
  url: rules/guidecx-rules.yml
- group: design
  href: https://artifacts.apis.io/guidecx/json-ld/guidecx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/guidecx-context.jsonld
- group: design
  href: https://artifacts.apis.io/guidecx/vocabulary/guidecx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guidecx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/guidecx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/guidecx/asyncapi/guidecx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/guidecx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/guidecx/data-model/guidecx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/guidecx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/guidecx/changelog/guidecx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/guidecx-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.guidecx.com/
- group: auth
  href: https://artifacts.apis.io/guidecx/authentication/guidecx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guidecx-authentication.yml
- group: design
  href: https://artifacts.apis.io/guidecx/errors/guidecx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/guidecx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/guidecx/conformance/guidecx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guidecx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guidecx/llms/guidecx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guidecx-llms.txt
- group: auth
  href: https://artifacts.apis.io/guidecx/well-known/guidecx-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guidecx-help-security.txt
- group: agent
  href: https://artifacts.apis.io/guidecx/well-known/guidecx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guidecx-well-known.yml
- group: other
  href: https://artifacts.apis.io/guidecx/hosts/guidecx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guidecx-hosts.yml
- group: other
  href: https://artifacts.apis.io/guidecx/vendors/guidecx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guidecx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.guidecx.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guidecx.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.guidecx.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.guidecx.com/en/articles/5643518-single-sign-on-sso-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/guidecx
- group: auth
  href: https://artifacts.apis.io/guidecx/security/guidecx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/guidecx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/guidecx/security/guidecx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guidecx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.guidecx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.guidecx.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.guidecx.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.guidecx.com/products/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.guidecx.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.guidecx.com/en/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://help.guidecx.com/mcp
  - status: 200
    url: https://www.guidecx.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GUIDEcx, Inc. provides a customer onboarding platform that helps businesses streamline the onboarding process with automated workflows, AI‑driven insights, and integrations to major CRMs like Salesforce, HubSpot, and Microsoft Dynamics. The solution offers project‑management features, real‑time visibility, and compliance certifications such as SOC 2, enabling teams to reduce time‑to‑value, improve client engagement, and maintain secure data handling.
image: https://guidecx.tempurl.host/wp-content/uploads/2023/02/BETTER-ONBOARDING-STARTS-TODAY.png
json_schemas:
- name: CreateProjectRequest
  property_count: 14
  slug: guidecx-create-project-request
- name: CreateTaskInput
  property_count: 14
  slug: guidecx-create-task-input
- name: CreateTimeRecordRequest
  property_count: 8
  slug: guidecx-create-time-record-request
- name: ProjectDetailsResponse
  property_count: 30
  slug: guidecx-project-details-response
- name: UpdateProjectData
  property_count: 7
  slug: guidecx-update-project-data
- name: UpdateTaskData
  property_count: 10
  slug: guidecx-update-task-data
jsonld:
- class_count: 109
  name: Guidecx Context
  property_count: 178
  slug: guidecx-context
layout: provider
modified: '2026-12-02'
name: GUIDEcx, Inc.
nav: Providers
network: true
overview: 'GUIDEcx, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Custom Fields API, Custom Merge Tags API, Milestones API, and 10 more. Tagged areas include Customer Onboarding, Software-as-a-Service, CRM Integration, Artificial Intelligence, and Project Management.


  The GUIDEcx, Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GUIDEcx, Inc.''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: GUIDEcx, Inc. Plans Pricing
  plan_count: 2
  slug: guidecx-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: GUIDEcx, Inc. API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 8
  slug: guidecx-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.22
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/guidecx/guidecx-2026-12-08T213553.png
security:
- kind: authentication
  name: GUIDEcx, Inc. Authentication
  slug: guidecx-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GUIDEcx, Inc. Domain Security
  slug: guidecx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GUIDEcx, Inc. Trust Center
  slug: guidecx-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: guidecx-add-note-to-project
  slug: guidecx-add-note-to-project
  url: https://artifacts.apis.io/guidecx/skills/guidecx-add-note-to-project.md
- name: guidecx-create-project-with-team
  slug: guidecx-create-project-with-team
  url: https://artifacts.apis.io/guidecx/skills/guidecx-create-project-with-team.md
- name: guidecx-create-task-with-custom-field
  slug: guidecx-create-task-with-custom-field
  url: https://artifacts.apis.io/guidecx/skills/guidecx-create-task-with-custom-field.md
slug: guidecx
tags:
- Customer Onboarding
- Software-as-a-Service
- CRM Integration
- Artificial Intelligence
- Project Management
website: https://www.guidecx.com/
---
