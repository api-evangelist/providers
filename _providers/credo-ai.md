---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Provider-published Model Context Protocol server ("governance-hub") distributed as the npm package @credoai/governance-hub-mcp and run over stdio via npx. Grounds the Credo AI Claude Code Agent Skills
  name: Credo AI Governance Intelligence Pro MCP Server
  slug: credo-ai-governance-intelligence-pro-mcp-server
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The alerts API from Credo AI — 4 operation(s) for alerts.
  name: Credo AI Alerts API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.AlertController.index
    intent: List policy violation alerts
    question: Which policy violations are showing up in my Credo AI alerts?
  - id: CredoAIWeb.API.V2.AlertController.delete
    intent: Mark an alert as ignored
    question: How do I dismiss an alert I don't want to act on?
  - id: CredoAIWeb.API.V2.AlertController.show
    intent: Get one alert's details
    question: What does a specific alert say about a policy violation?
  - id: CredoAIWeb.API.V2.AlertController.use_case_evidence_alerts
    intent: List alerts for an evidence
    question: Which alerts are attached to a specific piece of evidence?
  - id: CredoAIWeb.API.V2.AlertController.use_case_alerts
    intent: List alerts for a use case
    question: What policy violations have been raised for a whole use case?
  phrasing_ops: 5
  slug: credo-ai-alerts-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The Audit Logs API from Credo AI — 4 operation(s) for audit logs.
  name: Credo AI Audit Logs API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.AuditLogsController.index
    intent: List audit log entries
    question: Who changed what in my Credo AI tenant over a time range?
  - id: CredoAIWeb.API.V2.AuditLogsController.export
    intent: Export audit logs to CSV
    question: Can I download all audit logs as a CSV file?
  - id: CredoAIWeb.API.V2.AuditLogsController.filter_options
    intent: Get valid audit log filter values
    question: Which event names and resource types can I filter audit logs by?
  - id: CredoAIWeb.API.V2.AuditLogsController.show
    intent: Get an audit log entry
    question: What exactly happened in one audit log entry?
  phrasing_ops: 4
  slug: credo-ai-audit-logs-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The comment_threads API from Credo AI — 4 operation(s) for comment_threads.
  name: Credo AI Comment Threads API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.CommentController.delete
    intent: Delete a comment from a comment thread
    question: How do I delete one comment from a comment thread on an entity?
  - id: CredoAIWeb.API.V2.Entity.CommentController.update
    intent: Edit a comment in a comment thread
    question: How do I edit the text of a comment in a comment thread?
  - id: CredoAIWeb.API.V2.UseCase.CommentThreadController.index
    intent: List a use case's comment threads
    question: Which comment threads exist on a use case?
  - id: CredoAIWeb.API.V2.UseCase.CommentThreadController.create
    intent: Create a comment thread on a use case (deprecated)
    question: Can I still create a comment thread on a use case with the older endpoint?
  - id: CredoAIWeb.API.V2.Entity.CommentThreadController.show
    intent: Get a comment thread on an entity
    question: How do I read one comment thread on an entity?
  - id: CredoAIWeb.API.V2.Entity.CommentThreadController.update
    intent: Resolve a comment thread on an entity
    question: How do I mark a comment thread on an entity as resolved?
  - id: CredoAIWeb.API.V2.Entity.CommentThreadController.index
    intent: List comment threads on an entity
    question: Which comment threads exist on an entity?
  - id: CredoAIWeb.API.V2.Entity.CommentThreadController.create
    intent: Start a comment thread on an entity
    question: How do I start a new comment thread on an entity with a first comment?
  phrasing_ops: 14
  slug: credo-ai-comment-threads-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entities API from Credo AI — 1 operation(s) for entities.
  name: Credo AI Entities API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.Report.AttestationRequestController.delete
    intent: Cancel an attestation request on a report
    question: How do I cancel an attestation request I sent for a report?
  - id: CredoAIWeb.API.V2.Entity.Report.AttestationRequestController.update
    intent: Update an attestation request
    question: Can I change the comment on an attestation request?
  - id: CredoAIWeb.API.V2.Entity.RiskClassificationController.update
    intent: Change an entity's risk classification
    question: How do I change the risk classification level of an entity?
  - id: CredoAIWeb.API.V2.Entity.ReportController.delete
    intent: Delete a report and its widgets
    question: How do I delete a report and all of its widgets?
  - id: CredoAIWeb.API.V2.Entity.ReportController.show
    intent: Get a report with its widget data
    question: What does a specific report contain, including its widget data?
  - id: CredoAIWeb.API.V2.Entity.ReportController.update
    intent: Rename or redescribe a report
    question: Can I rename a report or change its description?
  - id: CredoAIWeb.API.V2.Entity.Report.AttestationRequestController.create
    intent: Request an attestation for a report
    question: How do I ask a third party to attest to an adverse impact report?
  - id: CredoAIWeb.API.V2.Entity.ReportController.index
    intent: List an entity's reports
    question: Which reports exist for a given entity?
  phrasing_ops: 18
  slug: credo-ai-entities-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_control_assignments API from Credo AI — 1 operation(s) for entity_control_assignments.
  name: Credo AI Entity Control Assignments API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.ControlsAssignmentController.create
    intent: Assign controls to users or teams
    question: How do I assign several controls to a team on an entity?
  phrasing_ops: 1
  slug: credo-ai-entity-control-assignments-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_controls API from Credo AI — 7 operation(s) for entity_controls.
  name: Credo AI Entity Controls API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.ControlEvidenceController.index
    intent: List evidences for an entity control
    question: What evidence has been submitted for a control on my entity?
  - id: CredoAIWeb.API.V2.Entity.ControlEvidenceController.create
    intent: Add evidence to an entity control
    question: How do I submit evidence for a control on my entity?
  - id: CredoAIWeb.API.V2.Entity.ControlController.create_task
    intent: Create a task for an entity control
    question: Can I create a task for a control on my entity?
  - id: CredoAIWeb.API.V2.Entity.ControlController.index
    intent: List controls on an entity
    question: Which controls are on my entity?
  - id: CredoAIWeb.API.V2.Entity.ControlFileController.index
    intent: List files attached to an entity control
    question: What files are attached to a control on my entity?
  - id: CredoAIWeb.API.V2.Entity.ControlFileController.create
    intent: Attach a file to an entity control
    question: How do I attach a file to a control on my entity?
  - id: CredoAIWeb.API.V2.Entity.ControlController.show
    intent: Get a control on an entity
    question: What are the details of a specific control on my entity?
  - id: CredoAIWeb.API.V2.Entity.ControlController.update
    intent: Update a control on an entity
    question: Can I change the due date of a control on my entity?
  phrasing_ops: 10
  slug: credo-ai-entity-controls-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_evidences API from Credo AI — 1 operation(s) for entity_evidences.
  name: Credo AI Entity Evidences API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.EvidenceController.index
    intent: List active evidences on an entity
    question: Which active evidences are attached to a given entity?
  - id: CredoAIWeb.API.V2.Entity.EvidenceController.delete
    intent: Deactivate an evidence on an entity
    question: How do I remove an evidence from an entity?
  - id: CredoAIWeb.API.V2.Entity.EvidenceController.show
    intent: Get one evidence on an entity
    question: What details are stored on a specific evidence item?
  phrasing_ops: 3
  slug: credo-ai-entity-evidences-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_policy_packs API from Credo AI — 2 operation(s) for entity_policy_packs.
  name: Credo AI Entity Policy Packs API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.PolicyPackController.delete
    intent: Delete a policy pack from an entity
    question: How do I remove a policy pack from an entity?
  - id: CredoAIWeb.API.V2.Entity.PolicyPackController.update
    intent: Update an entity's policy pack
    question: Can I change the due date on a policy pack?
  - id: CredoAIWeb.API.V2.Entity.PolicyPackController.index
    intent: List an entity's policy packs
    question: Which policy packs are attached to an entity?
  - id: CredoAIWeb.API.V2.Entity.PolicyPackController.create
    intent: Create a policy pack for an entity
    question: How do I add a new policy pack to an entity?
  phrasing_ops: 4
  slug: credo-ai-entity-policy-packs-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_risk_scenario_controls API from Credo AI — 3 operation(s) for entity_risk_scenario_controls.
  name: Credo AI Entity Risk Scenario Controls API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioControlController.bulk_delete
    intent: Remove several controls from a risk scenario
    question: How do I unlink multiple controls from a risk scenario at once?
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioControlController.index
    intent: List controls linked to a risk scenario
    question: Which controls are linked to a particular risk scenario?
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioControlController.create
    intent: Link controls to a risk scenario
    question: How do I attach controls to a risk scenario?
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioControlController.delete
    intent: Remove one control from a risk scenario
    question: How do I unlink a single control from a risk scenario?
  phrasing_ops: 4
  slug: credo-ai-entity-risk-scenario-controls-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_risk_scenarios API from Credo AI — 2 operation(s) for entity_risk_scenarios.
  name: Credo AI Entity Risk Scenarios API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioController.delete
    intent: Delete an entity's risk scenario
    question: How do I remove a risk scenario from an entity?
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioController.show
    intent: Get an entity's risk scenario
    question: What is the risk type and details of a specific risk scenario on an entity?
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioController.update
    intent: Update an entity's risk scenario
    question: Can I change the risk type or name of an existing risk scenario?
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioController.index
    intent: List an entity's risk scenarios
    question: Which risk scenarios are on an entity?
  - id: CredoAIWeb.API.V2.Entity.RiskScenarioController.create
    intent: Add a risk scenario to an entity
    question: How do I add a new risk scenario to an entity?
  phrasing_ops: 5
  slug: credo-ai-entity-risk-scenarios-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_section_assignments API from Credo AI — 1 operation(s) for entity_section_assignments.
  name: Credo AI Entity Section Assignments API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Entity.SectionsAssignmentController.create
    intent: Assign questionnaire sections to users or teams
    question: How do I assign several questionnaire sections to a team for an entity?
  phrasing_ops: 1
  slug: credo-ai-entity-section-assignments-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The entity_types API from Credo AI — 1 operation(s) for entity_types.
  name: Credo AI Entity Types API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.EntityTypeController.index
    intent: List entity types
    question: Which entity types are configured for my tenant?
  phrasing_ops: 1
  slug: credo-ai-entity-types-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to custom fields management
  name: Credo AI Fields API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.DomainController.index
    intent: List custom domains
    question: Which custom domains have I created?
  - id: CredoAIWeb.API.V2.DomainController.create
    intent: Create a custom domain
    question: How do I add a new custom domain for my fields?
  - id: CredoAIWeb.API.V2.DomainController.delete
    intent: Delete a custom domain
    question: How do I remove a custom domain I no longer use?
  - id: CredoAIWeb.API.V2.DomainController.update
    intent: Update a custom domain
    question: How do I rename or change an existing custom domain?
  - id: CredoAIWeb.API.V2.DomainController.in_use
    intent: List domains currently in use
    question: Which domains are currently in use?
  - id: CredoAIWeb.API.V2.CustomFieldController.delete
    intent: Delete a custom field
    question: How do I delete a custom field I no longer need?
  - id: CredoAIWeb.API.V2.CustomFieldController.update
    intent: Update a custom field
    question: How do I rename or change an existing custom field?
  - id: CredoAIWeb.API.V2.TenantInfoController.industries
    intent: List industries available to the tenant
    question: Which industries can I choose for my fields?
  phrasing_ops: 12
  slug: credo-ai-fields-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The integrations API from Credo AI — 4 operation(s) for integrations.
  name: Credo AI Integrations API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.IntegrationController.index
    intent: List integrations
    question: Which integrations are connected to my Credo AI account?
  - id: CredoAIWeb.API.V2.IntegrationController.create
    intent: Create an integration
    question: How do I connect a new external integration?
  - id: CredoAIWeb.API.V2.IntegrationController.delete
    intent: Delete an integration
    question: How do I disconnect an integration?
  - id: CredoAIWeb.API.V2.IntegrationController.show
    intent: Get an integration
    question: What are the details of one integration?
  - id: CredoAIWeb.API.V2.IntegrationController.update
    intent: Update an integration
    question: Can I change the attributes of an existing integration?
  - id: CredoAIWeb.API.V2.IntegrationController.refresh_data
    intent: Sync an integration's data
    question: How do I force a data sync from an external integration source?
  - id: CredoAIWeb.API.V2.IntegrationController.rotate_token
    intent: Rotate an integration's token
    question: How do I rotate the API token for an integration?
  phrasing_ops: 7
  slug: credo-ai-integrations-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to models and model versions
  name: Credo AI Models API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Model.FileController.index
    intent: List a model's files
    question: Which files are attached to a model?
  - id: CredoAIWeb.API.V2.Model.FileController.create
    intent: Upload a file to a model
    question: How do I attach a file to a model?
  - id: CredoAIWeb.API.V2.Model.QuestionnaireController.delete
    intent: Delete a model questionnaire
    question: How do I remove a questionnaire from a model?
  - id: CredoAIWeb.API.V2.Model.QuestionnaireController.update
    intent: Update a model questionnaire
    question: Can I change the version of a model questionnaire?
  - id: CredoAIWeb.API.V2.Model.CustomFieldController.index
    intent: List a model's custom fields
    question: What custom fields does a model have?
  - id: CredoAIWeb.API.V2.Model.VersionController.delete
    intent: Delete a model version
    question: How do I delete a model version?
  - id: CredoAIWeb.API.V2.Model.VersionController.show
    intent: Get a model version
    question: What are the details of one model version?
  - id: CredoAIWeb.API.V2.Model.VersionController.update
    intent: Update a model version
    question: Can I edit the attributes of a model version?
  phrasing_ops: 24
  slug: credo-ai-models-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Utility endpoints including tenant information and evidence types
  name: Credo AI Other API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.EvidenceTypeController.evidence_types
    intent: List evidence types
    question: What evidence types does Credo AI support?
  - id: CredoAIWeb.API.V2.TenantInfoController.show
    intent: Get my tenant's info
    question: What display name and logo does my tenant have?
  - id: CredoAIWeb.API.V2.TenantInfoController.update
    intent: Update my tenant info
    question: How do I change my tenant's display name?
  phrasing_ops: 3
  slug: credo-ai-other-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Endpoints for policy controls management
  name: Credo AI Policy Controls API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.PolicyControl.VersionController.index
    intent: List versions of a policy control base
    question: What versions exist for a given policy control base?
  - id: CredoAIWeb.API.V2.PolicyControl.VersionController.create
    intent: Create a version of a policy control base
    question: How do I add a new version to an existing policy control base?
  - id: CredoAIWeb.API.V2.PolicyControlController.index
    intent: List policy controls
    question: Which policy controls are in place for a risk type?
  - id: CredoAIWeb.API.V2.PolicyControl.VersionController.delete
    intent: Delete a policy control version
    question: How do I remove an old version of a policy control?
  - id: CredoAIWeb.API.V2.PolicyControl.VersionController.show
    intent: Get a policy control version
    question: What are the details of one version of a policy control?
  - id: CredoAIWeb.API.V2.PolicyControl.VersionController.update
    intent: Update a policy control version
    question: Can I edit the attributes of an existing policy control version?
  - id: CredoAIWeb.API.V2.PolicyControlController.show
    intent: Get a policy control
    question: What is the current state of a policy control?
  - id: CredoAIWeb.API.V2.PolicyControl.BaseController.index
    intent: List policy control bases
    question: Which policy control bases are available?
  phrasing_ops: 11
  slug: credo-ai-policy-controls-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Endpoints for policy packs management
  name: Credo AI Policy Packs API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.PolicyPackController.duplicate
    intent: Duplicate an out-of-the-box policy pack
    question: How do I make a custom copy of an out-of-the-box policy pack?
  - id: CredoAIWeb.API.V2.PolicyPackController.index
    intent: List out-of-the-box policy packs
    question: Which out-of-the-box policy packs are available?
  - id: CredoAIWeb.API.V2.PolicyPack.BaseController.index
    intent: List custom policy pack bases
    question: What custom policy pack bases have I created?
  - id: CredoAIWeb.API.V2.PolicyPack.BaseController.create
    intent: Create a custom policy pack base
    question: How do I create a custom policy pack base?
  - id: CredoAIWeb.API.V2.PolicyPack.BaseController.delete
    intent: Delete a custom policy pack base
    question: How do I delete a custom policy pack base?
  - id: CredoAIWeb.API.V2.PolicyPack.BaseController.show
    intent: Get a custom policy pack base
    question: What are the details of one custom policy pack base?
  - id: CredoAIWeb.API.V2.PolicyPack.BaseController.update
    intent: Update a custom policy pack base
    question: How do I change the attributes of a custom policy pack base?
  - id: CredoAIWeb.API.V2.PolicyPack.VersionController.index
    intent: List versions of a custom policy pack base
    question: What versions exist for a custom policy pack base?
  phrasing_ops: 13
  slug: credo-ai-policy-packs-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to questionnaires and their versions
  name: Credo AI Questionnaires API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.QuestionnaireController.duplicate
    intent: Duplicate a questionnaire
    question: How do I make a copy of a questionnaire with a new version number?
  - id: CredoAIWeb.API.V2.QuestionnaireController.show
    intent: Get a published questionnaire
    question: How do I fetch the latest published version of a questionnaire?
  - id: CredoAIWeb.API.V2.Questionnaire.VersionController.delete
    intent: Delete a questionnaire version
    question: How do I delete an old version of a questionnaire?
  - id: CredoAIWeb.API.V2.Questionnaire.VersionController.show
    intent: Get a questionnaire version
    question: What questions were in a particular questionnaire version?
  - id: CredoAIWeb.API.V2.Questionnaire.VersionController.update
    intent: Update a questionnaire version
    question: How do I edit the details of a questionnaire version?
  - id: CredoAIWeb.API.V2.Questionnaire.BaseController.delete
    intent: Delete a questionnaire base
    question: How do I delete a questionnaire base from the system?
  - id: CredoAIWeb.API.V2.Questionnaire.BaseController.show
    intent: Get a questionnaire base
    question: What does a questionnaire base look like?
  - id: CredoAIWeb.API.V2.Questionnaire.BaseController.update
    intent: Update a questionnaire base
    question: How do I change the attributes of a questionnaire base?
  phrasing_ops: 13
  slug: credo-ai-questionnaires-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Endpoints for management of risk classifications, risk types, and risk scenarios
  name: Credo AI Risks API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.RiskTypeController.delete
    intent: Delete a risk type
    question: How do I remove a risk type I no longer use?
  - id: CredoAIWeb.API.V2.RiskClassificationController.index
    intent: List custom risk classifications
    question: What custom risk classifications have I defined?
  - id: CredoAIWeb.API.V2.RiskClassificationController.update
    intent: Update custom risk classifications
    question: How do I change the custom risk classifications I already have?
  - id: CredoAIWeb.API.V2.RiskScenarioController.index
    intent: List risk scenarios
    question: Which risk scenarios are available for a given risk type?
  - id: CredoAIWeb.API.V2.RiskTypeController.update
    intent: Update a risk type
    question: How do I change the attributes of an existing risk type?
  - id: CredoAIWeb.API.V2.CustomRiskScenarioController.delete
    intent: Delete a custom risk scenario
    question: How do I delete a custom risk scenario I created?
  - id: CredoAIWeb.API.V2.CustomRiskScenarioController.update
    intent: Update a custom risk scenario
    question: How do I edit a custom risk scenario I already created?
  - id: CredoAIWeb.API.V2.RiskScenarioController.show
    intent: Get a risk scenario
    question: What does a specific risk scenario describe?
  phrasing_ops: 12
  slug: credo-ai-risks-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The Shadow AI API from Credo AI — 6 operation(s) for shadow ai.
  name: Credo AI Shadow AI API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.index
    intent: List AI events
    question: Which AI events were recorded in my system?
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.create
    intent: Record an AI event
    question: How do I log a new AI event?
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.create_bulk
    intent: Record many AI events at once
    question: Can I bulk record a batch of AI events?
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.delete
    intent: Delete an AI event
    question: How do I delete an AI event I recorded by mistake?
  - id: CredoAIWeb.API.V2.ShadowAI.AIToolController.index
    intent: List AI tools
    question: What AI tools are available in my system?
  - id: CredoAIWeb.API.V2.ShadowAI.AIToolController.register
    intent: Register an AI tool with a use case
    question: How do I associate an AI tool with a use case?
  - id: CredoAIWeb.API.V2.ShadowAI.AIToolController.unregister
    intent: Unregister an AI tool from a use case
    question: How do I detach an AI tool from its use case?
  phrasing_ops: 7
  slug: credo-ai-shadow-ai-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The sources API from Credo AI — 3 operation(s) for sources.
  name: Credo AI Sources API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.SourceController.index
    intent: List data sources
    question: Which data sources are available in Credo AI?
  - id: CredoAIWeb.API.V2.SourceController.create
    intent: Create a data source
    question: How do I add a new data source to the system?
  - id: CredoAIWeb.API.V2.SourceController.in_use
    intent: List sources currently in use
    question: Which data sources are currently used by models?
  - id: CredoAIWeb.API.V2.SourceController.update
    intent: Update a data source
    question: How do I rename or change an existing data source?
  phrasing_ops: 4
  slug: credo-ai-sources-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to task management
  name: Credo AI Tasks API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.TaskController.index
    intent: List tasks
    question: What tasks are in progress across my use cases?
  - id: CredoAIWeb.API.V2.TaskController.delete
    intent: Delete a task
    question: How do I delete one task?
  - id: CredoAIWeb.API.V2.TaskController.show
    intent: Get a task
    question: How do I see the details of one task?
  - id: CredoAIWeb.API.V2.TaskController.update
    intent: Update a task
    question: Can I change the details of an existing task?
  - id: CredoAIWeb.API.V2.TaskController.bulk_delete
    intent: Delete several tasks at once
    question: Can I delete multiple tasks in one request?
  - id: CredoAIWeb.API.V2.UseCase.Questionnaire.SectionController.create_task
    intent: Create a task in a questionnaire section
    question: How do I add a task to a questionnaire section of a use case?
  - id: CredoAIWeb.API.V2.UseCase.ReviewController.create_task
    intent: Create a task on a use case review
    question: How do I create a task for a use case review?
  phrasing_ops: 7
  slug: credo-ai-tasks-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to team management and memberships
  name: Credo AI Teams API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.TeamController.remove_members
    intent: Remove users from a team
    question: How do I take users off a team?
  - id: CredoAIWeb.API.V2.TeamController.upsert_members
    intent: Add or update team members
    question: How do I add new members to a team?
  - id: CredoAIWeb.API.V2.TeamController.index
    intent: List teams
    question: Which teams exist in Credo AI?
  - id: CredoAIWeb.API.V2.TeamController.create
    intent: Create a team
    question: How do I create a new team?
  - id: CredoAIWeb.API.V2.TeamController.delete
    intent: Delete a team
    question: How do I remove a team?
  - id: CredoAIWeb.API.V2.TeamController.show
    intent: Get a team
    question: What are the details of a specific team?
  - id: CredoAIWeb.API.V2.TeamController.update
    intent: Update a team
    question: How do I rename an existing team?
  phrasing_ops: 7
  slug: credo-ai-teams-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Endpoints for managing triggers and actions
  name: Credo AI Triggers And Actions API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.TriggerController.affected_use_cases
    intent: Count use cases a trigger affects
    question: Which use cases would be impacted if I changed or deleted this trigger?
  - id: CredoAIWeb.API.V2.TriggerActionController.affected_use_cases
    intent: Count use cases a trigger action affects
    question: What use cases would change if I edited or removed this trigger action?
  - id: CredoAIWeb.API.V2.TriggerController.delete
    intent: Delete a trigger
    question: How do I delete a trigger?
  - id: CredoAIWeb.API.V2.TriggerController.show
    intent: Get a trigger's details
    question: What are the details of a specific trigger?
  - id: CredoAIWeb.API.V2.TriggerController.update
    intent: Update a trigger
    question: Can I rename or edit an existing trigger?
  - id: CredoAIWeb.API.V2.TriggerController.index
    intent: List all triggers
    question: Which triggers are available in the system?
  - id: CredoAIWeb.API.V2.TriggerController.create
    intent: Create a trigger
    question: How do I create a new trigger?
  - id: CredoAIWeb.API.V2.TriggerActionController.delete
    intent: Delete a trigger action
    question: How do I delete a trigger action?
  phrasing_ops: 12
  slug: credo-ai-triggers-and-actions-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to controls for a specific use case
  name: Credo AI Use Case Controls API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.ControlFileController.delete
    intent: Delete a questionnaire control file
    question: How do I remove a supplementary file from a questionnaire control?
  - id: CredoAIWeb.API.V2.UseCase.ControlController.create_task
    intent: Create a task for a use case control
    question: How do I create a task for a specific control in a use case?
  - id: CredoAIWeb.API.V2.UseCase.RiskControlLinkController.delete
    intent: Delete a risk control link
    question: How do I unlink a risk control link from a use case?
  - id: CredoAIWeb.API.V2.UseCase.ControlEvidenceController.index
    intent: List evidence for a use case control
    question: What evidence has been submitted for a questionnaire control?
  - id: CredoAIWeb.API.V2.UseCase.ControlEvidenceController.create
    intent: Add evidence to a use case control
    question: How do I submit evidence for a questionnaire control?
  - id: CredoAIWeb.API.V2.UseCase.ControlFileController.index
    intent: List files for a questionnaire control
    question: What supplementary files are attached to a questionnaire control?
  - id: CredoAIWeb.API.V2.UseCase.ControlFileController.create
    intent: Add a file to a questionnaire control
    question: How do I attach a supplementary file to a questionnaire control?
  - id: CredoAIWeb.API.V2.UseCase.ControlController.cookbook
    intent: Get a control's cookbook
    question: Where can I read the cookbook for a questionnaire control?
  phrasing_ops: 14
  slug: credo-ai-use-case-controls-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to use case custom fields
  name: Credo AI Use Case Custom Fields API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.CustomFieldController.delete
    intent: Delete a custom field from a use case
    question: How do I remove a custom field from a use case?
  - id: CredoAIWeb.API.V2.UseCase.CustomFieldController.update
    intent: Update a custom field value (deprecated)
    question: How do I change the value of a custom field on a use case?
  - id: CredoAIWeb.API.V2.UseCase.CustomFieldController.index
    intent: List custom fields on a use case
    question: What custom fields are attached to a use case?
  - id: CredoAIWeb.API.V2.UseCase.CustomFieldController.update_one
    intent: Patch custom field values on a use case
    question: Can I patch the custom field values on a use case without recreating the fields?
  - id: CredoAIWeb.API.V2.UseCase.CustomFieldController.create
    intent: Create a custom field on a use case
    question: How do I add a custom field to a use case?
  phrasing_ops: 5
  slug: credo-ai-use-case-custom-fields-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to policy packs for a specific use case
  name: Credo AI Use Case Policy Packs API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.AuditLogController.index
    intent: List a use case's policy pack audit logs
    question: What audit log entries exist for a use case's policy pack?
  - id: CredoAIWeb.API.V2.UseCase.PolicyPackController.index
    intent: List a use case's policy packs
    question: Which policy packs are attached to a use case?
  - id: CredoAIWeb.API.V2.UseCase.PolicyPackController.create
    intent: Create a policy pack for a use case
    question: How do I add a new policy pack to a use case?
  - id: CredoAIWeb.API.V2.UseCase.PolicyPackController.delete
    intent: Delete a policy pack from a use case
    question: Can I remove a policy pack from a use case?
  - id: CredoAIWeb.API.V2.UseCase.PolicyPackController.update
    intent: Update a policy pack on a use case
    question: Can I change the due date of a policy pack?
  phrasing_ops: 5
  slug: credo-ai-use-case-policy-packs-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to questionnaires, questionnaire sections, and questionnaire evidence for a specific use case
  name: Credo AI Use Case Questionnaires API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.Questionnaire.SectionFileController.index
    intent: List files attached to a questionnaire section
    question: What supplementary files are attached to a section of a use case questionnaire?
  - id: CredoAIWeb.API.V2.UseCase.Questionnaire.SectionFileController.create
    intent: Attach a file to a questionnaire section
    question: How do I upload a supplementary file to a questionnaire section?
  - id: CredoAIWeb.API.V2.UseCase.QuestionnaireController.index
    intent: List a use case's questionnaires
    question: Which questionnaires are attached to a use case?
  - id: CredoAIWeb.API.V2.UseCase.QuestionnaireController.create
    intent: Add a questionnaire to a use case
    question: How do I attach a new questionnaire to a use case?
  - id: CredoAIWeb.API.V2.UseCase.Questionnaire.SectionController.index
    intent: List a use case's questionnaire sections
    question: What sections make up a use case questionnaire?
  - id: CredoAIWeb.API.V2.UseCase.Questionnaire.SectionFileController.delete
    intent: Delete a file from a questionnaire section
    question: How do I remove a supplementary file from a questionnaire section?
  - id: CredoAIWeb.API.V2.UseCase.Questionnaire.SectionController.create_task
    intent: Create a task on a questionnaire section
    question: How do I assign a task to a questionnaire section?
  - id: CredoAIWeb.API.V2.UseCase.Questionnaire.SectionEvidenceController.index
    intent: List evidence entries for a questionnaire section
    question: What evidence has been entered for a questionnaire section?
  phrasing_ops: 12
  slug: credo-ai-use-case-questionnaires-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to reports for a specific use case, including creation, retrieval, and management of attestation requests
  name: Credo AI Use Case Reports API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.Report.AttestationRequestController.delete
    intent: Cancel an attestation request on a report
    question: How do I cancel an attestation request I sent for a use case report?
  - id: CredoAIWeb.API.V2.UseCase.ReportController.delete
    intent: Delete a report and its widgets
    question: How do I delete a report and its widgets from a use case?
  - id: CredoAIWeb.API.V2.UseCase.ReportController.show
    intent: Get a report's details and widgets
    question: What is in a specific report on a use case, including its widget data?
  - id: CredoAIWeb.API.V2.UseCase.ReportController.update
    intent: Rename or redescribe a report
    question: Can I change the name or description of a report?
  - id: CredoAIWeb.API.V2.UseCase.Report.AttestationRequestController.create
    intent: Request attestation for a report
    question: How do I ask someone to attest to a use case report?
  - id: CredoAIWeb.API.V2.UseCase.ReportController.show_snapshot
    intent: Get a report's snapshot data
    question: Can I fetch the snapshot data for a report?
  - id: CredoAIWeb.API.V2.UseCase.ReportController.index
    intent: List a use case's reports
    question: Which reports exist for a use case?
  - id: CredoAIWeb.API.V2.UseCase.ReportController.create
    intent: Create a use case report
    question: How do I create a new report for a use case?
  phrasing_ops: 8
  slug: credo-ai-use-case-reports-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to use case reviews, review actions, tasks and attestations
  name: Credo AI Use Case Reviews API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.Review.ActionController.index
    intent: List actions on a use case review
    question: What actions have been taken on a use case review?
  - id: CredoAIWeb.API.V2.UseCase.Review.ActionController.create
    intent: Add an action to a use case review
    question: How do I approve, change-request or reject a use case review?
  - id: CredoAIWeb.API.V2.UseCase.ReviewController.show_snapshot
    intent: Get a review's snapshot
    question: What did a use case review look like at a point in time?
  - id: CredoAIWeb.API.V2.UseCase.ReviewController.delete
    intent: Delete a use case review
    question: How do I delete a use case review?
  - id: CredoAIWeb.API.V2.UseCase.ReviewController.show
    intent: Get a use case review
    question: What are the details of a use case review?
  - id: CredoAIWeb.API.V2.UseCase.ReviewController.update
    intent: Update a use case review
    question: Can I update the details of a use case review?
  - id: CredoAIWeb.API.V2.UseCase.ReviewController.index
    intent: List reviews for a use case
    question: Which reviews exist for a given use case?
  - id: CredoAIWeb.API.V2.UseCase.ReviewController.create
    intent: Create a review for a use case
    question: How do I start a review on a use case?
  phrasing_ops: 12
  slug: credo-ai-use-case-reviews-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to risk scenarios for a specific use case
  name: Credo AI Use Case Risk Scenarios API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.RiskScenarioController.delete
    intent: Delete a use case risk scenario
    question: Can I remove a risk scenario from a use case?
  - id: CredoAIWeb.API.V2.UseCase.RiskScenarioController.show
    intent: Get a use case risk scenario
    question: What does a particular risk scenario on a use case cover?
  - id: CredoAIWeb.API.V2.UseCase.RiskScenarioController.update
    intent: Update a use case risk scenario
    question: Can I change the name or risk type of an existing risk scenario?
  - id: CredoAIWeb.API.V2.UseCase.RiskScenarioController.index
    intent: List a use case's risk scenarios
    question: Which risk scenarios are on a given use case?
  - id: CredoAIWeb.API.V2.UseCase.RiskScenarioController.create
    intent: Add a risk scenario to a use case
    question: How do I add a new risk scenario to a use case?
  phrasing_ops: 5
  slug: credo-ai-use-case-risk-scenarios-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The use_case_scheduled_reviews API from Credo AI — 2 operation(s) for use_case_scheduled_reviews.
  name: Credo AI Use Case Scheduled Reviews API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.ScheduledReviewController.index
    intent: List scheduled reviews for a use case
    question: What scheduled reviews are set up on a use case?
  - id: CredoAIWeb.API.V2.UseCase.ScheduledReviewController.create
    intent: Schedule a review on a use case
    question: How do I schedule a review on a use case?
  - id: CredoAIWeb.API.V2.UseCase.ScheduledReviewController.delete
    intent: Delete a scheduled review on a use case
    question: How do I remove a scheduled review from a use case?
  - id: CredoAIWeb.API.V2.UseCase.ScheduledReviewController.show
    intent: Get a scheduled review on a use case
    question: When does a scheduled review on a use case happen?
  - id: CredoAIWeb.API.V2.UseCase.ScheduledReviewController.update
    intent: Update a scheduled review on a use case
    question: Can I reschedule a review on a use case?
  phrasing_ops: 5
  slug: credo-ai-use-case-scheduled-reviews-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to use cases
  name: Credo AI Use Cases API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.StakeholderController.delete
    intent: Remove a stakeholder from a use case
    question: How do I take a stakeholder off a use case?
  - id: CredoAIWeb.API.V2.UseCase.StakeholderController.update
    intent: Change a stakeholder's role
    question: Can I change a stakeholder's role on a use case?
  - id: CredoAIWeb.API.V2.UseCase.EvidenceController.delete
    intent: Deactivate an evidence item
    question: How do I deactivate an evidence item?
  - id: CredoAIWeb.API.V2.UseCase.EvidenceController.show
    intent: Get one evidence item
    question: What does a specific evidence item say?
  - id: CredoAIWeb.API.V2.UseCase.StakeholderController.index
    intent: List stakeholders on a use case
    question: Who are the stakeholders on a use case?
  - id: CredoAIWeb.API.V2.UseCase.StakeholderController.create
    intent: Add a stakeholder to a use case
    question: How do I add a stakeholder to a use case?
  - id: CredoAIWeb.API.V2.UseCaseController.delete
    intent: Delete a use case
    question: How do I delete a use case?
  - id: CredoAIWeb.API.V2.UseCaseController.show
    intent: Get a use case
    question: What are the details of a use case?
  phrasing_ops: 19
  slug: credo-ai-use-cases-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Endpoints related to user preferences and settings
  name: Credo AI User API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.MeController.recently_visited_entities
    intent: List entities I recently visited
    question: Which entities of any type have I opened most recently?
  - id: CredoAIWeb.API.V2.MeController.record_recent_entity
    intent: Record an entity I opened
    question: How do I add an entity to my recently visited list?
  - id: CredoAIWeb.API.V2.MeController.recently_visited_use_cases
    intent: List recently interacted use cases (deprecated)
    question: Which use cases have I interacted with recently?
  - id: CredoAIWeb.API.V2.UserController.update_my_noti_setting
    intent: Update my notification preferences
    question: How do I change my notification settings?
  - id: CredoAIWeb.API.V2.UserController.show_my_setting
    intent: Show my user settings
    question: What are my current user settings?
  - id: CredoAIWeb.API.V2.MeController.show
    intent: Show my user profile
    question: What profile details are stored for me?
  - id: CredoAIWeb.API.V2.UserController.update_me
    intent: Update my user profile
    question: How do I change my name or email?
  - id: CredoAIWeb.API.V2.MeController.set_favorite_use_cases
    intent: Set favorite use cases (deprecated)
    question: How do I set my favorite use cases?
  phrasing_ops: 14
  slug: credo-ai-user-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Endpoints for user management, roles, and profiles
  name: Credo AI Users API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UserController.show
    intent: Get a user's details
    question: How do I look up one user's profile by ID?
  - id: CredoAIWeb.API.V2.UserController.update
    intent: Update a user's details
    question: How do I change an existing user's information?
  - id: CredoAIWeb.API.V2.UserController.index
    intent: List users
    question: Who are the users in the system?
  - id: CredoAIWeb.API.V2.UserController.create
    intent: Create a vendor user
    question: How do I add a new vendor user?
  phrasing_ops: 4
  slug: credo-ai-users-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: Operations related to vendors and their questionnaires
  name: Credo AI Vendors API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.Vendor.FileController.index
    intent: List a vendor's files
    question: Which files are attached to a vendor?
  - id: CredoAIWeb.API.V2.Vendor.FileController.create
    intent: Upload a file to a vendor
    question: How do I upload a new file to a vendor?
  - id: CredoAIWeb.API.V2.VendorController.index
    intent: List vendors
    question: Who are all the vendors in the system?
  - id: CredoAIWeb.API.V2.VendorController.create
    intent: Create a vendor
    question: How do I add a new vendor?
  - id: CredoAIWeb.API.V2.VendorController.delete
    intent: Delete a vendor
    question: How do I remove a vendor from the system?
  - id: CredoAIWeb.API.V2.VendorController.show
    intent: Get a vendor's details
    question: What are the details of one vendor?
  - id: CredoAIWeb.API.V2.VendorController.update
    intent: Update a vendor
    question: How do I change a vendor's details?
  - id: CredoAIWeb.API.V2.Vendor.QuestionnaireController.delete
    intent: Remove a vendor questionnaire
    question: How do I delete a questionnaire from a vendor?
  phrasing_ops: 20
  slug: credo-ai-vendors-api
