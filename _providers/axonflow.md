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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 177
  human_in_the_loop: 32
  name: AxonFlow Agentic Access
  operation_count: 367
  slug: axonflow-agentic-access
  summary_line: 367 operations · 177 acting · 32 human-in-the-loop
api_count: 4
apis:
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Agent configuration management (MAP 0.8). **Enterprise only** — the `/api/v1/agents` route family is registered only in Enterprise builds with a database connection; Community returns 404.
  name: AxonFlow Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents in the agent registry
    question: Which agents are registered in my agent registry?
  - id: createAgent
    intent: Create an agent
    question: How do I create a new agent configuration in the registry?
  - id: getAgent
    intent: Get an agent by ID
    question: What configuration does a specific agent have?
  - id: updateAgent
    intent: Update an agent's configuration
    question: How do I change an existing agent's configuration?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I remove an agent from the registry?
  - id: validateAgent
    intent: Validate an agent configuration
    question: Can I check an agent config for required fields and valid LLM settings before creating it?
  - id: activateAgent
    intent: Activate a deactivated agent
    question: How do I turn a deactivated agent back on?
  - id: deactivateAgent
    intent: Deactivate an agent
    question: How do I pause an agent without deleting it?
  phrasing_ops: 10
  slug: axonflow-agents-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: FEAT Assessment lifecycle
  name: AxonFlow Assessments API
  phrasing_intents:
  - id: createAssessment
    intent: Create a MAS FEAT assessment
    question: How do I start a MAS FEAT assessment for an AI system?
  - id: listAssessments
    intent: List MAS FEAT assessments
    question: Which AI systems in my organization have been assessed under MAS FEAT?
  - id: getAssessment
    intent: Get a MAS FEAT assessment
    question: What are the pillar scores and findings in a FEAT assessment?
  - id: updateAssessment
    intent: Record pillar scores and findings in a FEAT assessment
    question: How do I record fairness and ethics scores in a FEAT assessment?
  - id: submitAssessment
    intent: Submit a FEAT assessment for review
    question: How do I hand a completed FEAT assessment over for review?
  - id: approveAssessment
    intent: Approve a completed FEAT assessment
    question: How do I approve a FEAT assessment that passed review?
  - id: rejectAssessment
    intent: Reject a FEAT assessment
    question: How do I reject a FEAT assessment with a reason?
  phrasing_ops: 7
  slug: axonflow-assessments-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Audit log search and retrieval
  name: AxonFlow Audit API
  phrasing_intents:
  - id: auditSearchMethodNotAllowed
    intent: Try to search audit logs with GET
    question: Why does a GET request to audit search return a 405?
  - id: auditSearchMethodNotAllowedHead
    intent: Try to search audit logs with HEAD
    question: Does a HEAD request to audit search return a 405?
  - id: searchAuditLogs
    intent: Search audit logs
    question: How do I find policy decisions that blocked or redacted content?
  - id: getAuditSummary
    intent: Get a compliance summary for a date range
    question: What is my overall compliance score for last month?
  - id: getTenantAuditLogs
    intent: Get recent audit logs for a tenant
    question: What has happened in my tenant's audit trail recently?
  - id: auditToolCall
    intent: Record a non-LLM tool call in the audit trail
    question: How do I log an API call or webhook that an external orchestrator made?
  - id: exportAuditLogs
    intent: Export audit logs as CSV or JSON
    question: How do I download audit logs as a CSV file?
  - id: getAuditActionReport
    intent: Report per-action audit counts and latency
    question: How many blocked and allowed actions happened in a date range?
  phrasing_ops: 10
  slug: axonflow-audit-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Non-repudiation verification of the signed decision chain (#2722). Read-only endpoints that re-verify per-record Ed25519 signatures and the prev_hash linkage of a tenant's decision records, and publis
  name: AxonFlow Audit Verification API
  phrasing_intents:
  - id: verifyAuditChain
    intent: Re-verify a decision chain
    question: How do I check that every record in a decision chain is signed and linked correctly?
  - id: verifyAuditRecord
    intent: Verify one decision record
    question: Can I prove a single decision record was signed by its author?
  - id: getAuditSigningKey
    intent: Get the current signing key
    question: What public key do I need to re-verify decision records?
  phrasing_ops: 3
  slug: axonflow-audit-verification-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Import and export policies
  name: AxonFlow Bulk Operations API
  phrasing_intents:
  - id: importPolicies
    intent: Bulk import policies
    question: How do I load a batch of policies into AxonFlow?
  - id: exportPolicies
    intent: Export all policies
    question: How do I download every policy for my tenant?
  phrasing_ops: 2
  slug: axonflow-bulk-operations-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Emergency circuit breaker for AI operations (EU AI Act Article 14). Instantly halt AI operations with two-person deactivation requirement.
  name: AxonFlow Circuit Breaker API
  phrasing_intents:
  - id: tripCircuitBreaker
    intent: Trip the circuit breaker to halt AI operations
    question: How do I pause all AI operations across my organization under the EU AI Act?
  - id: resetCircuitBreaker
    intent: Release a circuit breaker and resume AI operations
    question: How do I lift the circuit breaker and resume AI operations?
  - id: checkCircuitBreaker
    intent: Check whether a request would be blocked
    question: Will a request be blocked by an open circuit breaker?
  - id: emergencyStop
    intent: Trigger an emergency stop of AI operations
    question: Is there an emergency-stop endpoint for halting AI operations?
  - id: emergencyStopRelease
    intent: Release an emergency stop on AI operations
    question: Is there an emergency-stop release endpoint for resuming AI operations?
  - id: getCircuitBreakerStatus
    intent: See which circuits are currently open
    question: Which circuit breakers are currently open for my organization?
  - id: getCircuitBreakerHistory
    intent: Get the circuit breaker trip and reset history
    question: Who tripped or released the circuit breaker, and why?
  - id: getCircuitBreakerConfig
    intent: Get the circuit breaker config (global or per tenant)
    question: What are the effective circuit breaker settings?
  phrasing_ops: 13
  slug: axonflow-circuit-breaker-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Self-registration on the hosted Community SaaS deployment (`DEPLOYMENT_MODE=community-saas` only).
  name: AxonFlow Community SaaS API
  phrasing_intents:
  - id: registerCommunitySaasTenant
    intent: Register a Community SaaS tenant
    question: How do I bootstrap a free Community SaaS tenant on AxonFlow?
  phrasing_ops: 1
  slug: axonflow-community-saas-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: The Compliance API from AxonFlow — 3 operation(s) for compliance.
  name: AxonFlow Compliance API
  phrasing_intents:
  - id: createComplianceReport
    intent: Request a compliance report for a period
    question: How do I generate a compliance report for a regulator over a date range?
  - id: getComplianceReport
    intent: Check a compliance report job
    question: Has my compliance report finished yet?
  - id: downloadComplianceReport
    intent: Download a completed compliance report
    question: How do I download the finished compliance report?
  phrasing_ops: 3
  slug: axonflow-compliance-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Connector marketplace
  name: AxonFlow Connectors API
  phrasing_intents:
  - id: listConnectors
    intent: List connectors from the marketplace
    question: Which connectors are available in the marketplace?
  - id: getConnectorDetails
    intent: Get details of a connector
    question: What does a particular connector do and what does it need?
  - id: installConnector
    intent: Install a connector
    question: How do I install a connector from the marketplace?
  - id: uninstallConnector
    intent: Uninstall a connector
    question: How do I remove an installed connector?
  - id: getConnectorHealth
    intent: Check a connector's health
    question: Is a connector working properly?
  phrasing_ops: 5
  slug: axonflow-connectors-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Budget management and LLM usage tracking for cost optimization. Supports budgets at organization, team, agent, workflow, and user scopes. Provides usage summaries, breakdowns, and pre-request budget c
  name: AxonFlow Cost Controls API
  phrasing_intents:
  - id: createBudget
    intent: Create a cost budget
    question: How do I cap spending on a team or agent?
  - id: listBudgets
    intent: List the organization's budgets
    question: Which budgets does my AxonFlow organization have set up?
  - id: getBudget
    intent: Get a cost budget
    question: What are the limits and period of a specific budget?
  - id: updateBudget
    intent: Update a cost budget
    question: Can I raise the spending limit on an existing budget?
  - id: deleteBudget
    intent: Delete a cost budget
    question: How do I remove a budget I no longer need?
  - id: getBudgetStatus
    intent: Check a budget's spending status
    question: Is my budget exceeded right now?
  - id: getBudgetAlerts
    intent: List alerts triggered on a budget
    question: What alerts have been raised for a budget?
  - id: checkBudget
    intent: Check if a request is allowed by budget
    question: Will a request from a given team or agent be allowed under its current budget?
  phrasing_ops: 12
  slug: axonflow-cost-controls-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: The Cost Management API from AxonFlow — 2 operation(s) for cost management.
  name: AxonFlow Cost Management API
  phrasing_intents:
  - id: estimatePlanCost
    intent: Estimate the cost of a plan
    question: How many tokens will a list of steps cost before I run them?
  - id: getPlanCost
    intent: Get the cost of a stored plan
    question: How much did a plan I already stored actually cost?
  phrasing_ops: 2
  slug: axonflow-cost-management-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Decision & Execution Replay API for debugging, auditing, and compliance. Captures every step of workflow execution with full input/output snapshots and policy decisions.
  name: AxonFlow Decision & Execution Replay API
  phrasing_intents:
  - id: listExecutions
    intent: List workflow executions
    question: Which workflow executions ran in my tenant last week?
  - id: getExecution
    intent: Get a workflow execution
    question: What happened in a particular workflow execution?
  - id: deleteExecution
    intent: Delete a workflow execution
    question: Can I delete a workflow execution and all its step data?
  - id: getExecutionSteps
    intent: List the steps of an execution
    question: What steps did a workflow execution go through?
  - id: getExecutionStep
    intent: Get one step of an execution
    question: Can I fetch a single step by its index?
  - id: getExecutionTimeline
    intent: View an execution as a timeline
    question: Can I see a timeline of an execution's steps with status indicators?
  - id: exportExecution
    intent: Export an execution for auditing
    question: Can I export a workflow execution for compliance auditing?
  phrasing_ops: 7
  slug: axonflow-decision-execution-replay-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: 'Synchronous policy decision endpoint (ADR-056). Called by an infrastructure gateway acting as a Policy Enforcement Point (PEP); AxonFlow returns a verdict (`allow` or `deny`) and the PEP enforces it. '
  name: AxonFlow Decision Mode API
  phrasing_intents:
  - id: getPolicyPackSummary
    intent: Count the policy packs installed on an org
    question: How many policy packs are installed on my organization?
  - id: decide
    intent: Get an allow or deny verdict for a request
    question: Should my infrastructure gateway allow this request, and can I read the verdict?
  phrasing_ops: 2
  slug: axonflow-decision-mode-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Decision explainability (ADR-043) and session-scoped policy overrides (ADR-044). List recent governance decisions, explain a specific decision, and create/list/revoke time-boxed policy overrides.
  name: AxonFlow Decisions & Overrides API
  phrasing_intents:
  - id: createPolicyOverride
    intent: Create a policy override (legacy)
    question: Can I still create a session-scoped override for a policy?
  - id: listPolicyOverrides
    intent: List policy overrides
    question: Which policies have overrides in my tenant?
  - id: getPolicyOverride
    intent: Get a policy override
    question: What policy does a given override apply to?
  - id: revokePolicyOverride
    intent: Revoke a policy override (legacy)
    question: Can I still revoke an override on the retired v11 route?
  - id: listDecisions
    intent: List recent governance decisions
    question: What governance decisions has my tenant made recently?
  - id: explainDecision
    intent: Explain a governance decision
    question: Why did a particular governance decision go the way it did?
  phrasing_ops: 6
  slug: axonflow-decisions-overrides-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Legacy policy management on `/api/v1/policies`. Reads, tests and simulation are served; writes answer `409 LEGACY_POLICY_WRITE_FROZEN` in v11 (see the `LegacyPolicyWriteFrozen` response) - author poli
  name: AxonFlow Dynamic Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List all policies
    question: Which policies exist in my tenant?
  - id: createPolicy
    intent: Create a policy
    question: How do I create a new static or dynamic policy?
  - id: importPolicies
    intent: Bulk import policies
    question: Can I import many policies at once from JSON or YAML?
  - id: exportPolicies
    intent: Export all policies
    question: Can I export every policy as JSON or YAML for backup?
  - id: getPolicy
    intent: Get a policy by ID
    question: What conditions and actions does a specific policy have?
  - id: updatePolicy
    intent: Update a policy
    question: Can I change the conditions or actions of an existing policy?
  - id: deletePolicy
    intent: Delete a policy
    question: How do I delete a policy?
  - id: testPolicyById
    intent: Test a policy against input
    question: How do I test a policy against a sample request?
  phrasing_ops: 20
  slug: axonflow-dynamic-policies-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: EU AI Act compliance endpoints for technical documentation export, conformity assessments (Article 43), and accuracy/bias tracking (Article 15). Enterprise feature for EU regulatory compliance.
  name: AxonFlow EU AI Act API
  phrasing_intents:
  - id: createEUAIActExport
    intent: Create an EU AI Act compliance export
    question: How do I generate a full audit trail export for an EU AI Act review?
  - id: listEUAIActExports
    intent: List EU AI Act compliance exports
    question: Which EU AI Act compliance exports has my organization generated?
  - id: getEUAIActExport
    intent: Get an EU AI Act export job
    question: Has my EU AI Act export job finished?
  - id: downloadEUAIActExport
    intent: Download an EU AI Act export
    question: How do I download a completed EU AI Act compliance export?
  - id: createConformityAssessment
    intent: Create an EU AI Act conformity assessment
    question: How do I document compliance for a high-risk AI system under Article 43?
  - id: listConformityAssessments
    intent: List EU AI Act conformity assessments
    question: Which conformity assessments have been created for my organization?
  - id: getConformityAssessment
    intent: Get an EU AI Act conformity assessment
    question: What are the requirements and findings in a specific conformity assessment?
  - id: updateConformityAssessment
    intent: Update an EU AI Act conformity assessment
    question: Can I edit a conformity assessment that is still in progress?
  phrasing_ops: 19
  slug: axonflow-eu-ai-act-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: EU AI Act compliance module (conformity assessments, accuracy monitoring, evidence exports). Served by the orchestrator and PROXIED through the agent (`/api/v1/euaiact/*`) per the single-entry-point a
  name: AxonFlow EU AI Act (Proxied) API
  phrasing_intents:
  - id: euaiactListExportsViaAgent
    intent: List compliance evidence exports
    question: Which EU AI Act compliance evidence exports have I requested?
  - id: euaiactCreateExportViaAgent
    intent: Request a compliance evidence export
    question: How do I export EU AI Act compliance evidence?
  - id: euaiactGetExportViaAgent
    intent: Get a compliance evidence export request
    question: Has my evidence export request been processed?
  - id: euaiactDownloadExportViaAgent
    intent: Download a completed evidence export
    question: How do I download the data from a completed evidence export?
  - id: euaiactListConformityViaAgent
    intent: List conformity assessments
    question: Which conformity assessments have I created?
  - id: euaiactCreateConformityViaAgent
    intent: Create a conformity assessment
    question: How do I create a new conformity assessment?
  - id: euaiactGetConformityViaAgent
    intent: Get a conformity assessment
    question: What are the details of one conformity assessment?
  - id: euaiactUpdateConformityViaAgent
    intent: Update a conformity assessment
    question: Can I edit an existing EU AI Act conformity assessment?
  phrasing_ops: 16
  slug: axonflow-eu-ai-act-proxied-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: The Evidence Export API from AxonFlow — 2 operation(s) for evidence export.
  name: AxonFlow Evidence Export API
  phrasing_intents:
  - id: exportEvidence
    intent: Export evaluation evidence as a JSON pack
    question: How do I bundle audit logs and HITL approvals for an evaluation?
  - id: getEvidenceSummary
    intent: Summarize evidence records by type
    question: How many evidence records of each type exist?
  phrasing_ops: 2
  slug: axonflow-evidence-export-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Pre-check and audit for SDK-managed LLM calls
  name: AxonFlow Gateway Mode API
  phrasing_intents:
  - id: gatewayPreCheck
    intent: Pre-check a request before calling the LLM
    question: How do I check whether a prompt is allowed before sending it to the LLM?
  - id: auditLLMCall
    intent: Record LLM call usage and latency
    question: How do I bill the tokens and cost of a completed LLM call?
  phrasing_ops: 2
  slug: axonflow-gateway-mode-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Service health and readiness checks
  name: AxonFlow Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check service health
    question: Is the service up and healthy right now?
  phrasing_ops: 1
  slug: axonflow-health-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Human-in-the-Loop decision queue (EU AI Act Article 14). Route high-risk AI decisions for human review before execution.
  name: AxonFlow HITL API
  phrasing_intents:
  - id: createHITLDecision
    intent: Route a high-risk AI decision for human review
    question: How do I get a high-risk LLM query approved by a human?
  - id: listHITLDecisions
    intent: List pending human-in-the-loop requests
    question: Which high-risk AI decisions are waiting for human review?
  - id: getHITLDecision
    intent: Get one HITL approval request
    question: What is the status of a specific HITL request?
  - id: approveHITLDecision
    intent: Approve a pending HITL request
    question: How do I approve a pending human review so the AI can act?
  - id: rejectHITLDecision
    intent: Reject a pending HITL request
    question: How do I block a pending human review so the AI is stopped?
  - id: overrideHITLDecision
    intent: Override a pending HITL request
    question: How do I let a high-risk decision proceed without approval?
  - id: getHITLDecisionHistory
    intent: Get the audit history of a HITL request
    question: Who approved, rejected or overridden a HITL request over time?
  - id: getHITLStats
    intent: Get pending queue statistics
    question: How many HITL requests are waiting in the queue right now?
  phrasing_ops: 10
  slug: axonflow-hitl-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Emergency system disable mechanism
  name: AxonFlow Kill Switch API
  phrasing_intents:
  - id: getKillSwitch
    intent: Get an AI system's kill switch status
    question: Is the kill switch on for my AI system?
  - id: configureKillSwitch
    intent: Set auto-trigger thresholds for a kill switch
    question: Can the kill switch turn on automatically if accuracy drops below a threshold?
  - id: triggerKillSwitch
    intent: Manually trigger a kill switch
    question: How do I shut down an AI system's kill switch manually?
  - id: restoreKillSwitch
    intent: Restore a triggered kill switch
    question: Can I bring a killed AI system back online after its kill switch was triggered?
  - id: getKillSwitchHistory
    intent: Get a kill switch's state-change history
    question: When did the kill switch on my AI system last change state?
  phrasing_ops: 5
  slug: axonflow-kill-switch-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: LLM provider management
  name: AxonFlow LLM Providers API
  phrasing_intents:
  - id: getProviderStatus
    intent: Check status of all LLM providers
    question: Are all my configured LLM providers available?
  - id: updateProviderWeights
    intent: Change LLM provider routing weights
    question: How do I make my agent prefer one LLM provider over others?
  - id: listLLMProviderTypes
    intent: List available LLM provider types
    question: What kinds of LLM providers can I configure?
  - id: listLLMProviders
    intent: List configured LLM providers
    question: Which LLM providers are configured in my orchestrator?
  - id: createLLMProvider
    intent: Register a new LLM provider
    question: How do I add a new LLM provider with an API key?
  - id: getLLMProvider
    intent: Get an LLM provider's configuration
    question: What endpoint and model does a specific LLM provider use?
  - id: updateLLMProvider
    intent: Update an LLM provider's configuration
    question: How do I change the endpoint of an existing LLM provider?
  - id: deleteLLMProvider
    intent: Remove an LLM provider
    question: How do I remove an LLM provider I no longer use?
  phrasing_ops: 13
  slug: axonflow-llm-providers-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: The MAP API from AxonFlow — 1 operation(s) for map.
  name: AxonFlow MAP API
  phrasing_intents:
  - id: listPendingPlanApprovals
    intent: List MAP steps awaiting human approval
    question: Which steps in my MAP-backed workflows are waiting on human approval?
  phrasing_ops: 1
  slug: axonflow-map-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Model Context Protocol data connector operations
  name: AxonFlow MCP Connectors API
  phrasing_intents:
  - id: listMCPConnectors
    intent: List the MCP connectors my tenant can reach
    question: Which external data connectors can my tenant access through MCP?
  - id: getMCPConnectorHealth
    intent: Check the health of an MCP connector
    question: Is my tenant's Snowflake connector up?
  - id: mcpQuery
    intent: Run a read-only query through an MCP connector
    question: How do I run a SQL query against a database connector through MCP?
  - id: mcpExecute
    intent: Execute a write command through an MCP connector
    question: How do I insert or update data through an MCP connector?
  - id: mcpCheckInput
    intent: Validate an MCP request against policies before execution
    question: Can I check a SQL query against policies without running it?
  - id: mcpCheckOutput
    intent: Validate MCP query results against policies
    question: Can I check the data returned from a connector against PII and exfiltration policies?
  - id: getMCPHealth
    intent: Check overall MCP health
    question: Is the MCP service healthy overall?
  - id: refreshAllConnectors
    intent: Refresh cached connector instances for my tenant
    question: How do I reload cached connectors after a configuration change?
  phrasing_ops: 11
  slug: axonflow-mcp-connectors-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Streamable-HTTP MCP server (spec 2025-06-18) exposing AxonFlow governance as MCP tools (check_policy, check_output, audit_tool_call, list_policies, get_policy_stats, explain_decision + Pro tools). Con
  name: AxonFlow MCP Server API
  phrasing_intents:
  - id: getOAuthProtectedResourceMetadata
    intent: Get OAuth resource metadata (always 404)
    question: Why does the OAuth resource metadata endpoint return 404?
  - id: getOAuthAuthorizationServerMetadata
    intent: Get OAuth authorization server metadata (always 404)
    question: Where is the OAuth authorization server metadata?
  - id: mcpServerJSONRPC
    intent: Send an MCP JSON-RPC request
    question: How do I send an MCP request over JSON-RPC?
  - id: mcpServerGet
    intent: Get the MCP server endpoint (405)
    question: Can I fetch the MCP server endpoint with a GET request?
  - id: mcpServerDelete
    intent: Terminate an MCP session
    question: How do I end an MCP session?
  phrasing_ops: 5
  slug: axonflow-mcp-server-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Multimodal image governance for LLM requests. Analyzes images for PII (via OCR), content safety, face/biometric detection, and document classification. Community tier provides fail-open governance wit
  name: AxonFlow Media Governance API
  phrasing_intents:
  - id: getMediaGovernanceConfig
    intent: Get the media governance configuration
    question: Is media governance turned on for my tenant?
  - id: updateMediaGovernanceConfig
    intent: Update media governance settings
    question: How do I turn media governance on or off?
  - id: getMediaGovernanceStatus
    intent: Check media governance feature availability
    question: Is the media governance feature available on my license tier?
  - id: exportMediaGovernanceAudit
    intent: Export the media governance audit trail
    question: How do I export the media governance audit trail?
  phrasing_ops: 4
  slug: axonflow-media-governance-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Performance monitoring and observability
  name: AxonFlow Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: Get real-time performance metrics
    question: How many requests are failing right now?
  - id: getPrometheusMetrics
    intent: Get metrics in Prometheus format
    question: Can I scrape Axonflow metrics with Prometheus?
  - id: getDetailedMetrics
    intent: Get detailed metrics from the collector
    question: Can I get the detailed metrics the collector is gathering?
  phrasing_ops: 3
  slug: axonflow-metrics-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: LLM-powered task decomposition and execution
  name: AxonFlow Multi-Agent Planning API
  phrasing_intents:
  - id: executePlan
    intent: Run a complex multi-agent plan
    question: How do I break a complex task into sub-tasks and execute it with agents?
  - id: executeStoredPlan
    intent: Run a plan I stored earlier
    question: Can I execute a plan I generated and stored before?
  - id: getPlanStatus
    intent: Check a plan's execution status
    question: Has my plan finished, and what progress has it made?
  - id: updatePlan
    intent: Change a plan that hasn't run yet
    question: Can I change a plan before it starts executing?
  - id: cancelPlan
    intent: Cancel a plan before it finishes
    question: Can I stop a plan that is still running?
  - id: getPlanVersions
    intent: List a plan's version history
    question: What changes have been made to my plan over time?
  - id: resumePlan
    intent: Resume a paused plan at an approval gate
    question: How do I approve a step in a plan that paused for approval?
  - id: rollbackPlan
    intent: Roll back a plan to an earlier version
    question: Can I undo changes to a plan by rolling it back to a previous version?
  phrasing_ops: 10
  slug: axonflow-multi-agent-planning-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: OJK AI Governance + UU PDP compliance for Indonesian financial services. Audit export, retention/readiness checks, UU PDP Art. 46 breach-notification lifecycle, and a compliance dashboard. **Enterpris
  name: AxonFlow OJK Compliance API
  phrasing_intents:
  - id: exportOJKAuditData
    intent: Export OJK audit data for submission
    question: How do I export audit data for an OJK or UU PDP submission?
  - id: getOJKExportStatus
    intent: Check an OJK audit export
    question: Has my OJK audit export finished?
  - id: getOJKRetentionStatus
    intent: Check OJK data retention compliance
    question: Is our data retention compliant with OJK's 5-year rule?
  - id: getOJKComplianceReadiness
    intent: Check OJK readiness for a regulatory audit
    question: Are we ready for an OJK audit?
  - id: notifyOJKBreach
    intent: Submit a UU PDP breach notification
    question: How do I report a personal data breach under UU PDP Art. 46?
  - id: acknowledgeOJKBreach
    intent: Acknowledge a breach notification
    question: How do I acknowledge a breach notification from the authority?
  - id: evaluateOJKBreachDeadlines
    intent: Sweep lapsed breach-notification deadlines
    question: How do I flag breach notifications whose 72-hour deadline has passed?
  - id: getOJKDashboard
    intent: Get the OJK compliance dashboard
    question: What is our OJK compliance score and breach notification count?
  phrasing_ops: 8
  slug: axonflow-ojk-compliance-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: 'OpenAI-compatible gateway endpoint (Issue #2351). Accepts standard OpenAI Chat Completions requests, runs AxonFlow policy checks, forwards to the upstream provider, records audit, and returns an OpenA'
  name: AxonFlow OpenAI Compatible API
  phrasing_intents:
  - id: chatCompletionsOpenAICompat
    intent: Send a chat completion request with policy enforcement
    question: How do I send a chat completion through AxonFlow with policy enforcement?
  phrasing_ops: 1
  slug: axonflow-openai-compatible-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: OpenTelemetry OTLP/HTTP ingest for Claude Code (cowork) telemetry (#2832). **Enterprise only** — community builds mount the routes but return 501. Org/tenant identity always comes from the authenticat
  name: AxonFlow OTLP Ingest API
  phrasing_intents:
  - id: otlpIngestMetrics
    intent: Ingest OTLP metrics for Claude Code telemetry
    question: How do I send Claude Code telemetry metrics over OTLP?
  - id: otlpIngestLogs
    intent: Ingest OTLP logs for Claude Code telemetry
    question: How do I send Claude Code telemetry logs over OTLP?
  phrasing_ops: 2
  slug: axonflow-otlp-ingest-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Dynamic policy CRUD operations (Orchestrator)
  name: AxonFlow Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List policies
    question: Which policies are configured in my tenant?
  - id: createPolicy
    intent: Create a policy
    question: How do I create a policy that blocks requests containing certain content?
  - id: getPolicy
    intent: Get a policy
    question: What conditions and actions does a specific policy have?
  - id: updatePolicy
    intent: Update a policy
    question: Can I change the conditions of an existing policy?
  - id: deletePolicy
    intent: Delete a policy
    question: How do I remove a policy I no longer need?
  - id: getPolicyVersions
    intent: Get a policy's version history
    question: What changes have been made to a policy over time?
  - id: listActiveDynamicPoliciesLegacy
    intent: List active dynamic policies (legacy)
    question: Which dynamic policies are active for my tenant?
  phrasing_ops: 7
  slug: axonflow-policies-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: The Policy Simulation API from AxonFlow — 3 operation(s) for policy simulation.
  name: AxonFlow Policy Simulation API
  phrasing_intents:
  - id: simulatePolicies
    intent: Dry-run active policies against input
    question: Can I test all my active policies against a prompt without applying anything?
  - id: generateImpactReport
    intent: Test a policy across multiple inputs
    question: How do I measure a policy's behavior across many inputs?
  - id: detectPolicyConflicts
    intent: Find contradictions among active policies
    question: Which of my active policies contradict each other?
  phrasing_ops: 3
  slug: axonflow-policy-simulation-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Main request processing pipeline
  name: AxonFlow Processing API
  phrasing_intents:
  - id: processRequest
    intent: Send a query to the orchestrator
    question: How does my agent send a query to the anchoring engine?
  phrasing_ops: 1
  slug: axonflow-processing-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Full request interception and processing
  name: AxonFlow Proxy Mode API
  phrasing_intents:
  - id: processRequest
    intent: Send a query through the agent proxy
    question: How does the agent decide whether to forward my request?
  - id: testPolicies
    intent: Preview a policy decision
    question: What would the agent decide for a given query without enforcing it?
  - id: listClients
    intent: List registered client applications
    question: Which client applications are registered?
  - id: createClient
    intent: Register a new client application
    question: How do I register a new client application?
  phrasing_ops: 4
  slug: axonflow-proxy-mode-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: RBI FREE-AI Framework compliance for Indian banking institutions. Enterprise feature providing AI System Registry, Model Validation, Incident Management, Kill Switch, Board Reporting, and Audit Export
  name: AxonFlow RBI Compliance API
  phrasing_intents:
  - id: getRBIDashboard
    intent: View the RBI compliance dashboard
    question: Is my organization's AI system health dashboard up to date?
  - id: listAISystems
    intent: List registered AI systems
    question: Which AI systems are registered in the RBI compliance registry?
  - id: createAISystem
    intent: Register a new AI system
    question: How do I register a new AI system with board approval under RBI FREE-AI?
  - id: getAISystem
    intent: Get an AI system's registry record
    question: What is the current status of a registered AI system?
  - id: updateAISystem
    intent: Update an AI system's registry record
    question: Can I change the risk mitigation on an AI system after it is registered?
  - id: deleteAISystem
    intent: Delete an AI system from the registry
    question: How do I remove an AI system from the RBI compliance registry?
  - id: listValidations
    intent: List model validation records
    question: What model validation records exist for my organization?
  - id: createValidation
    intent: Create a model validation record
    question: How do I log a new model validation record?
  phrasing_ops: 33
  slug: axonflow-rbi-compliance-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: AI System Registry management
  name: AxonFlow Registry API
  phrasing_intents:
  - id: registerSystem
    intent: Register an AI system in the MAS FEAT registry
    question: How do I register a new AI system for MAS FEAT compliance?
  - id: listSystems
    intent: List AI systems in the MAS FEAT registry
    question: Which AI systems are registered in my organization's MAS FEAT registry?
  - id: getRegistrySummary
    intent: Get summary statistics for the registry
    question: What does the MAS FEAT registry summary show?
  - id: getSystem
    intent: Get an AI system's registry record
    question: What are the details of one registered AI system?
  - id: updateSystem
    intent: Update an AI system's registry record
    question: How do I change the status of an AI system?
  - id: retireSystem
    intent: Retire an AI system
    question: How do I retire an AI system while keeping its record?
  phrasing_ops: 6
  slug: axonflow-registry-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: SEBI AI/ML Guidelines compliance and DPDP Act 2023 audit exports. Enterprise feature for Indian financial services compliance.
  name: AxonFlow SEBI Compliance API
  phrasing_intents:
  - id: getSEBIDashboard
    intent: Get the SEBI compliance dashboard
    question: What is our overall SEBI compliance score and retention status?
  - id: exportSEBIAuditData
    intent: Export SEBI audit data for a period
    question: How do I export SEBI audit data for a date range?
  - id: getSEBIExportStatus
    intent: Check a SEBI audit export (not implemented)
    question: Is there a way to poll the status of a SEBI audit export?
  - id: getSEBIRetentionStatus
    intent: Check 5-year audit data retention
    question: Is our audit data retention compliant with SEBI's 5-year rule?
  - id: getSEBIComplianceReadiness
    intent: Check readiness for a SEBI audit
    question: Are we ready for a SEBI regulatory audit?
  phrasing_ops: 5
  slug: axonflow-sebi-compliance-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Policy simulation, impact reports, and conflict detection. **Evaluation tier and above.**
  name: AxonFlow Simulation API
  phrasing_intents:
  - id: simulatePolicies
    intent: Dry-run active policies against input
    question: Can I test all my active policies against an input without applying any actions?
  - id: generateImpactReport
    intent: Test a policy against many inputs
    question: How do I see how often a policy matches or blocks across a batch of inputs?
  - id: detectPolicyConflicts
    intent: Detect contradictions in active policies
    question: Do my active policies contradict or shadow each other?
  phrasing_ops: 3
  slug: axonflow-simulation-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: DEPRECATED spelling of System Policies, served at `/api/v1/static-policies`. Every operation is the same handler as its `/api/v1/system-policies` counterpart and returns the same status code and body.
  name: AxonFlow Static Policies API
  phrasing_intents:
  - id: listStaticPolicies
    intent: List static policies
    question: Which static policies are in effect for my tenant?
  - id: createStaticPolicy
    intent: Create a static policy
    question: How do I add a new static policy to my tenant?
  - id: getEffectivePolicies
    intent: See the effective policies for a tenant
    question: What would my tenant's policy set look like with overrides applied?
  - id: testStaticPolicyPattern
    intent: Test a regex pattern against text
    question: How do I check whether a regex pattern matches some sample text before creating a policy?
  - id: listStaticPolicyOverrides
    intent: List policy overrides
    question: Which system policies has my organization overridden?
  - id: getStaticPolicy
    intent: Get a static policy by ID
    question: How do I look up one static policy by its UUID?
  - id: updateStaticPolicy
    intent: Update a static policy
    question: How do I change the action or severity of an existing policy?
  - id: deleteStaticPolicy
    intent: Delete a static policy
    question: How do I remove a static policy from my tenant?
  phrasing_ops: 13
  slug: axonflow-static-policies-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: System policy management (ADR-019), served at `/api/v1/system-policies`. Pattern-based enforcement rules for SQL injection detection, PII detection and similar checks, resolved across the system, orga
  name: AxonFlow System Policies API
  phrasing_intents:
  - id: listPolicyOverrides
    intent: List policy overrides (canonical alias)
    question: Is there a canonical alias for listing policy overrides?
  - id: listSystemPolicies
    intent: List static policies
    question: Which static policies are available for my tenant?
  - id: createSystemPolicy
    intent: Create a static policy
    question: How do I add a new static policy to my tenant?
  - id: getEffectiveSystemPolicies
    intent: Get effective policies with overrides applied
    question: What would my tenant's effective policies look like after organization and tenant overrides?
  - id: testSystemPolicyPattern
    intent: Test a regex pattern against input strings
    question: Can I test a regex pattern against some sample strings before creating a policy?
  - id: listSystemPolicyOverrides
    intent: List a tenant's system policy overrides
    question: Which system policy overrides are currently set for my tenant?
  - id: getSystemPolicy
    intent: Get a static policy by ID
    question: How do I look up one static policy by its UUID?
  - id: updateSystemPolicy
    intent: Update a static policy
    question: Can I change the pattern of an existing static policy?
  phrasing_ops: 14
  slug: axonflow-system-policies-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Policy templates for quick policy creation
  name: AxonFlow Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List policy templates
    question: What pre-configured policies are available for HIPAA or GDPR?
  - id: getTemplate
    intent: Get a policy template
    question: How do I view one policy template's variables?
  - id: applyTemplate
    intent: Create a policy from a template
    question: How do I create a policy from a template with my own variable values?
  - id: listTemplateCategories
    intent: List template categories
    question: What template categories exist across my organisation?
  - id: getTemplateStats
    intent: Get template usage statistics
    question: How are templates being used in my organisation?
  phrasing_ops: 5
  slug: axonflow-templates-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Tenant policy CRUD via the ADR-024 `/api/v1/tenant-policies` surface (Orchestrator, proxied by the Agent). On create, update and import it accepts only policies whose category starts with `dynamic-` o
  name: AxonFlow Tenant Policies API
  phrasing_intents:
  - id: listTenantPolicies
    intent: List dynamic policies
    question: Which dynamic policies are configured for my tenant?
  - id: createTenantPolicy
    intent: Create a dynamic policy
    question: How do I create a new dynamic policy with conditions and actions?
  - id: importTenantPolicies
    intent: Import dynamic policies in bulk
    question: Can I bulk import dynamic policies from JSON?
  - id: exportTenantPolicies
    intent: Export dynamic policies as JSON
    question: How do I export all of my dynamic policies as JSON?
  - id: getEffectiveTenantPolicies
    intent: Get the effective dynamic policies
    question: Which dynamic policies are currently enabled for my tenant?
  - id: getTenantPolicy
    intent: Get one dynamic policy
    question: How do I look up a single dynamic policy by ID?
  - id: updateTenantPolicy
    intent: Update a dynamic policy
    question: Can I change the conditions or actions of an existing dynamic policy?
  - id: deleteTenantPolicy
    intent: Soft-delete a dynamic policy
    question: How do I delete a dynamic policy without losing it for audit?
  phrasing_ops: 9
  slug: axonflow-tenant-policies-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: Policy testing and validation
  name: AxonFlow Testing API
  slug: axonflow-testing-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: 'The ADR-065 typed policy authoring surface, available on EVERY edition (#3907). It is the write path a deployment without the Enterprise customer portal uses, and the portal is one client of the same '
  name: AxonFlow Typed Policy Authoring API
  phrasing_intents:
  - id: getTypedAuthoringEdition
    intent: Read the policy authoring edition
    question: What is the policy authoring edition for my organization?
  - id: validateTypedPolicyDocument
    intent: Validate a policy document
    question: Can I check a policy document for well-formedness before publishing?
  - id: publishTypedPolicyDocument
    intent: Publish a policy document as a signed artifact
    question: How do I publish a policy document so it can be enforced?
  - id: activateTypedPolicyDigest
    intent: Activate a published policy digest
    question: How do I make a published policy document active?
  - id: getActiveTypedPolicyDocument
    intent: Get the policy document currently in force
    question: What policy document is currently enforced?
  - id: getTypedPolicyActiveSummary
    intent: Count policies in force on the organization
    question: How many policies are currently in force on my organization?
  - id: getTypedPolicyOrganizationTemplate
    intent: Read the shipped organization policy template
    question: What does a new organization policy document start from?
  - id: getTypedPolicySystemCorpus
    intent: Read the platform's own controls
    question: What system controls does the platform enforce beneath every organization?
  phrasing_ops: 8
  slug: axonflow-typed-policy-authoring-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: 'Unified execution tracking and real-time streaming for MAP plans and WCP workflows. SSE streaming provides real-time status updates. Community: 5 concurrent connections per tenant. Enterprise: Unlimit'
  name: AxonFlow Unified Executions API
  phrasing_intents:
  - id: listUnifiedExecutions
    intent: List MAP plans and WCP workflows
    question: Which MAP plans and WCP workflows has my agent run?
  - id: getUnifiedExecutionStatus
    intent: Get a unified execution's status
    question: What is the current status of a MAP plan or WCP workflow execution?
  - id: cancelUnifiedExecution
    intent: Cancel a unified execution
    question: How do I stop a running MAP plan or WCP workflow?
  - id: streamExecutionStatus
    intent: Stream an execution's status updates
    question: Can I get real-time status updates for a MAP plan or WCP workflow?
  phrasing_ops: 4
  slug: axonflow-unified-executions-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: 'US federal banking and Farm Credit examination evidence (ADR-063). One read: the examination-readiness summary. The evidence itself is produced by the compliance report facade with `regulator=usbankin'
  name: AxonFlow US Banking Compliance API
  phrasing_intents:
  - id: getUSBankingExamReadiness
    intent: Check US banking exam readiness
    question: If I generated a US banking exam package now, what would it include and disclose?
  phrasing_ops: 1
  slug: axonflow-us-banking-compliance-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: 'NAIC AI Systems Evaluation Tool exhibit evidence for US insurers, with the NYDFS Circular Letter No. 7 and Colorado Regulation 10-1-1 annexes. Read-only: these routes report AI system surfaces, human '
  name: AxonFlow US Insurance Compliance API
  phrasing_intents:
  - id: getUSInsuranceInventory
    intent: List AI systems observed in governed traffic
    question: Which AI systems were observed in governed traffic during a reporting window?
  - id: getUSInsuranceOversight
    intent: List human oversight approvals and overrides
    question: Who approved or rejected AI system use during the reporting window?
  - id: getUSInsuranceDataSources
    intent: List consumer data classes observed in governed traffic
    question: Which consumer data classes were detected in governed traffic?
  phrasing_ops: 3
  slug: axonflow-us-insurance-compliance-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: 'SEC adviser and FINRA broker-dealer examination evidence (ADR-064). One read: the examination-readiness summary. The evidence itself is produced by the compliance report facade with `regulator=ussecur'
  name: AxonFlow US Securities Compliance API
  phrasing_intents:
  - id: getUSSecuritiesExamReadiness
    intent: Check US securities exam readiness
    question: If I generated an SEC or FINRA exam package now, what would it include and disclose?
  phrasing_ops: 1
  slug: axonflow-us-securities-compliance-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Webhook subscription management for real-time event notifications. Subscribe to events like policy violations, workflow completions, budget alerts, etc.
  name: AxonFlow Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Subscribe to policy events by webhook
    question: How do I get policy violation events pushed to my server in real time?
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions does my tenant have?
  - id: getWebhook
    intent: Get a webhook subscription
    question: What URL and events does one webhook subscription cover?
  - id: updateWebhook
    intent: Update a webhook subscription
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop policy events from being sent to a URL?
  phrasing_ops: 5
  slug: axonflow-webhooks-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: 'Governance gates for external orchestrators (LangChain, LangGraph, CrewAI). "LangChain runs the workflow. AxonFlow decides when it''s allowed to move forward." Features: - Register workflows from exter'
  name: AxonFlow Workflow Control Plane API
  phrasing_intents:
  - id: createControlPlaneWorkflow
    intent: Register a workflow from an orchestrator
    question: How do I register a new workflow from LangChain or LangGraph?
  - id: listControlPlaneWorkflows
    intent: List workflows
    question: Which workflows are registered in the control plane?
  - id: getControlPlaneWorkflow
    intent: Get a workflow's status and step decisions
    question: What is the current status of a workflow and its step decisions?
  - id: checkStepGate
    intent: Check whether a workflow step is allowed to proceed
    question: How do I check if a step in my orchestrator is allowed to run?
  - id: markStepCompleted
    intent: Mark a workflow step as completed
    question: How do I record that a step in my orchestrator succeeded?
  - id: completeControlPlaneWorkflow
    intent: Mark a workflow as completed
    question: How do I tell the control plane a workflow finished successfully?
  - id: failControlPlaneWorkflow
    intent: Mark a workflow as failed
    question: How do I fail a workflow with a reason?
  - id: abortControlPlaneWorkflow
    intent: Abort a workflow
    question: How do I abort a workflow that is stuck?
  phrasing_ops: 16
  slug: axonflow-workflow-control-plane-api
- baseURL: https://orchestrator.getaxonflow.com
  baseurl_source: declared
  description: Workflow execution engine
  name: AxonFlow Workflows API
  phrasing_intents:
  - id: executeWorkflow
    intent: Run a workflow with input
    question: How do I kick off a workflow with some input parameters?
  - id: getWorkflowExecution
    intent: Get a workflow execution
    question: What happened in a specific workflow execution?
  - id: listWorkflowExecutions
    intent: List recent workflow executions
    question: Which workflows have run recently?
  - id: getTenantWorkflowExecutions
    intent: List a tenant's workflow executions
    question: What workflows has a particular tenant run?
  - id: getHITLExecutionStatus
    intent: Check human-in-the-loop status
    question: Was a workflow paused for human approval?
  phrasing_ops: 5
  slug: axonflow-workflows-api
- baseURL: https://agent.getaxonflow.com
  baseurl_source: declared
  description: The Auth ZEN API from AxonFlow — 1 operation(s) for auth zen.
  name: AxonFlow Auth ZEN API
  phrasing_intents:
  - id: authzenEvaluation
    intent: Evaluate a single authorization decision
    question: How do I check whether a subject is allowed to perform an action on a resource?
  phrasing_ops: 1
  slug: axonflow-auth-zen-api
artifact_total: 154
common:
- group: other
  href: https://artifacts.apis.io/axonflow/capabilities/axonflow-capability-edges.yml
  title: AxonFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/axonflow-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/axonflow/well-known/axonflow-getaxonflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axonflow-getaxonflow-security.txt
- group: agent
  href: https://artifacts.apis.io/axonflow/agentic-access/axonflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axonflow-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/axonflow/rate-limits/axonflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axonflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axonflow/plans/axonflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axonflow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axonflow/rules/axonflow-rules.yml
  title: ''
  type: Spectral
  url: rules/axonflow-rules.yml
- group: design
  href: https://artifacts.apis.io/axonflow/rules/axonflow-axonflow-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/axonflow-axonflow-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/axonflow/json-ld/axonflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axonflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/axonflow/vocabulary/axonflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axonflow-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/axonflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/axonflow/data-model/axonflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axonflow-data-model.yml
- group: operate
  href: https://artifacts.apis.io/axonflow/changelog/axonflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/axonflow-changelog.yml
- group: design
  href: https://artifacts.apis.io/axonflow/conventions/axonflow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/axonflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/axonflow/conventions/axonflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/axonflow-conventions.yml
- group: start
  href: https://artifacts.apis.io/axonflow/sandbox/axonflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/axonflow-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/axonflow/lifecycle/axonflow-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/axonflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/axonflow/lifecycle/axonflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/axonflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/axonflow/errors/axonflow-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/axonflow-error-codes.yml
- group: design
  href: https://artifacts.apis.io/axonflow/errors/axonflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axonflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axonflow/conformance/axonflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axonflow-conformance.yml
- group: other
  href: https://artifacts.apis.io/axonflow/overlays/axonflow-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/axonflow-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/axonflow/llms/axonflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axonflow-llms.txt
- group: build
  href: https://artifacts.apis.io/axonflow/mcp/axonflow-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/axonflow-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/axonflow/mcp/axonflow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/axonflow-mcp.yml
- group: auth
  href: https://artifacts.apis.io/axonflow/well-known/axonflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axonflow-security.txt
- group: auth
  href: https://artifacts.apis.io/axonflow/well-known/axonflow-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axonflow-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/axonflow/well-known/axonflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axonflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/axonflow/hosts/axonflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axonflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/axonflow/vendors/axonflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axonflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/axonflow/packages/axonflow-packages.yml
  title: ''
  type: Packages
  url: packages/axonflow-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getaxonflow.com/docs/orchestration/api-reference/
- group: auth
  href: https://artifacts.apis.io/axonflow/security/axonflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axonflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/axonflow/authentication/axonflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axonflow-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://docs.getaxonflow.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getaxonflow.com/docs/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getaxonflow.com/docs/orchestration/api-reference/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getaxonflow.com/docs/releases/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getaxonflow
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/getaxonflow/axonflow
- group: build
  title: ''
  type: SDKs
  url: https://getaxonflow.com/sdks/
- group: commercial
  title: ''
  type: Pricing
  url: https://getaxonflow.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://getaxonflow.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.getaxonflow.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://getaxonflow.com/trust/
- group: company
  title: ''
  type: About
  url: https://getaxonflow.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getaxonflow.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getaxonflow.com/privacy/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/getaxonflow/axonflow/blob/220ffccc4ee5776e04b72fded5a91cc76b3c3332/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/axonflow/terms/axonflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axonflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axonflow/privacy/axonflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axonflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axonflow/eligibility/axonflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axonflow-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getaxonflow/axonflow-openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getaxonflow/axonflow-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getaxonflow/axonflow-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getaxonflow/axonflow-cursor-plugin
created: '2026-10-09'
description: 'AxonFlow is a runtime governance platform for AI agents. It gives every agent a mandate, limits and a paper trail: deterministic policies evaluated before an agent acts, human approvals, PII redaction, AI usage budgets, tamper-evident audit logs and decision records exportable for frameworks such as the EU AI Act, RBI, SEBI and MAS FEAT. It ships an open-source Community Edition on GitHub, an Evaluation licence and a paid production program, runs in the customer''s own environment, and integrates via Python, TypeScript, Go, Java and Rust SDKs and plugins for LangChain, LangGraph, CrewAI, LiteLLM, n8n, Claude Code, Cursor and others, plus an optional Fraud & Risk Add-on for payment agents.'
finops:
- has_sources: true
  method: derived
  name: AxonFlow Finops
  primary_unit: subscription
  service_category: ''
  slug: axonflow-finops
  template: false
image: https://docs.getaxonflow.com/img/axonflow-social-card.png
json_schemas:
- name: AccuracyAlert
  property_count: 16
  slug: axonflow-accuracy-alert
- name: AgentListResponse
  property_count: 2
  slug: axonflow-agent-list-response
- name: AgentResource
  property_count: 9
  slug: axonflow-agent-resource
- name: AgentVersionsResponse
  property_count: 1
  slug: axonflow-agent-versions-response
- name: AISystemRegistry
  property_count: 24
  slug: axonflow-aisystem-registry
- name: ApplyTemplateRequest
  property_count: 5
  slug: axonflow-apply-template-request
- name: ApprovalResponse
  property_count: 15
  slug: axonflow-approval-response
- name: AuditActionReport
  property_count: 10
  slug: axonflow-audit-action-report
- name: AuditLogEntry
  property_count: 30
  slug: axonflow-audit-log-entry
- name: AuditSigningKeyResponse
  property_count: 5
  slug: axonflow-audit-signing-key-response
- name: BiasRecord
  property_count: 16
  slug: axonflow-bias-record
- name: BudgetCheckResponse
  property_count: 8
  slug: axonflow-budget-check-response
- name: BudgetCreate
  property_count: 8
  slug: axonflow-budget-create
- name: Budget
  property_count: 13
  slug: axonflow-budget
- name: BudgetStatus
  property_count: 8
  slug: axonflow-budget-status
- name: ChainVerificationResult
  property_count: 15
  slug: axonflow-chain-verification-result
- name: ChatCompletionRequest
  property_count: 15
  slug: axonflow-chat-completion-request
- name: ChatCompletionResponse
  property_count: 7
  slug: axonflow-chat-completion-response
- name: CircuitBreakerConfigResponse
  property_count: 9
  slug: axonflow-circuit-breaker-config-response
- name: CircuitBreakerNotificationConfig
  property_count: 9
  slug: axonflow-circuit-breaker-notification-config
- name: CircuitBreakerNotificationCreate
  property_count: 5
  slug: axonflow-circuit-breaker-notification-create
- name: CircuitBreakerResetRequest
  property_count: 3
  slug: axonflow-circuit-breaker-reset-request
- name: CircuitBreaker
  property_count: 17
  slug: axonflow-circuit-breaker
- name: CircuitBreakerTripRequest
  property_count: 5
  slug: axonflow-circuit-breaker-trip-request
- name: ClientResponse
  property_count: 18
  slug: axonflow-client-response
- name: ComplianceReportJob
  property_count: 17
  slug: axonflow-compliance-report-job
- name: ConformityAssessment
  property_count: 25
  slug: axonflow-conformity-assessment
- name: ConnectorInfo
  property_count: 8
  slug: axonflow-connector-info
- name: CostEstimateRequest
  property_count: 3
  slug: axonflow-cost-estimate-request
- name: CostEstimateResponse
  property_count: 4
  slug: axonflow-cost-estimate-response
- name: CreateAgentRequest
  property_count: 5
  slug: axonflow-create-agent-request
- name: CreateLLMProviderRequest
  property_count: 13
  slug: axonflow-create-llmprovider-request
- name: CreateOverrideRequest
  property_count: 5
  slug: axonflow-create-override-request
- name: CreatePolicyRequest
  property_count: 10
  slug: axonflow-create-policy-request
- name: CreateRegistryRequest
  property_count: 12
  slug: axonflow-create-registry-request
- name: DecideRequest
  property_count: 8
  slug: axonflow-decide-request
- name: DecideResponse
  property_count: 17
  slug: axonflow-decide-response
- name: DecisionExplanation
  property_count: 16
  slug: axonflow-decision-explanation
- name: DecisionListResponse
  property_count: 1
  slug: axonflow-decision-list-response
- name: EUAIActExport
  property_count: 19
  slug: axonflow-euaiact-export
- name: ExecutionExport
  property_count: 3
  slug: axonflow-execution-export
- name: ExecutionListResponse
  property_count: 4
  slug: axonflow-execution-list-response
- name: Execution
  property_count: 2
  slug: axonflow-execution
- name: ExecutionSnapshot
  property_count: 21
  slug: axonflow-execution-snapshot
- name: FEATAssessment
  property_count: 30
  slug: axonflow-featassessment
- name: HealthResponse
  property_count: 9
  slug: axonflow-health-response
- name: HITLApprovalRequest
  property_count: 28
  slug: axonflow-hitlapproval-request
- name: HITLCreateRequest
  property_count: 14
  slug: axonflow-hitlcreate-request
- name: HITLHistoryEntry
  property_count: 14
  slug: axonflow-hitlhistory-entry
- name: HITLReviewInput
  property_count: 4
  slug: axonflow-hitlreview-input
- name: ImpactReportResponse
  property_count: 11
  slug: axonflow-impact-report-response
- name: KillSwitch
  property_count: 17
  slug: axonflow-kill-switch
- name: LLMProviderListResponse
  property_count: 2
  slug: axonflow-llmprovider-list-response
- name: LLMRoutingConfigResponse
  property_count: 1
  slug: axonflow-llmrouting-config-response
- name: MCPCheckInputResponse
  property_count: 20
  slug: axonflow-mcpcheck-input-response
- name: MCPCheckOutputResponse
  property_count: 13
  slug: axonflow-mcpcheck-output-response
- name: MediaAuditRecord
  property_count: 7
  slug: axonflow-media-audit-record
- name: MediaGovernanceConfig
  property_count: 5
  slug: axonflow-media-governance-config
- name: MediaGovernanceConfigUpdate
  property_count: 2
  slug: axonflow-media-governance-config-update
- name: MediaGovernanceStatus
  property_count: 4
  slug: axonflow-media-governance-status
- name: MetricsResponse
  property_count: 5
  slug: axonflow-metrics-response
- name: OJKAuditExportResponse
  property_count: 12
  slug: axonflow-ojkaudit-export-response
- name: OverrideDetail
  property_count: 15
  slug: axonflow-override-detail
- name: OverrideSummary
  property_count: 15
  slug: axonflow-override-summary
- name: PendingApprovalsResponse
  property_count: 2
  slug: axonflow-pending-approvals-response
- name: PolicyEvaluationResult
  property_count: 14
  slug: axonflow-policy-evaluation-result
- name: PreCheckResponse
  property_count: 14
  slug: axonflow-pre-check-response
- name: ProviderStatusResponse
  property_count: 1
  slug: axonflow-provider-status-response
- name: RecordBiasRequest
  property_count: 10
  slug: axonflow-record-bias-request
- name: RecordVerificationResult
  property_count: 16
  slug: axonflow-record-verification-result
- name: SimulatePoliciesResponse
  property_count: 10
  slug: axonflow-simulate-policies-response
- name: StepGateResponse
  property_count: 16
  slug: axonflow-step-gate-response
- name: TestAgentRequest
  property_count: 2
  slug: axonflow-test-agent-request
- name: TestAgentResponse
  property_count: 5
  slug: axonflow-test-agent-response
- name: TestPolicyResponse
  property_count: 5
  slug: axonflow-test-policy-response
- name: TimelineEntry
  property_count: 8
  slug: axonflow-timeline-entry
- name: UpdateAssessmentRequest
  property_count: 11
  slug: axonflow-update-assessment-request
- name: UpdateConformityRequest
  property_count: 8
  slug: axonflow-update-conformity-request
- name: UpdateLLMProviderRequest
  property_count: 11
  slug: axonflow-update-llmprovider-request
- name: UpdateLLMRoutingRequest
  property_count: 1
  slug: axonflow-update-llmrouting-request
- name: UpdatePolicyRequest
  property_count: 9
  slug: axonflow-update-policy-request
- name: UpdateRegistryRequest
  property_count: 12
  slug: axonflow-update-registry-request
- name: UsageBreakdown
  property_count: 6
  slug: axonflow-usage-breakdown
- name: UsageSummary
  property_count: 8
  slug: axonflow-usage-summary
jsonld:
- class_count: 120
  name: Axonflow Context
  property_count: 405
  slug: axonflow-context
layout: provider
mcp_servers:
- description: Built-in MCP server of the self-hosted AxonFlow agent (gateway). It is served by every AxonFlow deployment at /api/v1/mcp-server as a single Streamable-HTTP JSON-RPC 2.0 endpoint (initialize, tools/li
  name: AxonFlow MCP Server
  slug: axonflow-mcp-server
modified: '2026-10-09'
name: AxonFlow
nav: Providers
network: true
overview: 'AxonFlow publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Agents API, Assessments API, Audit API, and 51 more. Tagged areas include Company, AI Governance, AI Agents, Policy Enforcement, and Audit Logging.


  The AxonFlow catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AxonFlow''s developer surface includes changelog, sandbox, authentication, getting-started guide, API reference, pricing, engineering blog, and 48 more developer resources.'
plans:
- name: AxonFlow Plans Pricing
  plan_count: 8
  slug: axonflow-plans-pricing
- name: AxonFlow Price Estimates
  plan_count: 0
  slug: axonflow-price-estimates
random_paper: 38
rate_limits:
- limit_count: 4
  name: AxonFlow Rate Limits
  slug: axonflow-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: AxonFlow — axonflow rules
  rule_count: 0
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 7
  slug: axonflow-axonflow-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: AxonFlow API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 3
  slug: axonflow-rules
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.32
  coverage:
    artifact_dirs: 42
    catalog_earned: 90.3
    catalog_earned_first_party: 24.0
    catalog_gap: 24.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 28.0
    contract_quality: 66.7
    developer_ergonomics: 66.9
    discoverability: 90.0
    operational_transparency: 64.3
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 54
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/axonflow/axonflow-2026-10-11T101252.png
security:
- kind: authentication
  name: AxonFlow Authentication
  slug: axonflow-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: AxonFlow Domain Security
  slug: axonflow-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: axonflow-explain-a-blocked-decision
  slug: axonflow-explain-a-blocked-decision
  url: https://artifacts.apis.io/axonflow/skills/axonflow-explain-a-blocked-decision.md
- name: axonflow-gateway-precheck-and-audit
  slug: axonflow-gateway-precheck-and-audit
  url: https://artifacts.apis.io/axonflow/skills/axonflow-gateway-precheck-and-audit.md
- name: axonflow-govern-mcp-tool-call
  slug: axonflow-govern-mcp-tool-call
  url: https://artifacts.apis.io/axonflow/skills/axonflow-govern-mcp-tool-call.md
- name: axonflow-governed-workflow-step-gates
  slug: axonflow-governed-workflow-step-gates
  url: https://artifacts.apis.io/axonflow/skills/axonflow-governed-workflow-step-gates.md
- name: axonflow-review-hitl-approval
  slug: axonflow-review-hitl-approval
  url: https://artifacts.apis.io/axonflow/skills/axonflow-review-hitl-approval.md
slug: axonflow
tags:
- Company
- AI Governance
- AI Agents
- Policy Enforcement
- Audit Logging
- Compliance
- MCP
- Open Source
website: https://docs.getaxonflow.com
---
