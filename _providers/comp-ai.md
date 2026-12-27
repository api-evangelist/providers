---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 241
  human_in_the_loop: 20
  name: Comp AI Agentic Access
  operation_count: 412
  slug: comp-ai-agentic-access
  summary_line: 412 operations · 241 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Generate signed download links for files attached to compliance tasks, comments, evidence records, and workflow reviews.
  name: Comp AI Attachments API
  slug: comp-ai-attachments-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Retrieve audit trails for compliance activity, evidence changes, access decisions, and customer-facing security review workflows.
  name: Comp AI Audit Logs API
  slug: comp-ai-audit-logs-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Run AWS, Azure, and GCP cloud security scans, detect enabled services, review findings, and connect cloud posture results to compliance work.
  name: Comp AI Cloud Security API
  slug: comp-ai-cloudsecurity-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create and manage collaboration comments on compliance entities such as tasks, policies, risks, vendors, and findings.
  name: Comp AI Comments API
  slug: comp-ai-comments-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage organization context that helps Comp AI tailor policies, assessments, and compliance automation to the business.
  name: Comp AI Context API
  slug: comp-ai-context-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage controls, map them to policies, tasks, framework requirements, and evidence document types, and track implementation progress.
  name: Comp AI Controls API
  slug: comp-ai-controls-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Register employee devices, submit device compliance check-ins, download agent builds, and manage endpoint security status.
  name: Comp AI Device Agent API
  slug: comp-ai-device-agent-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Read and manage employee device inventory and Fleet compliance data used for endpoint security controls.
  name: Comp AI Devices API
  slug: comp-ai-devices-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Export task evidence, automation evidence, and reviewer-ready evidence bundles as PDF or ZIP files.
  name: Comp AI Evidence Export API
  slug: comp-ai-evidence-export-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Export all organization evidence for an auditor review package.
  name: Comp AI Evidence Export (Auditor) API
  slug: comp-ai-evidence-export-auditor-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Collect, review, upload, and export structured evidence submissions for compliance tasks and document requirements.
  name: Comp AI Evidence Forms API
  slug: comp-ai-evidence-forms-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create, review, update, and track audit findings, remediation activity, and finding history for an organization.
  name: Comp AI Findings API
  slug: comp-ai-findings-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage SOC 2, ISO 27001, HIPAA, GDPR, and custom framework instances, requirements, scores, and sync history.
  name: Comp AI Frameworks API
  slug: comp-ai-frameworks-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Connect vendor systems, configure OAuth apps, run compliance checks, sync employees, manage variables, and collect automated evidence.
  name: Comp AI Integrations API
  slug: comp-ai-integrations-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: The ISMS API from Comp AI — 17 operation(s) for isms.
  name: Comp AI ISMS API
  slug: comp-ai-isms-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Upload source documents, process them for retrieval, and manage reusable manual answers that power questionnaires and AI policy workflows.
  name: Comp AI Knowledge Base API
  slug: comp-ai-knowledge-base-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: The Offboarding Checklist API from Comp AI — 11 operation(s) for offboarding checklist.
  name: Comp AI Offboarding Checklist API
  slug: comp-ai-offboarding-checklist-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage organization chart metadata and evidence used for governance, accountability, and audit readiness.
  name: Comp AI Org Chart API
  slug: comp-ai-org-chart-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage organization profile data, API keys, logos, ownership, role notifications, and access approval settings.
  name: Comp AI Organization API
  slug: comp-ai-organization-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Invite and manage workforce members, training status, device compliance, email preferences, and employee evidence records.
  name: Comp AI People API
  slug: comp-ai-people-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create, version, publish, export, map, and improve compliance policies with AI-assisted drafting and approval workflows.
  name: Comp AI Policies API
  slug: comp-ai-policies-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Parse security questionnaires, generate answers from approved evidence, save reviewer edits, stream progress, and export completed files.
  name: Comp AI Questionnaire API
  slug: comp-ai-questionnaire-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create, update, and report on organizational risks with ownership, departments, and compliance remediation status.
  name: Comp AI Risks API
  slug: comp-ai-risks-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create custom roles and resolve permission sets for organization-level access control.
  name: Comp AI Roles API
  slug: comp-ai-roles-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create AI-powered penetration test runs, track progress, inspect findings and events, and download markdown or PDF reports.
  name: Comp AI Security Penetration Tests API
  slug: comp-ai-security-penetration-tests-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create, auto-fill, review, approve, and export ISO 27001 Statement of Applicability documents.
  name: Comp AI SOA API
  slug: comp-ai-soa-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Create, version, run, and inspect automated evidence collection workflows attached to compliance tasks.
  name: Comp AI Task Automations API
  slug: comp-ai-task-automations-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage task items and attachments linked to operational entities such as risks and vendors.
  name: Comp AI Task Management API
  slug: comp-ai-task-management-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage compliance task lifecycle, assignments, review approvals, evidence uploads, policy links, and activity history.
  name: Comp AI Tasks API
  slug: comp-ai-tasks-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Track audit and compliance readiness timelines, phases, and review milestones for an organization.
  name: Comp AI Timelines API
  slug: comp-ai-timelines-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Record security awareness and HIPAA training completion status and generate completion certificates.
  name: Comp AI Training API
  slug: comp-ai-training-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage external Trust Center access requests, NDA signing, grants, tokenized document downloads, public FAQs, and reviewer access.
  name: Comp AI Trust Access API
  slug: comp-ai-trust-access-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Configure the live Trust Center, custom domain, public overview, FAQs, compliance resources, documents, links, and vendor disclosures.
  name: Comp AI Trust Portal API
  slug: comp-ai-trust-portal-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: The Uploads API from Comp AI — 1 operation(s) for uploads.
  name: Comp AI Uploads API
  slug: comp-ai-uploads-api
