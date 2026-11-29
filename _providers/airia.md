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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: templated
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Remote, OAuth-protected MCP Gateway (Streamable HTTP) that aggregates the MCP servers, SpecLink-converted OpenAPI tools, Agent Skills repositories and Airia-deployed agents an administrator has approv
  name: Airia MCP Gateway
  slug: airia-mcp-gateway
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Agent API from Airia — 1 operation(s) for agent.
  name: Airia Agent API
  slug: airia-agent-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentAttributeAutoFill API from Airia — 1 operation(s) for agentattributeautofill.
  name: Airia Agent Attribute Auto Fill API
  slug: airia-agentattributeautofill-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentCard API from Airia — 2 operation(s) for agentcard.
  name: Airia Agent Card API
  slug: airia-agentcard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentDiscovery API from Airia — 1 operation(s) for agentdiscovery.
  name: Airia Agent Discovery API
  slug: airia-agentdiscovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentEvaluation API from Airia — 17 operation(s) for agentevaluation.
  name: Airia Agent Evaluation API
  slug: airia-agentevaluation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentEvaluationDataset API from Airia — 1 operation(s) for agentevaluationdataset.
  name: Airia Agent Evaluation Dataset API
  slug: airia-agentevaluationdataset-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentEventTrigger API from Airia — 7 operation(s) for agenteventtrigger.
  name: Airia Agent Event Trigger API
  slug: airia-agenteventtrigger-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentFeedback API from Airia — 2 operation(s) for agentfeedback.
  name: Airia Agent Feedback API
  slug: airia-agentfeedback-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentsConfig API from Airia — 2 operation(s) for agentsconfig.
  name: Airia Agents Config API
  slug: airia-agentsconfig-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentShareableLink API from Airia — 4 operation(s) for agentshareablelink.
  name: Airia Agent Shareable Link API
  slug: airia-agentshareablelink-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentSteps API from Airia — 4 operation(s) for agentsteps.
  name: Airia Agent Steps API
  slug: airia-agentsteps-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AgentTrigger API from Airia — 2 operation(s) for agenttrigger.
  name: Airia Agent Trigger API
  slug: airia-agenttrigger-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AiAssetMetadataAssignment API from Airia — 4 operation(s) for aiassetmetadataassignment.
  name: Airia AI Asset Metadata Assignment API
  slug: airia-aiassetmetadataassignment-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AiAssetMetadataDefinition API from Airia — 2 operation(s) for aiassetmetadatadefinition.
  name: Airia AI Asset Metadata Definition API
  slug: airia-aiassetmetadatadefinition-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AiAssets API from Airia — 12 operation(s) for aiassets.
  name: Airia AI Assets API
  slug: airia-aiassets-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Alert API from Airia — 11 operation(s) for alert.
  name: Airia Alert API
  slug: airia-alert-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Artifact API from Airia — 6 operation(s) for artifact.
  name: Airia Artifact API
  slug: airia-artifact-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AssessmentTemplates API from Airia — 7 operation(s) for assessmenttemplates.
  name: Airia Assessment Templates API
  slug: airia-assessmenttemplates-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AssetAssessments API from Airia — 5 operation(s) for assetassessments.
  name: Airia Asset Assessments API
  slug: airia-assetassessments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AssetDiscovery API from Airia — 1 operation(s) for assetdiscovery.
  name: Airia Asset Discovery API
  slug: airia-assetdiscovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Assistants API from Airia — 2 operation(s) for assistants.
  name: Airia Assistants API
  slug: airia-assistants-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Attachments API from Airia — 5 operation(s) for attachments.
  name: Airia Attachments API
  slug: airia-attachments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The AttackPaths API from Airia — 5 operation(s) for attackpaths.
  name: Airia Attack Paths API
  slug: airia-attackpaths-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The BillingExecutions API from Airia — 3 operation(s) for billingexecutions.
  name: Airia Billing Executions API
  slug: airia-billingexecutions-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Branding API from Airia — 1 operation(s) for branding.
  name: Airia Branding API
  slug: airia-branding-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The BudgetEvaluationFeed API from Airia — 3 operation(s) for budgetevaluationfeed.
  name: Airia Budget Evaluation Feed API
  slug: airia-budgetevaluationfeed-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The BuildWithAiSeeding API from Airia — 6 operation(s) for buildwithaiseeding.
  name: Airia Build With AI Seeding API
  slug: airia-buildwithaiseeding-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ChangeRequestGroups API from Airia — 4 operation(s) for changerequestgroups.
  name: Airia Change Request Groups API
  slug: airia-changerequestgroups-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ChangeScenarios API from Airia — 12 operation(s) for changescenarios.
  name: Airia Change Scenarios API
  slug: airia-changescenarios-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ChatSpaces API from Airia — 19 operation(s) for chatspaces.
  name: Airia Chat Spaces API
  slug: airia-chatspaces-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Classification API from Airia — 2 operation(s) for classification.
  name: Airia Classification API
  slug: airia-classification-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ClassificationAssignment API from Airia — 3 operation(s) for classificationassignment.
  name: Airia Classification Assignment API
  slug: airia-classificationassignment-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ClassificationLabel API from Airia — 2 operation(s) for classificationlabel.
  name: Airia Classification Label API
  slug: airia-classificationlabel-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ClaudeCodeOtelIngest API from Airia — 3 operation(s) for claudecodeotelingest.
  name: Airia Claude Code Otel Ingest API
  slug: airia-claudecodeotelingest-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CodeScanner API from Airia — 8 operation(s) for codescanner.
  name: Airia Code Scanner API
  slug: airia-codescanner-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ComingSoonInterest API from Airia — 1 operation(s) for comingsooninterest.
  name: Airia Coming Soon Interest API
  slug: airia-comingsooninterest-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Communities API from Airia — 14 operation(s) for communities.
  name: Airia Communities API
  slug: airia-communities-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CommunityShare API from Airia — 1 operation(s) for communityshare.
  name: Airia Community Share API
  slug: airia-communityshare-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CommunitySubmission API from Airia — 4 operation(s) for communitysubmission.
  name: Airia Community Submission API
  slug: airia-communitysubmission-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Configurations API from Airia — 7 operation(s) for configurations.
  name: Airia Configurations API
  slug: airia-configurations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Constraint API from Airia — 3 operation(s) for constraint.
  name: Airia Constraint API
  slug: airia-constraint-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Conversations API from Airia — 17 operation(s) for conversations.
  name: Airia Conversations API
  slug: airia-conversations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Convert API from Airia — 2 operation(s) for convert.
  name: Airia Convert API
  slug: airia-convert-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The CopilotStudioThreatDetection API from Airia — 2 operation(s) for copilotstudiothreatdetection.
  name: Airia Copilot Studio Threat Detection API
  slug: airia-copilotstudiothreatdetection-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Dashboard API from Airia — 4 operation(s) for dashboard.
  name: Airia Dashboard API
  slug: airia-dashboard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DataRetentionSettings API from Airia — 1 operation(s) for dataretentionsettings.
  name: Airia Data Retention Settings API
  slug: airia-dataretentionsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DataVectorSearch API from Airia — 3 operation(s) for datavectorsearch.
  name: Airia Data Vector Search API
  slug: airia-datavectorsearch-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DefaultApproverConfiguration API from Airia — 1 operation(s) for defaultapproverconfiguration.
  name: Airia Default Approver Configuration API
  slug: airia-defaultapproverconfiguration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Department API from Airia — 3 operation(s) for department.
  name: Airia Department API
  slug: airia-department-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Deployments API from Airia — 19 operation(s) for deployments.
  name: Airia Deployments API
  slug: airia-deployments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DeploymentSchedule API from Airia — 7 operation(s) for deploymentschedule.
  name: Airia Deployment Schedule API
  slug: airia-deploymentschedule-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Disclosure API from Airia — 1 operation(s) for disclosure.
  name: Airia Disclosure API
  slug: airia-disclosure-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DisclosureTemplate API from Airia — 3 operation(s) for disclosuretemplate.
  name: Airia Disclosure Template API
  slug: airia-disclosuretemplate-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryAssetActions API from Airia — 2 operation(s) for discoveryassetactions.
  name: Airia Discovery Asset Actions API
  slug: airia-discoveryassetactions-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryDashboard API from Airia — 7 operation(s) for discoverydashboard.
  name: Airia Discovery Dashboard API
  slug: airia-discoverydashboard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryInsights API from Airia — 14 operation(s) for discoveryinsights.
  name: Airia Discovery Insights API
  slug: airia-discoveryinsights-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryPeople API from Airia — 10 operation(s) for discoverypeople.
  name: Airia Discovery People API
  slug: airia-discoverypeople-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The DiscoveryReportsBoardDeck API from Airia — 2 operation(s) for discoveryreportsboarddeck.
  name: Airia Discovery Reports Board Deck API
  slug: airia-discoveryreportsboarddeck-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Email API from Airia — 1 operation(s) for email.
  name: Airia Email API
  slug: airia-email-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Endpoints API from Airia — 8 operation(s) for endpoints.
  name: Airia Endpoints API
  slug: airia-endpoints-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The EnterpriseSearchSeeding API from Airia — 9 operation(s) for enterprisesearchseeding.
  name: Airia Enterprise Search Seeding API
  slug: airia-enterprisesearchseeding-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Experiences API from Airia — 8 operation(s) for experiences.
  name: Airia Experiences API
  slug: airia-experiences-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ExternalAgentDiscovery API from Airia — 1 operation(s) for externalagentdiscovery.
  name: Airia External Agent Discovery API
  slug: airia-externalagentdiscovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ExternalIdentityProviders API from Airia — 2 operation(s) for externalidentityproviders.
  name: Airia External Identity Providers API
  slug: airia-externalidentityproviders-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ExternalOtelMonitoring API from Airia — 12 operation(s) for externalotelmonitoring.
  name: Airia External Otel Monitoring API
  slug: airia-externalotelmonitoring-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Feed API from Airia — 2 operation(s) for feed.
  name: Airia Feed API
  slug: airia-feed-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The FilePicker API from Airia — 2 operation(s) for filepicker.
  name: Airia File Picker API
  slug: airia-filepicker-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Files API from Airia — 1 operation(s) for files.
  name: Airia Files API
  slug: airia-files-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Frameworks API from Airia — 4 operation(s) for frameworks.
  name: Airia Frameworks API
  slug: airia-frameworks-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GatewayApiKey API from Airia — 5 operation(s) for gatewayapikey.
  name: Airia Gateway API Key API
  slug: airia-gatewayapikey-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GatewayConfiguration API from Airia — 17 operation(s) for gatewayconfiguration.
  name: Airia Gateway Configuration API
  slug: airia-gatewayconfiguration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GatewayUsage API from Airia — 4 operation(s) for gatewayusage.
  name: Airia Gateway Usage API
  slug: airia-gatewayusage-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Generate API from Airia — 2 operation(s) for generate.
  name: Airia Generate API
  slug: airia-generate-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceAgents API from Airia — 2 operation(s) for governanceagents.
  name: Airia Governance Agents API
  slug: airia-governanceagents-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceDashboard API from Airia — 8 operation(s) for governancedashboard.
  name: Airia Governance Dashboard API
  slug: airia-governancedashboard-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceInstances API from Airia — 27 operation(s) for governanceinstances.
  name: Airia Governance Instances API
  slug: airia-governanceinstances-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceManagement API from Airia — 1 operation(s) for governancemanagement.
  name: Airia Governance Management API
  slug: airia-governancemanagement-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceRecovery API from Airia — 1 operation(s) for governancerecovery.
  name: Airia Governance Recovery API
  slug: airia-governancerecovery-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The GovernanceWorkflows API from Airia — 16 operation(s) for governanceworkflows.
  name: Airia Governance Workflows API
  slug: airia-governanceworkflows-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Graphs API from Airia — 5 operation(s) for graphs.
  name: Airia Graphs API
  slug: airia-graphs-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Groups API from Airia — 7 operation(s) for groups.
  name: Airia Groups API
  slug: airia-groups-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Guardrail API from Airia — 4 operation(s) for guardrail.
  name: Airia Guardrail API
  slug: airia-guardrail-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The HubSpotAuth API from Airia — 3 operation(s) for hubspotauth.
  name: Airia Hub Spot Auth API
  slug: airia-hubspotauth-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Impersonation API from Airia — 1 operation(s) for impersonation.
  name: Airia Impersonation API
  slug: airia-impersonation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The InternalApplication API from Airia — 3 operation(s) for internalapplication.
  name: Airia Internal Application API
  slug: airia-internalapplication-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Job API from Airia — 2 operation(s) for job.
  name: Airia Job API
  slug: airia-job-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The JobOrchestration API from Airia — 11 operation(s) for joborchestration.
  name: Airia Job Orchestration API
  slug: airia-joborchestration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Jwks API from Airia — 1 operation(s) for jwks.
  name: Airia Jwks API
  slug: airia-jwks-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The KeycloakWebhook API from Airia — 1 operation(s) for keycloakwebhook.
  name: Airia Keycloak Webhook API
  slug: airia-keycloakwebhook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Library API from Airia — 16 operation(s) for library.
  name: Airia Library API
  slug: airia-library-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The LocalApps API from Airia — 2 operation(s) for localapps.
  name: Airia Local Apps API
  slug: airia-localapps-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MailConnector API from Airia — 1 operation(s) for mailconnector.
  name: Airia Mail Connector API
  slug: airia-mailconnector-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The McpDeployments API from Airia — 6 operation(s) for mcpdeployments.
  name: Airia MCP Deployments API
  slug: airia-mcpdeployments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The McpLibraries API from Airia — 1 operation(s) for mcplibraries.
  name: Airia MCP Libraries API
  slug: airia-mcplibraries-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MdmEnrollment API from Airia — 1 operation(s) for mdmenrollment.
  name: Airia Mdm Enrollment API
  slug: airia-mdmenrollment-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Memory API from Airia — 6 operation(s) for memory.
  name: Airia Memory API
  slug: airia-memory-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MicrosoftSentinelPlaybook API from Airia — 3 operation(s) for microsoftsentinelplaybook.
  name: Airia Microsoft Sentinel Playbook API
  slug: airia-microsoftsentinelplaybook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MigrationJob API from Airia — 1 operation(s) for migrationjob.
  name: Airia Migration Job API
  slug: airia-migrationjob-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MitigationCapability API from Airia — 1 operation(s) for mitigationcapability.
  name: Airia Mitigation Capability API
  slug: airia-mitigationcapability-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The MitigationDefinition API from Airia — 1 operation(s) for mitigationdefinition.
  name: Airia Mitigation Definition API
  slug: airia-mitigationdefinition-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ModelResiliency API from Airia — 4 operation(s) for modelresiliency.
  name: Airia Model Resiliency API
  slug: airia-modelresiliency-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The NonAiriaAiAsset API from Airia — 5 operation(s) for nonairiaaiasset.
  name: Airia Non Airia AI Asset API
  slug: airia-nonairiaaiasset-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The OAuth API from Airia — 22 operation(s) for oauth.
  name: Airia OAuth API
  slug: airia-oauth-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Organizations API from Airia — 2 operation(s) for organizations.
  name: Airia Organizations API
  slug: airia-organizations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The OutboundWebhookSubscription API from Airia — 4 operation(s) for outboundwebhooksubscription.
  name: Airia Outbound Webhook Subscription API
  slug: airia-outboundwebhooksubscription-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PasskeyNudgeSettings API from Airia — 2 operation(s) for passkeynudgesettings.
  name: Airia Passkey Nudge Settings API
  slug: airia-passkeynudgesettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineExecution API from Airia — 16 operation(s) for pipelineexecution.
  name: Airia Pipeline Execution API
  slug: airia-pipelineexecution-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineExecutionLogs API from Airia — 2 operation(s) for pipelineexecutionlogs.
  name: Airia Pipeline Execution Logs API
  slug: airia-pipelineexecutionlogs-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineExecutionMetrics API from Airia — 6 operation(s) for pipelineexecutionmetrics.
  name: Airia Pipeline Execution Metrics API
  slug: airia-pipelineexecutionmetrics-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineImport API from Airia — 7 operation(s) for pipelineimport.
  name: Airia Pipeline Import API
  slug: airia-pipelineimport-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelinesConfig API from Airia — 23 operation(s) for pipelinesconfig.
  name: Airia Pipelines Config API
  slug: airia-pipelinesconfig-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PipelineVersion API from Airia — 11 operation(s) for pipelineversion.
  name: Airia Pipeline Version API
  slug: airia-pipelineversion-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PointOfUseDisclosure API from Airia — 6 operation(s) for pointofusedisclosure.
  name: Airia Point Of Use Disclosure API
  slug: airia-pointofusedisclosure-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PolicyAdmin API from Airia — 1 operation(s) for policyadmin.
  name: Airia Policy Admin API
  slug: airia-policyadmin-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Profile API from Airia — 3 operation(s) for profile.
  name: Airia Profile API
  slug: airia-profile-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Project API from Airia — 13 operation(s) for project.
  name: Airia Project API
  slug: airia-project-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ProjectGraph API from Airia — 4 operation(s) for projectgraph.
  name: Airia Project Graph API
  slug: airia-projectgraph-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Prompts API from Airia — 3 operation(s) for prompts.
  name: Airia Prompts API
  slug: airia-prompts-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PromptVersion API from Airia — 2 operation(s) for promptversion.
  name: Airia Prompt Version API
  slug: airia-promptversion-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PublicGovernance API from Airia — 2 operation(s) for publicgovernance.
  name: Airia Public Governance API
  slug: airia-publicgovernance-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The PythonExecution API from Airia — 2 operation(s) for pythonexecution.
  name: Airia Python Execution API
  slug: airia-pythonexecution-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RecallWebhook API from Airia — 1 operation(s) for recallwebhook.
  name: Airia Recall Webhook API
  slug: airia-recallwebhook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Recommendations API from Airia — 2 operation(s) for recommendations.
  name: Airia Recommendations API
  slug: airia-recommendations-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ReconciledSpend API from Airia — 1 operation(s) for reconciledspend.
  name: Airia Reconciled Spend API
  slug: airia-reconciledspend-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingAttackLibrary API from Airia — 5 operation(s) for redteamingattacklibrary.
  name: Airia Red Teaming Attack Library API
  slug: airia-redteamingattacklibrary-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingCampaign API from Airia — 12 operation(s) for redteamingcampaign.
  name: Airia Red Teaming Campaign API
  slug: airia-redteamingcampaign-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingCampaignResults API from Airia — 6 operation(s) for redteamingcampaignresults.
  name: Airia Red Teaming Campaign Results API
  slug: airia-redteamingcampaignresults-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingCostEstimation API from Airia — 2 operation(s) for redteamingcostestimation.
  name: Airia Red Teaming Cost Estimation API
  slug: airia-redteamingcostestimation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingDatasetGeneration API from Airia — 4 operation(s) for redteamingdatasetgeneration.
  name: Airia Red Teaming Dataset Generation API
  slug: airia-redteamingdatasetgeneration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingEvaluation API from Airia — 10 operation(s) for redteamingevaluation.
  name: Airia Red Teaming Evaluation API
  slug: airia-redteamingevaluation-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RedTeamingToolAnalysis API from Airia — 2 operation(s) for redteamingtoolanalysis.
  name: Airia Red Teaming Tool Analysis API
  slug: airia-redteamingtoolanalysis-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ReplaceVariables API from Airia — 1 operation(s) for replacevariables.
  name: Airia Replace Variables API
  slug: airia-replacevariables-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskArtifact API from Airia — 3 operation(s) for riskartifact.
  name: Airia Risk Artifact API
  slug: airia-riskartifact-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskControls API from Airia — 3 operation(s) for riskcontrols.
  name: Airia Risk Controls API
  slug: airia-riskcontrols-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskDomain API from Airia — 4 operation(s) for riskdomain.
  name: Airia Risk Domain API
  slug: airia-riskdomain-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskRegistry API from Airia — 19 operation(s) for riskregistry.
  name: Airia Risk Registry API
  slug: airia-riskregistry-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The RiskToleranceConfiguration API from Airia — 3 operation(s) for risktoleranceconfiguration.
  name: Airia Risk Tolerance Configuration API
  slug: airia-risktoleranceconfiguration-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Roles API from Airia — 6 operation(s) for roles.
  name: Airia Roles API
  slug: airia-roles-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Runbooks API from Airia — 7 operation(s) for runbooks.
  name: Airia Runbooks API
  slug: airia-runbooks-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Scim API from Airia — 3 operation(s) for scim.
  name: Airia SCIM API
  slug: airia-scim-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ScimAuthorization API from Airia — 1 operation(s) for scimauthorization.
  name: Airia SCIM Authorization API
  slug: airia-scimauthorization-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Security API from Airia — 11 operation(s) for security.
  name: Airia Security API
  slug: airia-security-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SecurityCenter API from Airia — 1 operation(s) for securitycenter.
  name: Airia Security Center API
  slug: airia-securitycenter-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ShadowAi API from Airia — 7 operation(s) for shadowai.
  name: Airia Shadow AI API
  slug: airia-shadowai-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ShadowAiEvents API from Airia — 5 operation(s) for shadowaievents.
  name: Airia Shadow AI Events API
  slug: airia-shadowaievents-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SkillsRepositories API from Airia — 11 operation(s) for skillsrepositories.
  name: Airia Skills Repositories API
  slug: airia-skillsrepositories-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SmartScan API from Airia — 13 operation(s) for smartscan.
  name: Airia Smart Scan API
  slug: airia-smartscan-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SmartScanTemplate API from Airia — 4 operation(s) for smartscantemplate.
  name: Airia Smart Scan Template API
  slug: airia-smartscantemplate-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SpendAttributionLicenses API from Airia — 9 operation(s) for spendattributionlicenses.
  name: Airia Spend Attribution Licenses API
  slug: airia-spendattributionlicenses-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Spm API from Airia — 49 operation(s) for spm.
  name: Airia Spm API
  slug: airia-spm-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SqlDocuments API from Airia — 3 operation(s) for sqldocuments.
  name: Airia Sql Documents API
  slug: airia-sqldocuments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The StepExecution API from Airia — 2 operation(s) for stepexecution.
  name: Airia Step Execution API
  slug: airia-stepexecution-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Store API from Airia — 17 operation(s) for store.
  name: Airia Store API
  slug: airia-store-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The SystemAgentSettings API from Airia — 24 operation(s) for systemagentsettings.
  name: Airia System Agent Settings API
  slug: airia-systemagentsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The TenantImages API from Airia — 3 operation(s) for tenantimages.
  name: Airia Tenant Images API
  slug: airia-tenantimages-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The TenantPermissions API from Airia — 2 operation(s) for tenantpermissions.
  name: Airia Tenant Permissions API
  slug: airia-tenantpermissions-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Tenants API from Airia — 2 operation(s) for tenants.
  name: Airia Tenants API
  slug: airia-tenants-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The ThreatDetectionEvents API from Airia — 2 operation(s) for threatdetectionevents.
  name: Airia Threat Detection Events API
  slug: airia-threatdetectionevents-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Tools API from Airia — 9 operation(s) for tools.
  name: Airia Tools API
  slug: airia-tools-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Tutorials API from Airia — 2 operation(s) for tutorials.
  name: Airia Tutorials API
  slug: airia-tutorials-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCase API from Airia — 37 operation(s) for usecase.
  name: Airia Use Case API
  slug: airia-usecase-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseAssessments API from Airia — 5 operation(s) for usecaseassessments.
  name: Airia Use Case Assessments API
  slug: airia-usecaseassessments-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseAutofill API from Airia — 2 operation(s) for usecaseautofill.
  name: Airia Use Case Autofill API
  slug: airia-usecaseautofill-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseRiskAnalysis API from Airia — 4 operation(s) for usecaseriskanalysis.
  name: Airia Use Case Risk Analysis API
  slug: airia-usecaseriskanalysis-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UsecaseRiskClassification API from Airia — 1 operation(s) for usecaseriskclassification.
  name: Airia Usecase Risk Classification API
  slug: airia-usecaseriskclassification-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseRiskClassifications API from Airia — 2 operation(s) for usecaseriskclassifications.
  name: Airia Use Case Risk Classifications API
  slug: airia-usecaseriskclassifications-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UseCaseScenarios API from Airia — 1 operation(s) for usecasescenarios.
  name: Airia Use Case Scenarios API
  slug: airia-usecasescenarios-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAgreementSettings API from Airia — 1 operation(s) for useragreementsettings.
  name: Airia User Agreement Settings API
  slug: airia-useragreementsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAlertSettings API from Airia — 1 operation(s) for useralertsettings.
  name: Airia User Alert Settings API
  slug: airia-useralertsettings-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAttributes API from Airia — 10 operation(s) for userattributes.
  name: Airia User Attributes API
  slug: airia-userattributes-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserAvatars API from Airia — 3 operation(s) for useravatars.
  name: Airia User Avatars API
  slug: airia-useravatars-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserOAuthProvider API from Airia — 1 operation(s) for useroauthprovider.
  name: Airia User O Auth Provider API
  slug: airia-useroauthprovider-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserPrompts API from Airia — 4 operation(s) for userprompts.
  name: Airia User Prompts API
  slug: airia-userprompts-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Users API from Airia — 21 operation(s) for users.
  name: Airia Users API
  slug: airia-users-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserStoreFiles API from Airia — 5 operation(s) for userstorefiles.
  name: Airia User Store Files API
  slug: airia-userstorefiles-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The UserTask API from Airia — 9 operation(s) for usertask.
  name: Airia User Task API
  slug: airia-usertask-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The VoiceChat API from Airia — 1 operation(s) for voicechat.
  name: Airia Voice Chat API
  slug: airia-voicechat-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The Webhook API from Airia — 1 operation(s) for webhook.
  name: Airia Webhook API
  slug: airia-webhook-api