- baseURL: https://api.credo.ai/api/v2/{tenant}
  baseurl_source: declared
  description: The workflow_stages API from Credo AI — 2 operation(s) for workflow_stages.
  name: Credo AI Workflow Stages API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.WorkflowStageController.index
    intent: List workflow stages
    question: What workflow stages exist in my Credo AI workflow?
  - id: CredoAIWeb.API.V2.WorkflowStageController.create
    intent: Create a workflow stage
    question: How do I add a new stage to a workflow?
  - id: CredoAIWeb.API.V2.WorkflowStageController.delete
    intent: Delete a workflow stage
    question: How do I remove a stage from a workflow?
  - id: CredoAIWeb.API.V2.WorkflowStageController.show
    intent: Get a workflow stage
    question: What are the details of one workflow stage?
  - id: CredoAIWeb.API.V2.WorkflowStageController.update
    intent: Update a workflow stage
    question: Can I rename or edit an existing workflow stage?
  phrasing_ops: 5
  slug: credo-ai-workflow-stages-api
- baseURL: npx -y @credoai/governance-hub-mcp
  baseurl_source: declared
  description: The relationship_types API from Credo AI — 2 operation(s) for relationship_types.
  name: Credo AI Relationship Types API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.RelationshipTypeController.show
    intent: Get an entity relationship type
    question: What does a specific entity relationship type define?
  - id: CredoAIWeb.API.V2.RelationshipTypeController.index
    intent: List entity relationship types
    question: Which entity relationship types exist in my tenant?
  phrasing_ops: 2
  slug: credo-ai-relationship-types-api