- baseURL: https://api.trycomp.ai
  baseurl_source: declared
  description: Manage third-party vendors, global vendor search, risk assessment triggers, and Trust Center vendor visibility.
  name: Comp AI Vendors API
  slug: comp-ai-vendors-api
artifact_total: 114
common:
- group: other
  href: https://artifacts.apis.io/comp-ai/capabilities/comp-ai-capability-edges.yml
  title: Comp AI Business Capability Map
  type: CapabilityMap
  url: capabilities/comp-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/comp-ai/plans/comp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comp-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/comp-ai/agentic-access/comp-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comp-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/comp-ai/rules/comp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/comp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/comp-ai/json-ld/comp-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comp-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/comp-ai/vocabulary/comp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comp-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/comp-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/comp-ai/data-model/comp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comp-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.trycomp.ai/
- group: auth
  href: https://artifacts.apis.io/comp-ai/authentication/comp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comp-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/comp-ai/errors/comp-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comp-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/comp-ai/conformance/comp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/comp-ai/well-known/comp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/comp-ai/hosts/comp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/comp-ai/vendors/comp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comp-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.trycomp.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trycomp.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trycomp.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.trycomp.ai/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trust-center
- group: docs
  title: ''
  type: Documentation
  url: https://www.trycomp.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.trycomp.ai/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trycomp.ai/docs/integrations/oauth-setup
- group: auth
  href: https://artifacts.apis.io/comp-ai/security/comp-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/comp-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/comp-ai/security/comp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trycomp.ai/
- group: other
  href: https://artifacts.apis.io/comp-ai/privacy/comp-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comp-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comp-ai/compliance/comp-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/comp-ai-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.trycomp.ai/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Comp AI provides AI‑driven compliance automation for SOC 2, ISO 27001, HIPAA and GDPR. Their platform automates evidence collection, policy management and audit readiness, offering a dashboard, integrations with over 580 services and a security‑first architecture. Backed by a $34 M Series A, Comp AI serves fast‑growing SaaS teams to achieve compliance faster and at lower cost.
finops:
- has_sources: true
  method: derived
  name: Comp AI Finops
  primary_unit: ''
  service_category: ''
  slug: comp-ai-finops
  template: true
image: https://www.trycomp.ai/og.webp
json_schemas:
- name: AddFrameworksDto
  property_count: 1
  slug: comp-ai-add-frameworks-dto
- name: AnswerSingleQuestionDto
  property_count: 5
  slug: comp-ai-answer-single-question-dto
- name: AttachmentResponseDto
  property_count: 6
  slug: comp-ai-attachment-response-dto
- name: AuthCodeDto
  property_count: 0
  slug: comp-ai-auth-code-dto
- name: AutoAnswerDto
  property_count: 0
  slug: comp-ai-auto-answer-dto