- baseURL: https://api.airia.ai
  baseurl_source: declared
  description: The WorkflowBranchActivations API from Airia — 2 operation(s) for workflowbranchactivations.
  name: Airia Workflow Branch Activations API
  slug: airia-workflowbranchactivations-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Audit Log API from Airia — 5 operation(s) for audit log.
  name: Airia Audit Log API
  slug: airia-audit-log-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Cloud Connectors API from Airia — 19 operation(s) for cloud connectors.
  name: Airia Cloud Connectors API
  slug: airia-cloud-connectors-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Custom Roles API from Airia — 7 operation(s) for custom roles.
  name: Airia Custom Roles API
  slug: airia-custom-roles-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Financial Transactions API from Airia — 3 operation(s) for financial transactions.
  name: Airia Financial Transactions API
  slug: airia-financial-transactions-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The MCP Servers API from Airia — 2 operation(s) for mcp servers.
  name: Airia MCP Servers API
  slug: airia-mcp-servers-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Service Discovery API from Airia — 1 operation(s) for service discovery.
  name: Airia Service Discovery API
  slug: airia-service-discovery-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Text To Speech API from Airia — 2 operation(s) for text to speech.
  name: Airia Text To Speech API
  slug: airia-text-to-speech-api
- baseURL: https://mcp-gateway.airia.ai
  baseurl_source: declared
  description: The Webhook Configuration API from Airia — 3 operation(s) for webhook configuration.
  name: Airia Webhook Configuration API
  slug: airia-webhook-configuration-api