- baseURL: npx -y @credoai/governance-hub-mcp
  baseurl_source: declared
  description: The use_case API from Credo AI, for use_case.
  name: Credo AI Use Case API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.UseCase.ModelController.update_model_link
    intent: Update a model version linked to a use case
    question: How do I point a use case at a different model version?
  phrasing_ops: 1
  slug: credo-ai-use-case-api
- baseURL: npx -y @credoai/governance-hub-mcp
  baseurl_source: declared
  description: The Audit Logs API from Credo AI, for audit logs.
  name: Credo AI Audit Logs API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.AuditLogsController.index
    intent: List audit logs
    question: Who changed what in my Credo AI tenant and when?
  - id: CredoAIWeb.API.V2.AuditLogsController.export
    intent: Export audit logs to CSV
    question: Can I download all audit logs as a CSV file?
  - id: CredoAIWeb.API.V2.AuditLogsController.filter_options
    intent: Get valid audit log filter values
    question: Which event names and resource types can I filter audit logs by?
  - id: CredoAIWeb.API.V2.AuditLogsController.show
    intent: Get an audit log entry
    question: What exactly happened in a specific audit log entry?
  phrasing_ops: 4
  slug: credoai-audit-logs-api
- baseURL: npx -y @credoai/governance-hub-mcp
  baseurl_source: declared
  description: The Shadow AI API from Credo AI, for shadow ai.
  name: Credo AI Shadow AI API
  phrasing_intents:
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.index
    intent: List AI events
    question: Which AI events happened in my system?
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.create
    intent: Record an AI event for shadowing
    question: How do I capture an AI model's predictions for shadowing?
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.create_bulk
    intent: Record many AI events at once
    question: Can I bulk import a list of AI events?
  - id: CredoAIWeb.API.V2.ShadowAI.AIEventController.delete
    intent: Delete an AI event
    question: How do I remove an AI event I logged by mistake?
  - id: CredoAIWeb.API.V2.ShadowAI.AIToolController.index
    intent: List AI tools
    question: What AI tools are available in my system?
  - id: CredoAIWeb.API.V2.ShadowAI.AIToolController.register
    intent: Register an AI tool with a use case
    question: How do I associate an AI tool with a use case?
  - id: CredoAIWeb.API.V2.ShadowAI.AIToolController.unregister
    intent: Unregister an AI tool from a use case
    question: How do I stop tracking an AI tool under a use case?
  phrasing_ops: 7
  slug: credoai-shadow-ai-api