- name: BulkCreatePeopleDto
  property_count: 1
  slug: comp-ai-bulk-create-people-dto
- name: CheckInDto
  property_count: 0
  slug: comp-ai-check-in-dto
- name: CommentResponseDto
  property_count: 5
  slug: comp-ai-comment-response-dto
- name: CompleteChecklistItemDto
  property_count: 5
  slug: comp-ai-complete-checklist-item-dto
- name: CreateAttachmentDto
  property_count: 8
  slug: comp-ai-create-attachment-dto
- name: CreateCommentDto
  property_count: 6
  slug: comp-ai-create-comment-dto
- name: CreateConnectionDto
  property_count: 3
  slug: comp-ai-create-connection-dto
- name: CreateContextDto
  property_count: 3
  slug: comp-ai-create-context-dto
- name: CreateControlDto
  property_count: 6
  slug: comp-ai-create-control-dto
- name: CreateCustomFrameworkDto
  property_count: 3
  slug: comp-ai-create-custom-framework-dto
- name: CreateCustomRequirementDto
  property_count: 3
  slug: comp-ai-create-custom-requirement-dto
- name: CreateFindingDto
  property_count: 12
  slug: comp-ai-create-finding-dto
- name: CreatePeopleDto
  property_count: 6
  slug: comp-ai-create-people-dto
- name: CreateRiskDto
  property_count: 12
  slug: comp-ai-create-risk-dto
- name: CreateRoleDto
  property_count: 3
  slug: comp-ai-create-role-dto
- name: CreateTemplateItemDto
  property_count: 3
  slug: comp-ai-create-template-item-dto
- name: CreateVendorDto
  property_count: 11
  slug: comp-ai-create-vendor-dto
- name: DeleteAllManualAnswersDto
  property_count: 0
  slug: comp-ai-delete-all-manual-answers-dto
- name: DeleteAnswerDto
  property_count: 0
  slug: comp-ai-delete-answer-dto
- name: DeleteManualAnswerDto
  property_count: 0
  slug: comp-ai-delete-manual-answer-dto
- name: DeviceResponseDto
  property_count: 62
  slug: comp-ai-device-response-dto
- name: EnsureIsmsSetupDto
  property_count: 1
  slug: comp-ai-ensure-isms-setup-dto
- name: ExchangeCodeDto
  property_count: 0
  slug: comp-ai-exchange-code-dto
- name: ExportByIdDto
  property_count: 0
  slug: comp-ai-export-by-id-dto
- name: ExportIsmsDocumentDto
  property_count: 2
  slug: comp-ai-export-isms-document-dto
- name: GenerateAllDto
  property_count: 1
  slug: comp-ai-generate-all-dto
- name: InvitePeopleDto
  property_count: 1
  slug: comp-ai-invite-people-dto
- name: LinkControlsDto
  property_count: 1
  slug: comp-ai-link-controls-dto
- name: LinkDocumentTypesDto
  property_count: 1
  slug: comp-ai-link-document-types-dto
- name: LinkIsmsControlsDto
  property_count: 1
  slug: comp-ai-link-isms-controls-dto
- name: LinkPoliciesDto
  property_count: 1
  slug: comp-ai-link-policies-dto
- name: LinkRequirementsDto
  property_count: 1
  slug: comp-ai-link-requirements-dto
- name: LinkRequirementsToControlDto
  property_count: 1
  slug: comp-ai-link-requirements-to-control-dto
- name: LinkTasksDto
  property_count: 1
  slug: comp-ai-link-tasks-dto
- name: MarkExceptionDto
  property_count: 3
  slug: comp-ai-mark-exception-dto
- name: PeopleResponseDto
  property_count: 12
  slug: comp-ai-people-response-dto
- name: PolicyResponseDto
  property_count: 20
  slug: comp-ai-policy-response-dto
- name: ProcessDocumentsDto
  property_count: 0
  slug: comp-ai-process-documents-dto
- name: RegisterDeviceDto
  property_count: 0
  slug: comp-ai-register-device-dto
- name: RunCheckForTaskDto
  property_count: 3
  slug: comp-ai-run-check-for-task-dto
- name: SaveManualAnswerDto
  property_count: 0
  slug: comp-ai-save-manual-answer-dto