artifact_total: 201
asyncapis:
- description: ''
  name: Airia Webhooks
  slug: airia-webhooks
common:
- group: other
  href: https://artifacts.apis.io/airia/capabilities/airia-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/airia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/airia/overlays/airia-web-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airia-web-apis-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://airia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://airia.ai/docs/developers-hub/capabilities/intro
- group: docs
  title: ''
  type: Documentation
  url: https://airia.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.airia.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://airia.ai/docs/home/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://airia.ai/docs/contact-us/support
- group: company
  title: ''
  type: Blog
  url: https://airia.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://airia.com/category/airia-news/
- group: other
  title: ''
  type: Leadership
  url: https://airia.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://airia.ai/docs/build/interface-options/usage_limits
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airia.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airia.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.airia.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airia-enterprise-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Airia_AI
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AiriaLLC
- group: agent
  href: https://artifacts.apis.io/airia/llms/airia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airia-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://airia.ai/docs/llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://airia.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/airia/well-known/airia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airia-well-known.yml
- group: build
  href: https://artifacts.apis.io/airia/packages/airia-packages.yml
  title: ''
  type: Packages
  url: packages/airia-packages.yml
- group: build
  href: https://artifacts.apis.io/airia/packages/airia-packages.yml
  title: ''
  type: SDKs
  url: packages/airia-packages.yml