artifact_total: 131
collections:
- collection_type: open
  name: Credo AI API
  slug: open-credo-ai-audit-logs-shadow-ai
- collection_type: open
  name: Credo AI server API
  slug: open-credo-ai-governance-platform-swagger
common:
- group: other
  href: https://artifacts.apis.io/credo-ai/capabilities/credo-ai-capability-edges.yml
  title: Credo AI Business Capability Map
  type: CapabilityMap
  url: capabilities/credo-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/credo-ai/overlays/credo-ai-governance-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/credo-ai-governance-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/credo-ai/overlays/credo-ai-audit-logs-shadow-ai-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/credo-ai-audit-logs-shadow-ai-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/credo-ai/security/credo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.credo.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sdk.credo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sdk.credo.ai/docs/intro/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sdk.credo.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sdk.credo.ai/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.credo.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.credo.ai/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/credo-ai
- group: start
  title: ''
  type: SignUp
  url: https://www.credo.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://app.credo.ai/
- group: commercial
  href: https://artifacts.apis.io/credo-ai/plans/credo-ai-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/credo-ai-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.credo.ai/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.credo.ai/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.credo.ai/legal/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/credo-ai/security/credo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/credo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/credo-ai/security/credo-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/credo-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/credo-ai/conformance/credo-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/credo-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/credo-ai/conformance/credo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credo-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/credo-ai/packages/credo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/credo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/credo-ai/packages/credo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/credo-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/credo-ai/llms/credo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/credo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/credo-ai/lifecycle/credo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/credo-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/credo-ai/plans/credo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/credo-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/credo-ai/rate-limits/credo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/credo-ai-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.credo.ai/blog/write-extend-export
