---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ariba Sourcing Agentic Access
  operation_count: 7
  slug: ariba-sourcing-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 3
apis:
- baseURL: https://openapi.ariba.com/api/sourcing-approval/v2/prod
  baseurl_source: declared
  description: External approval task retrieval and action operations
  name: Ariba Sourcing Approval Tasks API
  slug: ariba-sourcing-approval-tasks-api
- baseURL: https://openapi.ariba.com/api/sourcing-approval/v2/prod
  baseurl_source: declared
  description: Sourcing document and workspace retrieval
  name: Ariba Sourcing Documents API
  slug: ariba-sourcing-documents-api
- baseURL: https://openapi.ariba.com/api/sourcing-approval/v2/prod
  baseurl_source: declared
  description: Approval group membership retrieval
  name: Ariba Sourcing Groups API
  slug: ariba-sourcing-groups-api
artifact_total: 75
collections:
- collection_type: postman
  name: Ariba Sourcing - External Approval Approval Tasks API
  slug: postman-ariba-sourcing-approval-tasks-api
- collection_type: postman
  name: Ariba Sourcing - External Approval Approval Tasks Documents API
  slug: postman-ariba-sourcing-documents-api
- collection_type: postman
  name: Ariba Sourcing - External Approval Approval Tasks Groups API
  slug: postman-ariba-sourcing-groups-api
- collection_type: open
  name: Ariba Sourcing - External Approval Approval Tasks API
  slug: open-ariba-sourcing-approval-tasks-api
- collection_type: open
  name: Ariba Sourcing - External Approval Approval Tasks Documents API
  slug: open-ariba-sourcing-documents-api
- collection_type: open
  name: Ariba Sourcing - External Approval Approval Tasks Groups API
  slug: open-ariba-sourcing-groups-api
common:
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/rules/ariba-sourcing-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ariba-sourcing-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/rules/ariba-sourcing-rules.yml
  title: ''
  type: Spectral
  url: rules/ariba-sourcing-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/rules/ariba-sourcing-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ariba-sourcing-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/json-ld/ariba-sourcing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ariba-sourcing-context.jsonld
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/vocabulary/ariba-sourcing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ariba-sourcing-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ariba-sourcing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/data-model/ariba-sourcing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ariba-sourcing-data-model.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/conventions/ariba-sourcing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ariba-sourcing-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ariba-sourcing/security/ariba-sourcing-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ariba-sourcing-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/ariba-sourcing/lifecycle/ariba-sourcing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ariba-sourcing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/lifecycle/ariba-sourcing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ariba-sourcing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/errors/ariba-sourcing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ariba-sourcing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/conformance/ariba-sourcing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ariba-sourcing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ariba-sourcing/well-known/ariba-sourcing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ariba-sourcing-security.txt
- group: auth
  href: https://artifacts.apis.io/ariba-sourcing/well-known/ariba-sourcing-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ariba-sourcing-help-security.txt
- group: agent
  href: https://artifacts.apis.io/ariba-sourcing/well-known/ariba-sourcing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ariba-sourcing-well-known.yml
- group: other
  href: https://artifacts.apis.io/ariba-sourcing/hosts/ariba-sourcing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariba-sourcing-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariba-sourcing/vendors/ariba-sourcing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariba-sourcing-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/spend-management/strategic-procurement-solutions.html
- group: commercial
  href: https://artifacts.apis.io/ariba-sourcing/plans/ariba-sourcing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ariba-sourcing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ariba-sourcing/rate-limits/ariba-sourcing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ariba-sourcing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ariba-sourcing/finops/ariba-sourcing-finops.yml
  title: ''
  type: FinOps
  url: finops/ariba-sourcing-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ariba-sourcing/overview
- group: agent
  href: https://artifacts.apis.io/ariba-sourcing/agentic-access/ariba-sourcing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ariba-sourcing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ariba-sourcing/security/ariba-sourcing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ariba-sourcing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ariba-sourcing/security/ariba-sourcing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariba-sourcing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ariba-sourcing/authentication/ariba-sourcing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ariba-sourcing-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.ariba.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/ariba-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/ariba-apis/help-for-sap-ariba-developer-portal/sap-ariba-developer-portal-quick-start-guide-for-developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/corporate/en/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP-archive