- name: SaveVariablesDto
  property_count: 2
  slug: comp-ai-save-variables-dto
- name: SubmitIsmsForApprovalDto
  property_count: 1
  slug: comp-ai-submit-isms-for-approval-dto
- name: ToggleCheckForTaskDto
  property_count: 3
  slug: comp-ai-toggle-check-for-task-dto
- name: TriggerAutoAnswerResponseDto
  property_count: 7
  slug: comp-ai-trigger-auto-answer-response-dto
- name: UpdateAwsScanModeDto
  property_count: 1
  slug: comp-ai-update-aws-scan-mode-dto
- name: UpdateCommentDto
  property_count: 3
  slug: comp-ai-update-comment-dto
- name: UpdateConnectionDto
  property_count: 2
  slug: comp-ai-update-connection-dto
- name: UpdateConnectionServicesDto
  property_count: 2
  slug: comp-ai-update-connection-services-dto
- name: UpdateContextDto
  property_count: 3
  slug: comp-ai-update-context-dto
- name: UpdateCustomFrameworkDto
  property_count: 2
  slug: comp-ai-update-custom-framework-dto
- name: UpdateFindingDto
  property_count: 5
  slug: comp-ai-update-finding-dto
- name: UpdatePeopleDto
  property_count: 14
  slug: comp-ai-update-people-dto
- name: UpdatePolicyDto
  property_count: 14
  slug: comp-ai-update-policy-dto
- name: UpdateRiskDto
  property_count: 12
  slug: comp-ai-update-risk-dto
- name: UpdateRoleDto
  property_count: 3
  slug: comp-ai-update-role-dto
- name: UpdateTemplateItemDto
  property_count: 5
  slug: comp-ai-update-template-item-dto
- name: UploadAndParseDto
  property_count: 5
  slug: comp-ai-upload-and-parse-dto
- name: UploadAttachmentDto
  property_count: 6
  slug: comp-ai-upload-attachment-dto
- name: UploadDocumentDto
  property_count: 6
  slug: comp-ai-upload-document-dto
- name: UploadOrgChartDto
  property_count: 3
  slug: comp-ai-upload-org-chart-dto
jsonld:
- class_count: 120
  name: Comp Ai Context
  property_count: 249
  slug: comp-ai-context
layout: provider
modified: '2026-10-09'
name: Comp AI
nav: Providers
network: true
overview: 'Comp AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Attachments API, Audit Logs API, Cloud Security API, and 32 more. Tagged areas include Compliance, Artificial Intelligence, SOC 2, ISO 27001, and HIPAA.


  The Comp AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Comp AI''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, and 23 more developer resources.'
plans:
- name: Comp AI Plans Pricing
  plan_count: 0
  slug: comp-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Comp AI API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: comp-ai-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.11
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 68.1
    developer_ergonomics: 41.3
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/comp-ai/comp-ai-2026-11-03T125003.png
security:
- kind: authentication
  name: Comp AI Authentication
  slug: comp-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Comp AI Domain Security
  slug: comp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Comp AI Trust Center
  slug: comp-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 5
skills:
- name: comp-ai-attachment-upload-and-download
  slug: comp-ai-attachment-upload-and-download
  url: https://artifacts.apis.io/comp-ai/skills/comp-ai-attachment-upload-and-download.md
- name: comp-ai-create-and-approve-task
  slug: comp-ai-create-and-approve-task
  url: https://artifacts.apis.io/comp-ai/skills/comp-ai-create-and-approve-task.md
- name: comp-ai-create-and-test-connection
  slug: comp-ai-create-and-test-connection
  url: https://artifacts.apis.io/comp-ai/skills/comp-ai-create-and-test-connection.md
- name: comp-ai-create-update-delete-automation
  slug: comp-ai-create-update-delete-automation
  url: https://artifacts.apis.io/comp-ai/skills/comp-ai-create-update-delete-automation.md
- name: comp-ai-task-management-create-update-delete
  slug: comp-ai-task-management-create-update-delete
  url: https://artifacts.apis.io/comp-ai/skills/comp-ai-task-management-create-update-delete.md
slug: comp-ai
tags:
- Compliance
- Artificial Intelligence
- SOC 2
- ISO 27001
- HIPAA
- GDPR
- Audit Automation
- Security
website: https://www.trycomp.ai/
---