- group: commercial
  href: https://artifacts.apis.io/credo-ai/terms/credo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/credo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/credo-ai/privacy/credo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credo-ai/compliance/credo-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/credo-ai-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/credo-ai/data-license/credo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/credo-ai-data-license.yml
created: '2026-08-11'
description: Credo AI is an enterprise AI governance, risk, and compliance platform used to discover, register, risk-classify, and continuously govern every AI model, application, agent, and third-party AI vendor an organization runs. The platform pairs an AI Registry (use cases, models, vendors, agents, shadow-AI discovery) with a policy engine that turns regulatory frameworks — the EU AI Act, NIST AI RMF, ISO/IEC 42001, NYC Local Law 144, Colorado SB21-169, OMB M-25 — into machine-enforced policy packs, controls, questionnaires, risk scenarios, and audit-ready evidence artifacts. Programmatic access is delivered through a multi-tenant JSON:API REST surface at api.credo.ai (300 operations across use cases, models, vendors, questionnaires, policy packs, policy controls, risks, tasks, teams, users, triggers, and Shadow AI), a first-party Python SDK (pycredoai) and TypeScript SDK (@credo-ai/sdk), and a published Claude Code plugin marketplace of eleven AI-governance Agent Skills backed by
  a gated Governance Intelligence Pro MCP server.