- group: build
  title: SAP Ariba Extensibility Samples
  type: CodeExamples
  url: https://github.com/SAP-archive/ariba-extensibility-samples
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/rules/ariba-sourcing-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/ariba-sourcing-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-sourcing/vocabulary/ariba-sourcing-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/ariba-sourcing-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/ariba-sourcing/privacy/ariba-sourcing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ariba-sourcing-privacy-policy.yml
created: '2024-01-01'
description: SAP Ariba Sourcing provides cloud-based strategic sourcing capabilities for procurement organizations. It enables supplier collaboration, RFx management, electronic auctions, and contract management through APIs that integrate sourcing processes with enterprise systems.
examples:
- key_count: 5
  name: External Approval Api Approvable Document Example
  slug: external-approval-api-approvable-document-example
- key_count: 4
  name: External Approval Api Approval Action Request Example
  slug: external-approval-api-approval-action-request-example
- key_count: 3
  name: External Approval Api Approval Action Response Example
  slug: external-approval-api-approval-action-response-example
- key_count: 6
  name: External Approval Api Approval Change Example
  slug: external-approval-api-approval-change-example
- key_count: 1
  name: External Approval Api Approval Changes Response Example
  slug: external-approval-api-approval-changes-response-example
- key_count: 1
  name: External Approval Api Approval Request Example
  slug: external-approval-api-approval-request-example
- key_count: 5
  name: External Approval Api Approval Task Example
  slug: external-approval-api-approval-task-example
- key_count: 2
  name: External Approval Api Approver Example
  slug: external-approval-api-approver-example
- key_count: 2
  name: External Approval Api Group Member Example
  slug: external-approval-api-group-member-example
- key_count: 2
  name: External Approval Api Group Members Response Example
  slug: external-approval-api-group-members-response-example
- key_count: 1
  name: External Approval Api Pending Approvables Response Example
  slug: external-approval-api-pending-approvables-response-example
- key_count: 6
  name: External Approval Api Pending Approval Task Example
  slug: external-approval-api-pending-approval-task-example
features:
- description: Enables external systems to retrieve, review, and approve or deny SAP Ariba sourcing approval tasks programmatically.
  name: External Approval Workflow
- description: Supports approval tasks for sourcing projects, RFX documents, contract workspaces, contract content, and supplier management projects.
  name: Multi-Document Type Support
- description: Well-defined rate limits of 20 req/sec, 400 req/min, 12000 req/hour, and 40000 req/day for production stability.
  name: Rate-Limited API Access
- description: Results pagination with offset and limit parameters plus X-Total-Count headers for efficient data retrieval.
  name: Pagination Support
- description: Supports approval flows with groups, enabling retrieval of group membership to identify eligible approvers.
  name: Group-Based Approval
- description: Enables downloading attachments associated with approvable documents for review prior to approval decisions.
  name: Attachment Downloads
finops:
- has_sources: false
  method: generated
  name: Ariba Sourcing Finops
  primary_unit: request
  service_category: API
  slug: ariba-sourcing-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ariba-sourcing.png
integrations:
- description: Route sourcing approval tasks to SAP ERP workflows and approval hierarchies.
  name: SAP ERP
- description: Orchestrate approval workflows across SAP Ariba and connected systems using SAP Integration Suite.
  name: SAP Integration Suite
- description: Approve contract workspaces and contract content documents through the external approval API.
  name: SAP Ariba Contracts
- description: Approve supplier lifecycle and performance management projects and supplier registration requests.
  name: SAP Ariba Supplier Management
json_schemas:
- name: GroupMembersResponse
  property_count: 2
  slug: ariba-sourcing-group-members-response
- name: ApprovableDocument
  property_count: 5
  slug: external-approval-api-approvable-document
- name: ApprovalActionRequest
  property_count: 4
  slug: external-approval-api-approval-action-request
- name: ApprovalActionResponse
  property_count: 3
  slug: external-approval-api-approval-action-response
- name: ApprovalChange
  property_count: 6
  slug: external-approval-api-approval-change
- name: ApprovalChangesResponse
  property_count: 1
  slug: external-approval-api-approval-changes-response
- name: ApprovalRequest
  property_count: 1
  slug: external-approval-api-approval-request
- name: ApprovalTask
  property_count: 5
  slug: external-approval-api-approval-task
- name: Approver
  property_count: 2
  slug: external-approval-api-approver
- name: GroupMember
  property_count: 2
  slug: external-approval-api-group-member
- name: GroupMembersResponse
  property_count: 2
  slug: external-approval-api-group-members-response
- name: PendingApprovablesResponse
  property_count: 1
  slug: external-approval-api-pending-approvables-response
- name: PendingApprovalTask
  property_count: 6
  slug: external-approval-api-pending-approval-task