- group: design
  href: https://artifacts.apis.io/airia/lifecycle/airia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/airia/lifecycle/airia-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/airia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/airia/conformance/airia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airia-conformance.yml
- group: operate
  href: https://artifacts.apis.io/airia/rate-limits/airia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airia/plans/airia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/airia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/airia/security/airia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airia-domain-security.yml
- group: design
  href: https://artifacts.apis.io/airia/asyncapi/airia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airia-webhooks.yml
- group: design
  href: https://artifacts.apis.io/airia/errors/airia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airia-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/airia/authentication/airia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airia-authentication.yml
- group: design
  href: https://artifacts.apis.io/airia/conventions/airia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airia-conventions.yml
- group: other
  title: ''
  type: DataResidency
  url: https://airia.ai/docs/developers-hub/capabilities/data-residency
- group: other
  href: https://artifacts.apis.io/airia/regulatory/airia-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/airia-regulatory-posture.yml
- group: auth
  href: https://artifacts.apis.io/airia/scopes/airia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airia-scopes.yml
- group: start
  title: ''
  type: SignUp
  url: https://airia.com/creator-signup/
- group: other
  href: https://artifacts.apis.io/airia/privacy/airia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airia/compliance/airia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/airia-compliance.yml
created: '2026-09-19'
description: 'Airia (Airia LLC, Atlanta) is an enterprise AI orchestration, security and governance platform: a no-code/low-code/pro-code agent builder, a model routing and cost gateway, an MCP Gateway that fronts 1,000+ app connectors and turns hosted OpenAPI specs and Agent Skills repositories into governed MCP tools, plus AI discovery (shadow-AI inventory), red teaming, guardrails, risk registry and use-case governance. The platform is driven by the Airia Web APIs at api.airia.ai (OpenAPI 3.0, 1,299 operations, X-API-Key auth), a Python SDK on PyPI, and a remote OAuth-protected MCP Gateway at mcp-gateway.airia.ai.'
finops:
- has_sources: true
  method: derived
  name: Airia Finops
  primary_unit: ''
  service_category: ''
  slug: airia-finops
  template: true