finops:
- has_sources: true
  method: derived
  name: Credo AI Finops
  primary_unit: ''
  service_category: ''
  slug: credo-ai-finops
  template: true
image: https://cdn.prod.website-files.com/649d808ba8385965c74d94df/6a27d15ec3da571348386f01_OPENGRAPGH-light.png
json_schemas:
- name: AlertResponse
  property_count: 2
  slug: credo-ai-alert-response
- name: AlertsResponse
  property_count: 1
  slug: credo-ai-alerts-response
- name: Audit Log Filter Options Response
  property_count: 2
  slug: credo-ai-audit-log-filter-options-response
- name: Audit Log Response
  property_count: 1
  slug: credo-ai-audit-log-response
- name: Audit Logs Response
  property_count: 2
  slug: credo-ai-audit-logs-response
- name: CommentThreadCreateRequest
  property_count: 1
  slug: credo-ai-comment-thread-create-request
- name: CommentThreadsResponse
  property_count: 2
  slug: credo-ai-comment-threads-response
- name: CustomFieldCreateRequest
  property_count: 1
  slug: credo-ai-custom-field-create-request
- name: CustomFieldResponse
  property_count: 2
  slug: credo-ai-custom-field-response
- name: CustomFieldUpdateRequest
  property_count: 1
  slug: credo-ai-custom-field-update-request