json_structures:
- name: External Approval Api Approvable Document Structure
  property_count: 5
  slug: external-approval-api-approvable-document-structure
- name: External Approval Api Approval Action Request Structure
  property_count: 4
  slug: external-approval-api-approval-action-request-structure
- name: External Approval Api Approval Action Response Structure
  property_count: 3
  slug: external-approval-api-approval-action-response-structure
- name: External Approval Api Approval Change Structure
  property_count: 6
  slug: external-approval-api-approval-change-structure
- name: External Approval Api Approval Changes Response Structure
  property_count: 1
  slug: external-approval-api-approval-changes-response-structure
- name: External Approval Api Approval Request Structure
  property_count: 1
  slug: external-approval-api-approval-request-structure
- name: External Approval Api Approval Task Structure
  property_count: 5
  slug: external-approval-api-approval-task-structure
- name: External Approval Api Approver Structure
  property_count: 2
  slug: external-approval-api-approver-structure
- name: External Approval Api Group Member Structure
  property_count: 2
  slug: external-approval-api-group-member-structure
- name: External Approval Api Group Members Response Structure
  property_count: 2
  slug: external-approval-api-group-members-response-structure
- name: External Approval Api Pending Approvables Response Structure
  property_count: 1
  slug: external-approval-api-pending-approvables-response-structure
- name: External Approval Api Pending Approval Task Structure
  property_count: 6
  slug: external-approval-api-pending-approval-task-structure
jsonld:
- class_count: 13
  name: Ariba Sourcing Context
  property_count: 23
  slug: ariba-sourcing-context
- class_count: 13
  name: Ariba Sourcing External Approval Api Context
  property_count: 20
  slug: ariba-sourcing-external-approval-api-context
layout: provider
modified: '2026-05-19'
name: Ariba Sourcing
nav: Providers
network: true
overview: 'Ariba Sourcing is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Approval Tasks API, Documents API, and Groups API. Tagged areas include Approvals, Auctions, B2B, Contracts, and Procurement.


  The Ariba Sourcing catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Ariba Sourcing''s developer surface includes authentication, developer portal, documentation, getting-started guide, code examples, and 32 more developer resources.'
plans:
- name: Ariba Sourcing Plans Pricing
  plan_count: 3
  slug: ariba-sourcing-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Ariba Sourcing Rate Limits
  slug: ariba-sourcing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ariba Sourcing — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ariba-sourcing-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Ariba Sourcing API Rules
  rule_count: 71
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 3
  slug: ariba-sourcing-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Ariba Sourcing API Rules
  rule_count: 34
  severity_counts:
    error: 15
    hint: 0
    info: 5
    warn: 14
  slug: ariba-sourcing-spectral-rules
scopes:
- name: Ariba Sourcing Scopes
  scope_count: 0
  slug: ariba-sourcing-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.22
  coverage:
    artifact_dirs: 33
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 35.0
    developer_ergonomics: 33.1
    discoverability: 89.3
    operational_transparency: 50.0
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ariba-sourcing/ariba-sourcing-2026-06-20T172427.png
security:
- kind: authentication
  name: Ariba Sourcing Authentication
  slug: ariba-sourcing-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ariba Sourcing Domain Security
  slug: ariba-sourcing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ariba Sourcing Vulnerability Disclosure
  slug: ariba-sourcing-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: process-pending-approvals
  slug: ariba-sourcing-process-pending-approvals
  url: https://artifacts.apis.io/ariba-sourcing/skills/ariba-sourcing-process-pending-approvals.md
- name: sync-approval-changes
  slug: ariba-sourcing-sync-approval-changes
  url: https://artifacts.apis.io/ariba-sourcing/skills/ariba-sourcing-sync-approval-changes.md
slug: ariba-sourcing
tags:
- Approvals
- Auctions
- B2B
- Contracts
- Procurement
- RFx
- SAP
- Sourcing
- Supplier Management
- Supply Chain
use_cases:
- description: Automate the approval workflow for sourcing events and contracts by polling for pending tasks and submitting programmatic approval actions.
  name: Automated Sourcing Approvals
- description: Route SAP Ariba sourcing approval tasks to external ERP or workflow systems for approval by authorized personnel.
  name: ERP-Integrated Approvals
- description: Manage external approval of supplier registration and onboarding projects through the supplier management approval workflow.
  name: Supplier Onboarding Approval
- description: Integrate contract workspace approvals with enterprise contract management systems for streamlined legal and commercial review.
  name: Contract Approval Automation
website: https://www.sap.com/products/spend-management/strategic-procurement-solutions.html
---