image: https://airia.com/images/wp-content/uploads/2026/02/home-header-bg.jpg
layout: provider
mcp_servers:
- description: Airia operates a remote MCP Gateway as a first-class product surface, not a single fixed server. An administrator composes a Gateway from approved MCP servers (a catalogue of app connectors), SpecLink
  name: Airia MCP Gateway
  slug: airia-mcp-gateway
modified: '2026-09-19'
name: Airia
nav: Providers
network: true
overview: 'Airia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 188 APIs, including Agent API, Agent Attribute Auto Fill API, Agent Card API, and 185 more. Tagged areas include Company, Enterprise AI, AI Agents, AI Governance, and AI Security.


  The Airia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Airia''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, YouTube channel, and 34 more developer resources.'
plans:
- name: Airia Plans Pricing
  plan_count: 3
  slug: airia-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Airia Rate Limits
  slug: airia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Airia API Rules
  rule_count: 42
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 6
  slug: airia-rules
scopes:
- name: Airia Scopes
  scope_count: 15
  slug: airia-scopes
  summary_line: 15 scopes
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 56.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.64
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 66.1
    discoverability: 71.7
    operational_transparency: 61.9
  previous_composite: 63.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 187
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/airia/airia-2026-10-11T093410.png
security:
- kind: authentication
  name: Airia Authentication
  slug: airia-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Airia Domain Security
  slug: airia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Airia Trust Center
  slug: airia-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: airia-connect-an-mcp-gateway
  slug: airia-connect-an-mcp-gateway
- name: airia-inventory-shadow-ai
  slug: airia-inventory-shadow-ai
- name: airia-run-an-agent
  slug: airia-run-an-agent
slug: airia
tags:
- Company
- Enterprise AI
- AI Agents
- AI Governance
- AI Security
- MCP
- MCP Gateway
- Agent Orchestration
- LLM Gateway
- AI Discovery
- Red Teaming
- Guardrails
- Knowledge Retrieval
- RAG
- Agent-Native
website: https://airia.com/
---