- name: DomainCreateRequest
  property_count: 1
  slug: credo-ai-domain-create-request
- name: DomainResponse
  property_count: 2
  slug: credo-ai-domain-response
- name: EntityControlCookbookResponse
  property_count: 2
  slug: credo-ai-entity-control-cookbook-response
- name: EntityControlEvidenceCreateRequest
  property_count: 1
  slug: credo-ai-entity-control-evidence-create-request
- name: EntityControlFileCreateRequest
  property_count: 1
  slug: credo-ai-entity-control-file-create-request
- name: EntityControlFilesResponse
  property_count: 2
  slug: credo-ai-entity-control-files-response
- name: EntityControlTaskCreateRequest
  property_count: 1
  slug: credo-ai-entity-control-task-create-request
- name: EntityControlUpdateRequest
  property_count: 1
  slug: credo-ai-entity-control-update-request
- name: EntityControlsAssignmentRequest
  property_count: 2
  slug: credo-ai-entity-controls-assignment-request
- name: EntityFileCreateRequest
  property_count: 1
  slug: credo-ai-entity-file-create-request
- name: EntityFilesResponse
  property_count: 2
  slug: credo-ai-entity-files-response
- name: EntityPolicyPackCreateRequest
  property_count: 1
  slug: credo-ai-entity-policy-pack-create-request
- name: EntityPolicyPackResponse
  property_count: 2
  slug: credo-ai-entity-policy-pack-response
- name: EntityPolicyPackUpdateRequest
  property_count: 1
  slug: credo-ai-entity-policy-pack-update-request
- name: EntityPolicyPacksResponse
  property_count: 1
  slug: credo-ai-entity-policy-packs-response
- name: EntityReportAttestationRequestResponse
  property_count: 2
  slug: credo-ai-entity-report-attestation-request-response
- name: EntityReportCreateRequest
  property_count: 1
  slug: credo-ai-entity-report-create-request
- name: EntityRiskClassificationResponse
  property_count: 2
  slug: credo-ai-entity-risk-classification-response
- name: EntityRiskScenarioControlsResponse
  property_count: 1
  slug: credo-ai-entity-risk-scenario-controls-response
- name: EntityRiskScenarioCreateRequest
  property_count: 1
  slug: credo-ai-entity-risk-scenario-create-request
- name: EntityRiskScenarioResponse
  property_count: 2
  slug: credo-ai-entity-risk-scenario-response
- name: EntityRiskScenarioUpdateRequest
  property_count: 1
  slug: credo-ai-entity-risk-scenario-update-request
- name: EntityRiskScenariosResponse
  property_count: 1
  slug: credo-ai-entity-risk-scenarios-response
- name: EntitySectionsAssignmentRequest
  property_count: 2
  slug: credo-ai-entity-sections-assignment-request
- name: EntityTypesResponse
  property_count: 2
  slug: credo-ai-entity-types-response
- name: EntityVersionsResponse
  property_count: 2
  slug: credo-ai-entity-versions-response
- name: EvidenceResponse
  property_count: 2
  slug: credo-ai-evidence-response
- name: EvidenceTypeResponse
  property_count: 2
  slug: credo-ai-evidence-type-response
- name: EvidencesResponse
  property_count: 1
  slug: credo-ai-evidences-response
- name: IntegrationCreateRequest
  property_count: 1
  slug: credo-ai-integration-create-request
- name: IntegrationResponse
  property_count: 2
  slug: credo-ai-integration-response
- name: IntegrationUpdateRequest
  property_count: 1
  slug: credo-ai-integration-update-request
- name: IntegrationsResponse
  property_count: 1
  slug: credo-ai-integrations-response
- name: ModelCreateRequest
  property_count: 1
  slug: credo-ai-model-create-request
- name: ModelEvidenceCreateRequest
  property_count: 1
  slug: credo-ai-model-evidence-create-request
- name: ModelUpdateRequest
  property_count: 1
  slug: credo-ai-model-update-request
- name: ModelVendorLinksResponse
  property_count: 2
  slug: credo-ai-model-vendor-links-response
- name: ModelsPageResponse
  property_count: 2
  slug: credo-ai-models-page-response
- name: PolicyControlVersionCreateRequest
  property_count: 1
  slug: credo-ai-policy-control-version-create-request
- name: PolicyControlVersionResponse
  property_count: 2
  slug: credo-ai-policy-control-version-response
- name: PolicyControlVersionUpdateRequest
  property_count: 1
  slug: credo-ai-policy-control-version-update-request
- name: TaskResource
  property_count: 4
  slug: credo-ai-task-resource
- name: TasksResponse
  property_count: 1
  slug: credo-ai-tasks-response
- name: TenantInfoResponse
  property_count: 2
  slug: credo-ai-tenant-info-response
- name: TenantInfoUpdateRequest
  property_count: 1
  slug: credo-ai-tenant-info-update-request
- name: UseCaseCommentResponse
  property_count: 2
  slug: credo-ai-use-case-comment-response
- name: UseCaseCommentThreadCreateRequest
  property_count: 1
  slug: credo-ai-use-case-comment-thread-create-request
- name: UseCaseCommentThreadResponse
  property_count: 2
  slug: credo-ai-use-case-comment-thread-response
- name: UseCaseCommentThreadsResponse
  property_count: 2
  slug: credo-ai-use-case-comment-threads-response
- name: UseCasesResponse
  property_count: 2
  slug: credo-ai-use-cases-response
- name: AIEventBulkCreateRequest
  property_count: 2
  slug: credoai-aievent-bulk-create-request
- name: AIEventCreateRequest
  property_count: 1
  slug: credoai-aievent-create-request
- name: AIEventResponse
  property_count: 2
  slug: credoai-aievent-response
- name: AIEventsResponse
  property_count: 2
  slug: credoai-aievents-response
- name: Audit Log Response
  property_count: 1
  slug: credoai-audit-log-response
- name: Audit Logs Response
  property_count: 2
  slug: credoai-audit-logs-response
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 5 tools listed.
  name: Credo AI MCP Server
  slug: governance-hub
modified: '2026-08-11'
name: Credo AI
nav: Providers
network: true
overview: 'Credo AI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Alerts API, Audit Logs API, Comment Threads API, and 40 more. Tagged areas include Company, AI Governance, AI Risk Management, Responsible AI, and Compliance.


  The Credo AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Credo AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 27 more developer resources.'
plans:
- name: Credo AI Plans Pricing
  plan_count: 0
  slug: credo-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Credo AI Rate Limits
  slug: credo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Credo AI API Rules
  rule_count: 65
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 14
  slug: credo-ai-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.38
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 72.7
    developer_ergonomics: 69.8
    discoverability: 76.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.4
  provenance:
    conformance: first-party
    contracts:
      callable: 9.5
      derived: 0
      marker_coverage: 100.0
      total: 42
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/credo-ai/credo-ai-2026-08-17T080838.png
security:
- kind: authentication
  name: Credo AI Authentication
  slug: credo-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Credo AI Domain Security
  slug: credo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Credo AI Vulnerability Disclosure
  slug: credo-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Credo AI Trust Center
  slug: credo-ai-trust-center
  summary_line: SOC 2 Type II
skill_count: 11
skills:
- name: aigov-audit-viz
  slug: credo-ai-aigov-audit-viz
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-audit-viz.md
- name: aigov-audit
  slug: credo-ai-aigov-audit
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-audit.md
- name: aigov-evidence
  slug: credo-ai-aigov-evidence
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-evidence.md
- name: aigov-intake
  slug: credo-ai-aigov-intake
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-intake.md
- name: aigov-maturity-viz
  slug: credo-ai-aigov-maturity-viz
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-maturity-viz.md
- name: aigov-maturity
  slug: credo-ai-aigov-maturity
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-maturity.md
- name: aigov-onboarding
  slug: credo-ai-aigov-onboarding
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-onboarding.md
- name: aigov-plan-viz
  slug: credo-ai-aigov-plan-viz
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-plan-viz.md
- name: aigov-plan
  slug: credo-ai-aigov-plan
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-plan.md
- name: aigov-registry
  slug: credo-ai-aigov-registry
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-registry.md
- name: aigov-share
  slug: credo-ai-aigov-share
  url: https://artifacts.apis.io/credo-ai/skills/credo-ai-aigov-share.md
slug: credo-ai
tags:
- Company
- AI Governance
- AI Risk Management
- Responsible AI
- Compliance
- RegTech
- Model Registry
- Vendor Risk
- EU AI Act
- NIST AI RMF
- ISO 42001
- Shadow AI
- Agent Governance
- Audit
- JSON:API
- Agent Skills
- Artificial Intelligence
- Governance
- Software-as-a-Service
- Palo Alto
website: https://www.credo.ai/
---
