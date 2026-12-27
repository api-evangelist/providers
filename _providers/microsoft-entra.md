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
  band_gated_from: agent-native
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1178
  human_in_the_loop: 14
  name: Microsoft Entra Agentic Access
  operation_count: 2756
  slug: microsoft-entra-agentic-access
  summary_line: 2756 operations · 1178 acting · 14 human-in-the-loop
api_count: 1
apis:
- description: API for identity risk detection, investigation, and remediation.
  name: Microsoft Entra ID Protection API
  slug: id-protection
- description: API for managing conditional access policies and controls.
  name: Microsoft Entra Conditional Access API
  slug: conditional-access
- description: API for managing privileged access and just-in-time administration.
  name: Microsoft Entra Privileged Identity Management API
  slug: pim
- description: API for issuing and verifying decentralized identity credentials.
  name: Microsoft Entra Verified ID API
  slug: verified-id
- description: API for managing customer and partner identity and access management.
  name: Microsoft Entra External ID API
  slug: external-id
- description: API for managing identity governance including access reviews, entitlement management, and lifecycle workflows to ensure the right people have the right access at the right time.
  name: Microsoft Entra ID Governance API
  slug: id-governance
- description: API for registering, configuring, and managing applications and service principals in Microsoft Entra ID.
  name: Microsoft Entra Application Management API
  slug: application-management
- description: API for managing user authentication methods including FIDO2 security keys, passwordless phone sign-in, Microsoft Authenticator, and MFA registration.
  name: Microsoft Entra Authentication Methods API
  slug: authentication-methods
- description: API for managing and securing identities for software workloads such as applications, services, scripts, and containers.
  name: Microsoft Entra Workload ID API
  slug: workload-id
- description: API for automating user provisioning and deprovisioning using SCIM protocol, including API-driven inbound provisioning from any system of record.
  name: Microsoft Entra Provisioning API
  slug: provisioning
- description: API for managing Microsoft Entra Internet Access and Microsoft Entra Private Access, providing identity-centric secure web gateway and zero-trust network access.
  name: Microsoft Entra Global Secure Access API
  slug: global-secure-access
- description: API endpoints for OAuth 2.0, OpenID Connect, and SAML authentication protocols enabling application integration with Microsoft Entra ID.
  name: Microsoft Identity Platform API
  slug: identity-platform
- description: Hosted (preview) Model Context Protocol server that lets AI agents query enterprise data in a Microsoft Entra tenant in natural language, translating requests into read-only Microsoft Graph calls unde
  name: Microsoft MCP Server for Enterprise
  slug: mcp-server-for-enterprise
- description: API for creating, securing, and monitoring AI agent identities, providing authentication, authorization, and lifecycle management for AI agents.
  name: Microsoft Entra Agent ID API
  slug: agent-id
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The auditLogs.auditLogRoot API from Microsoft Entra — 1 operation(s) for auditlogs.auditlogroot.
  name: Microsoft Entra Audit Logs.audit Log Root API
  phrasing_intents:
  - id: auditLogs.auditLogRoot.GetAuditLogRoot
    intent: Get the audit log root
    question: What audit log entries are available in Entra ID?
  - id: auditLogs.auditLogRoot.UpdateAuditLogRoot
    intent: Update the audit log root
    question: Can I change the audit log root to point at a different directory audit?
  phrasing_ops: 2
  slug: microsoft-entra-auditlogs-auditlogroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The auditLogs.directoryAudit API from Microsoft Entra — 3 operation(s) for auditlogs.directoryaudit.
  name: Microsoft Entra Audit Logs.directory Audit API
  phrasing_intents:
  - id: auditLogs.ListDirectoryAudits
    intent: List directory audit logs
    question: Who changed a user's password in my Entra tenant?
  - id: auditLogs.CreateDirectoryAudits
    intent: Create a directory audit log entry
    question: Can I add a fake audit log entry for testing?
  - id: auditLogs.GetDirectoryAudits
    intent: Get a directory audit log entry
    question: What happened in a specific directory audit log entry?
  - id: auditLogs.UpdateDirectoryAudits
    intent: Update a directory audit log entry
    question: Can I correct a directory audit log entry after it was logged?
  - id: auditLogs.DeleteDirectoryAudits
    intent: Delete a directory audit log entry
    question: Can I remove a directory audit log entry?
  - id: auditLogs.directoryAudits.GetCount-fedb
    intent: Count directory audit logs
    question: How many directory audit log entries exist?
  phrasing_ops: 6
  slug: microsoft-entra-auditlogs-directoryaudit-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The auditLogs.provisioningObjectSummary API from Microsoft Entra — 3 operation(s) for auditlogs.provisioningobjectsummary.
  name: Microsoft Entra Audit Logs.provisioning Object Summary API
  phrasing_intents:
  - id: auditLogs.ListProvisioning
    intent: List provisioning activity summary events
    question: What provisioning actions has my Entra tenant recorded?
  - id: auditLogs.CreateProvisioning
    intent: Record a provisioning activity summary event
    question: How do I log a provisioning action for audit purposes?
  - id: auditLogs.GetProvisioning
    intent: Get a provisioning activity summary event
    question: What happened in a specific provisioning cycle?
  - id: auditLogs.UpdateProvisioning
    intent: Update a provisioning activity summary event
    question: Can I correct the status of a provisioning summary event?
  - id: auditLogs.DeleteProvisioning
    intent: Delete a provisioning activity summary event
    question: Can I remove a provisioning summary event from the audit log?
  - id: auditLogs.provisioning.GetCount-2f99
    intent: Count provisioning activity summary events
    question: How many provisioning summary events exist?
  phrasing_ops: 6
  slug: microsoft-entra-auditlogs-provisioningobjectsummary-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The auditLogs.signIn API from Microsoft Entra — 6 operation(s) for auditlogs.signin.
  name: Microsoft Entra Audit Logs.sign In API
  phrasing_intents:
  - id: auditLogs.ListSignIns
    intent: List sign-in events
    question: Who signed in to the tenant recently?
  - id: auditLogs.CreateSignIns
    intent: Record a sign-in event
    question: Can I push a fake sign-in event into the audit logs?
  - id: auditLogs.GetSignIns
    intent: Get a sign-in event
    question: What happened in a specific sign-in event?
  - id: auditLogs.UpdateSignIns
    intent: Update a sign-in event
    question: Can I change the status of a sign-in event?
  - id: auditLogs.DeleteSignIns
    intent: Delete a sign-in event
    question: Can I remove a sign-in event from the audit logs?
  - id: auditLogs.signIns.GetCount-9ee4
    intent: Count sign-ins
    question: How many sign-ins has the tenant had?
  - id: auditLogs.signIns.confirmCompromised
    intent: Mark sign-ins as risky
    question: Can I mark flagged sign-ins as actually risky?
  - id: auditLogs.signIns.confirmSafe
    intent: Mark sign-ins as safe
    question: Can I mark a risky sign-in as safe?
  phrasing_ops: 9
  slug: microsoft-entra-auditlogs-signin-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The copilot.copilotReportRoot API from Microsoft Entra — 4 operation(s) for copilot.copilotreportroot.
  name: Microsoft Entra Copilot.copilot Report Root API
  phrasing_intents:
  - id: copilot.GetReports
    intent: List Copilot usage reports
    question: What Copilot usage reports are available?
  - id: copilot.UpdateReports
    intent: Update Copilot reports
    question: Can I update the Copilot reports navigation property?
  - id: copilot.DeleteReports
    intent: Delete Copilot reports
    question: Can I delete Copilot usage reports?
  - id: copilot.reports.getMicrosoft365CopilotUsageUserDetail
    intent: Get Copilot user usage detail
    question: How many Copilot users are active each day?
  - id: copilot.reports.getMicrosoft365CopilotUserCountSummary
    intent: Summarize Copilot user counts
    question: How many Copilot users do we have in total?
  - id: copilot.reports.getMicrosoft365CopilotUserCountTrend
    intent: Show Copilot user count trend
    question: Is Copilot user adoption growing over time?
  phrasing_ops: 6
  slug: microsoft-entra-copilot-copilotreportroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The deviceManagement.deviceManagementReports API from Microsoft Entra — 23 operation(s) for devicemanagement.devicemanagementreports.
  name: Microsoft Entra Device Management.device Management Reports API
  phrasing_intents:
  - id: deviceManagement.GetReports
    intent: Get the device management reports container
    question: Where are the device management reports endpoint and export jobs?
  - id: deviceManagement.UpdateReports
    intent: Update report settings
    question: How do I change the settings of device management reports through the API?
  - id: deviceManagement.DeleteReports
    intent: Delete the device management reports container
    question: Can I delete the device management reports navigation property?
  - id: deviceManagement.reports.ListExportJobs
    intent: List device management report export jobs
    question: Which export jobs have been run to export device management reports?
  - id: deviceManagement.reports.CreateExportJobs
    intent: Export a device management report
    question: How do I export a compliance or configuration report from Intune?
  - id: deviceManagement.reports.GetExportJobs
    intent: Get a device management report export job
    question: Has my device management report export finished?
  - id: deviceManagement.reports.UpdateExportJobs
    intent: Update a device management report export job
    question: Can I change the status of a device management report export job?
  - id: deviceManagement.reports.DeleteExportJobs
    intent: Delete a device management report export job
    question: Can I delete a finished device management report export job?
  phrasing_ops: 28
  slug: microsoft-entra-devicemanagement-devicemanagementreports-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The education.reportsRoot API from Microsoft Entra — 13 operation(s) for education.reportsroot.
  name: Microsoft Entra Education.reports Root API
  phrasing_intents:
  - id: education.GetReports
    intent: Get the education reports root
    question: Where can I see the root of the education reports?
  - id: education.UpdateReports
    intent: Update Education Reports
    question: How do I update student assignment and speaker submissions in Education Reports?
  - id: education.DeleteReports
    intent: Delete the education reports root
    question: Can I delete the education reports root?
  - id: education.reports.ListReadingAssignmentSubmissions
    intent: List reading assignment submissions
    question: Which reading assignments has a student submitted?
  - id: education.reports.CreateReadingAssignmentSubmissions
    intent: Submit a reading assignment
    question: How do I submit a student's reading assignment?
  - id: education.reports.GetReadingAssignmentSubmissions
    intent: Get a reading assignment submission
    question: What did a student read in a submitted reading assignment?
  - id: education.reports.UpdateReadingAssignmentSubmissions
    intent: Update a reading assignment submission
    question: Can I edit a student's reading assignment submission?
  - id: education.reports.DeleteReadingAssignmentSubmissions
    intent: Delete a reading assignment submission
    question: Can I delete a student's reading assignment submission?
  phrasing_ops: 27
  slug: microsoft-entra-education-reportsroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.accessPackageCatalog API from Microsoft Entra — 155 operation(s) for identitygovernance.accesspackagecatalog.
  name: Microsoft Entra Identity Governance.access Package Catalog API
  slug: microsoft-entra-identitygovernance-accesspackagecatalog-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.accessReviewSet API from Microsoft Entra — 131 operation(s) for identitygovernance.accessreviewset.
  name: Microsoft Entra Identity Governance.access Review Set API
  phrasing_intents:
  - id: identityGovernance.GetAccessReviews
    intent: Get the access review settings
    question: What access review settings are configured in Identity Governance?
  - id: identityGovernance.UpdateAccessReviews
    intent: Update access review definitions
    question: Can I change the schedule of existing access review definitions?
  - id: identityGovernance.DeleteAccessReviews
    intent: Delete the access review settings
    question: How do I remove the access review settings?
  - id: identityGovernance.accessReviews.ListDefinitions
    intent: List access review schedule definitions
    question: Which recurring access reviews are set up?
  - id: identityGovernance.accessReviews.CreateDefinitions
    intent: Create an access review schedule definition
    question: How do I set up a recurring access review?
  - id: identityGovernance.accessReviews.GetDefinitions
    intent: Get an access review schedule definition
    question: What scope and settings does one access review schedule definition have?
  - id: identityGovernance.accessReviews.SetDefinitions
    intent: Update an access review schedule definition
    question: Can I change the scope of an existing access review?
  - id: identityGovernance.accessReviews.DeleteDefinitions
    intent: Delete an access review schedule definition
    question: How do I delete an access review schedule definition?
  phrasing_ops: 216
  slug: microsoft-entra-identitygovernance-accessreviewset-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.appConsentApprovalRoute API from Microsoft Entra — 13 operation(s) for identitygovernance.appconsentapprovalroute.
  name: Microsoft Entra Identity Governance.app Consent Approval Route API
  phrasing_intents:
  - id: identityGovernance.GetAppConsent
    intent: Get the app consent settings
    question: What app consent settings are configured for my tenant?
  - id: identityGovernance.UpdateAppConsent
    intent: Update the app consent settings
    question: How do I change the app consent settings?
  - id: identityGovernance.DeleteAppConsent
    intent: Reset the app consent settings
    question: Can I clear the app consent settings entirely?
  - id: identityGovernance.appConsent.ListAppConsentRequests
    intent: List app consent requests
    question: Which apps have admin consent requests waiting?
  - id: identityGovernance.appConsent.CreateAppConsentRequests
    intent: Request admin consent for an app
    question: How do I ask admins to consent to an app's permissions?
  - id: identityGovernance.appConsent.GetAppConsentRequests
    intent: Get an app consent request
    question: What scopes are included in a specific admin consent request?
  - id: identityGovernance.appConsent.UpdateAppConsentRequests
    intent: Update an app consent request
    question: Can I change the scopes on an existing admin consent request?
  - id: identityGovernance.appConsent.DeleteAppConsentRequests
    intent: Delete an app consent request
    question: Can I withdraw an admin consent request?
  phrasing_ops: 26
  slug: microsoft-entra-identitygovernance-appconsentapprovalroute-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.entitlementManagement API from Microsoft Entra — 781 operation(s) for identitygovernance.entitlementmanagement.
  name: Microsoft Entra Identity Governance.entitlement Management API
  slug: microsoft-entra-identitygovernance-entitlementmanagement-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.identityGovernance API from Microsoft Entra — 1 operation(s) for identitygovernance.identitygovernance.
  name: Microsoft Entra Identity Governance.identity Governance API
  phrasing_intents:
  - id: identityGovernance.identityGovernance.GetIdentityGovernance
    intent: Get the identity governance container
    question: What does the identity governance container expose?
  - id: identityGovernance.identityGovernance.UpdateIdentityGovernance
    intent: Update the identity governance container
    question: How do I change the access reviews section of the identity governance container?
  phrasing_ops: 2
  slug: microsoft-entra-identitygovernance-identitygovernance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.lifecycleWorkflowsContainer API from Microsoft Entra — 377 operation(s) for identitygovernance.lifecycleworkflowscontainer.
  name: Microsoft Entra Identity Governance.lifecycle Workflows Container API
  slug: microsoft-entra-identitygovernance-lifecycleworkflowscontainer-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.privilegedAccessRoot API from Microsoft Entra — 71 operation(s) for identitygovernance.privilegedaccessroot.
  name: Microsoft Entra Identity Governance.privileged Access Root API
  phrasing_intents:
  - id: identityGovernance.GetPrivilegedAccess
    intent: Get the privileged access root
    question: What does the privilegedAccess root object contain for PIM?
  - id: identityGovernance.UpdatePrivilegedAccess
    intent: Update the privileged access root
    question: Can I change the PIM privileged access root object?
  - id: identityGovernance.DeletePrivilegedAccess
    intent: Delete the privileged access root
    question: How do I remove the privilegedAccess root object?
  - id: identityGovernance.privilegedAccess.ListCustomExtensions
    intent: List PIM custom callout extensions
    question: Which custom callout extensions are configured for PIM?
  - id: identityGovernance.privilegedAccess.CreateCustomExtensions
    intent: Create a PIM custom callout extension
    question: How do I add a custom callout extension to PIM?
  - id: identityGovernance.privilegedAccess.GetCustomExtensions
    intent: Get a PIM custom callout extension
    question: What attributes does a specific PIM custom extension have?
  - id: identityGovernance.privilegedAccess.UpdateCustomExtensions
    intent: Update a PIM custom callout extension
    question: Can I rename the attributes on a PIM custom extension?
  - id: identityGovernance.privilegedAccess.DeleteCustomExtensions
    intent: Delete a PIM custom callout extension
    question: How do I remove a PIM custom callout extension?
  phrasing_ops: 105
  slug: microsoft-entra-identitygovernance-privilegedaccessroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityGovernance.termsOfUseContainer API from Microsoft Entra — 23 operation(s) for identitygovernance.termsofusecontainer.
  name: Microsoft Entra Identity Governance.terms Of Use Container API
  phrasing_intents:
  - id: identityGovernance.GetTermsOfUse
    intent: Get the terms of use container
    question: What terms of use settings are configured for my tenant?
  - id: identityGovernance.UpdateTermsOfUse
    intent: Update the terms of use container
    question: How do I change the terms of use settings in my tenant?
  - id: identityGovernance.DeleteTermsOfUse
    intent: Delete the terms of use container
    question: Can I delete the terms of use container from my tenant?
  - id: identityGovernance.termsOfUse.ListAgreementAcceptances
    intent: List terms of use acceptances
    question: Which users have accepted our terms of use?
  - id: identityGovernance.termsOfUse.CreateAgreementAcceptances
    intent: Record a user's terms of use acceptance
    question: How do I record that a user accepted our terms of use?
  - id: identityGovernance.termsOfUse.GetAgreementAcceptances
    intent: Get one terms of use acceptance
    question: What did a specific user accept in our terms of use?
  - id: identityGovernance.termsOfUse.UpdateAgreementAcceptances
    intent: Update a terms of use acceptance
    question: How do I change the state of an existing terms of use acceptance?
  - id: identityGovernance.termsOfUse.DeleteAgreementAcceptances
    intent: Delete a terms of use acceptance
    question: Can I remove a single user's terms of use acceptance?
  phrasing_ops: 48
  slug: microsoft-entra-identitygovernance-termsofusecontainer-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityProtection.identityProtectionRoot API from Microsoft Entra — 1 operation(s) for identityprotection.identityprotectionroot.
  name: Microsoft Entra Identity Protection.identity Protection Root API
  phrasing_intents:
  - id: identityProtection.identityProtectionRoot.GetIdentityProtectionRoot
    intent: Get the identity protection root
    question: What risk detections and risky users does Entra ID Protection track?
  - id: identityProtection.identityProtectionRoot.UpdateIdentityProtectionRoot
    intent: Update the identity protection root
    question: How do I update the identity protection root with risk detections?
  phrasing_ops: 2
  slug: microsoft-entra-identityprotection-identityprotectionroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityProtection.riskDetection API from Microsoft Entra — 3 operation(s) for identityprotection.riskdetection.
  name: Microsoft Entra Identity Protection.risk Detection API
  phrasing_intents:
  - id: identityProtection.ListRiskDetections
    intent: List risk detections
    question: Which risky sign-ins has Identity Protection detected?
  - id: identityProtection.CreateRiskDetections
    intent: Report a custom risk detection
    question: How do I add a custom risk detection for a user?
  - id: identityProtection.GetRiskDetections
    intent: Get a risk detection
    question: What details are recorded for one risk detection?
  - id: identityProtection.UpdateRiskDetections
    intent: Update a risk detection
    question: Can I change the risk state of a detection?
  - id: identityProtection.DeleteRiskDetections
    intent: Delete a risk detection
    question: Can I remove a risk detection I added?
  - id: identityProtection.riskDetections.GetCount-ee19
    intent: Count risk detections
    question: How many risk detections exist?
  phrasing_ops: 6
  slug: microsoft-entra-identityprotection-riskdetection-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityProtection.riskyServicePrincipal API from Microsoft Entra — 8 operation(s) for identityprotection.riskyserviceprincipal.
  name: Microsoft Entra Identity Protection.risky Service Principal API
  phrasing_intents:
  - id: identityProtection.ListRiskyServicePrincipals
    intent: List risky service principals
    question: Which service principals are flagged as risky?
  - id: identityProtection.CreateRiskyServicePrincipals
    intent: Flag a service principal as risky
    question: How do I mark a service principal as risky?
  - id: identityProtection.GetRiskyServicePrincipals
    intent: Get a risky service principal
    question: What risk level and state does a specific service principal have?
  - id: identityProtection.UpdateRiskyServicePrincipals
    intent: Update a risky service principal
    question: Can I change the risk level of a flagged service principal?
  - id: identityProtection.DeleteRiskyServicePrincipals
    intent: Dismiss a risky service principal
    question: How do I dismiss a risky service principal?
  - id: identityProtection.riskyServicePrincipals.ListHistory
    intent: List risk history of a service principal
    question: What risk events have happened to a service principal over time?
  - id: identityProtection.riskyServicePrincipals.CreateHistory
    intent: Record a risk event for a service principal
    question: How do I log a risk event against a service principal?
  - id: identityProtection.riskyServicePrincipals.GetHistory
    intent: Get a risk history event
    question: What details are in one risk history event?
  phrasing_ops: 14
  slug: microsoft-entra-identityprotection-riskyserviceprincipal-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityProtection.riskyUser API from Microsoft Entra — 9 operation(s) for identityprotection.riskyuser.
  name: Microsoft Entra Identity Protection.risky User API
  phrasing_intents:
  - id: identityProtection.ListRiskyUsers
    intent: List risky users
    question: Which users are flagged as risky by Identity Protection?
  - id: identityProtection.CreateRiskyUsers
    intent: Add a risky user
    question: How do I record a user as risky manually?
  - id: identityProtection.GetRiskyUsers
    intent: Get a risky user
    question: What risk level and state is a particular risky user in?
  - id: identityProtection.UpdateRiskyUsers
    intent: Update a risky user
    question: Can I change the risk level of an existing risky user?
  - id: identityProtection.DeleteRiskyUsers
    intent: Remove a risky user
    question: How do I remove a risky user from the list?
  - id: identityProtection.riskyUsers.ListHistory
    intent: List a risky user's history
    question: What actions have been taken on a risky user over time?
  - id: identityProtection.riskyUsers.CreateHistory
    intent: Add a history entry for a risky user
    question: How do I log an action taken on a risky user?
  - id: identityProtection.riskyUsers.GetHistory
    intent: Get a risky user history entry
    question: What did a specific action on a risky user record?
  phrasing_ops: 15
  slug: microsoft-entra-identityprotection-riskyuser-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The identityProtection.servicePrincipalRiskDetection API from Microsoft Entra — 3 operation(s) for identityprotection.serviceprincipalriskdetection.
  name: Microsoft Entra Identity Protection.service Principal Risk Detection API
  phrasing_intents:
  - id: identityProtection.ListServicePrincipalRiskDetections
    intent: List service principal risk detections
    question: Which service principal risk detections have been recorded?
  - id: identityProtection.CreateServicePrincipalRiskDetections
    intent: Record a service principal risk detection
    question: How do I log a detected risk on a service principal?
  - id: identityProtection.GetServicePrincipalRiskDetections
    intent: Get a service principal risk detection
    question: What risk level and state is a service principal risk detection in?
  - id: identityProtection.UpdateServicePrincipalRiskDetections
    intent: Update a service principal risk detection
    question: How do I change the risk state of a service principal risk detection?
  - id: identityProtection.DeleteServicePrincipalRiskDetections
    intent: Delete a service principal risk detection
    question: How do I remove a service principal risk detection?
  - id: identityProtection.servicePrincipalRiskDetections.GetCount-1bc5
    intent: Count service principal risk detections
    question: How many service principal risk detections exist?
  phrasing_ops: 6
  slug: microsoft-entra-identityprotection-serviceprincipalriskdetection-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.authenticationMethodsRoot API from Microsoft Entra — 8 operation(s) for reports.authenticationmethodsroot.
  name: Microsoft Entra Reports.authentication Methods Root API
  phrasing_intents:
  - id: reports.GetAuthenticationMethods
    intent: List authentication methods report
    question: Which users have registered each authentication method?
  - id: reports.UpdateAuthenticationMethods
    intent: Update the authentication methods report
    question: Can I update the authentication methods report?
  - id: reports.DeleteAuthenticationMethods
    intent: Delete the authentication methods report
    question: Can I delete the authentication methods report container?
  - id: reports.authenticationMethods.usersRegisteredByFeature-07f2
    intent: Count users by authentication feature
    question: How many users are capable of multi-factor authentication?
  - id: reports.authenticationMethods.usersRegisteredByFeature-b345
    intent: Count users by feature for a user type and role
    question: How many users of a given type and role are registered for each authentication feature?
  - id: reports.authenticationMethods.usersRegisteredByMethod-d25d
    intent: Count users registered per authentication method
    question: How many users have registered each authentication method, like phone, email or FIDO2?
  - id: reports.authenticationMethods.usersRegisteredByMethod-fb94
    intent: Count users by method for a user type and role
    question: How many users of a given type and role are registered for each method?
  - id: reports.authenticationMethods.ListUserRegistrationDetails
    intent: List user registration details
    question: Which users have registered which authentication methods?
  phrasing_ops: 13
  slug: microsoft-entra-reports-authenticationmethodsroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.partners API from Microsoft Entra — 21 operation(s) for reports.partners.
  name: Microsoft Entra Reports.partners API
  phrasing_intents:
  - id: reports.GetPartners
    intent: List partners in the billing reports
    question: Which partners have billing records in the partner billing reports?
  - id: reports.UpdatePartners
    intent: Update partner billing details
    question: Can I change my partner's billing settings through the Partner Insights reports?
  - id: reports.DeletePartners
    intent: Delete the partners navigation property
    question: How do I remove the partners navigation property from the reports?
  - id: reports.partners.GetBilling
    intent: Get partner billing details
    question: What are the billing details for my partner?
  - id: reports.partners.UpdateBilling
    intent: Update partner billing data
    question: Can I send partner billing data back to partner Insights from my own system?
  - id: reports.partners.DeleteBilling
    intent: Delete partner billing data
    question: Can I remove the billing data stored for my partner?
  - id: reports.partners.billing.GetAggregatedUsage
    intent: Get aggregated Azure usage for partner billing
    question: What aggregated Azure usage data is available for partner billing?
  - id: reports.partners.billing.UpdateAggregatedUsage
    intent: Update aggregated usage in partner billing
    question: Can I modify the aggregated usage record that sits under partner billing reports?
  phrasing_ops: 47
  slug: microsoft-entra-reports-partners-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.printUsageByPrinter API from Microsoft Entra — 6 operation(s) for reports.printusagebyprinter.
  name: Microsoft Entra Reports.print Usage By Printer API
  phrasing_intents:
  - id: reports.ListDailyPrintUsageByPrinter
    intent: Summarize daily printing per printer
    question: How much has each printer printed across my tenant each day?
  - id: reports.CreateDailyPrintUsageByPrinter
    intent: Create a daily print usage record
    question: How do I add a new daily print usage summary for a printer?
  - id: reports.GetDailyPrintUsageByPrinter
    intent: Get a daily print usage record
    question: How many pages did a specific printer use each day?
  - id: reports.UpdateDailyPrintUsageByPrinter
    intent: Update a daily print usage record
    question: How do I correct the page count on a daily print usage record?
  - id: reports.DeleteDailyPrintUsageByPrinter
    intent: Delete a daily print usage record
    question: Can I remove a daily print usage record?
  - id: reports.dailyPrintUsageByPrinter.GetCount-73e4
    intent: Count daily print usage by printer
    question: How many daily print usage records by printer exist?
  - id: reports.ListMonthlyPrintUsageByPrinter
    intent: Summarize monthly printing per printer
    question: Which printers used the most pages each month?
  - id: reports.CreateMonthlyPrintUsageByPrinter
    intent: Create a monthly print usage record
    question: How do I add a new monthly print usage summary for a printer?
  phrasing_ops: 12
  slug: microsoft-entra-reports-printusagebyprinter-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.printUsageByUser API from Microsoft Entra — 6 operation(s) for reports.printusagebyuser.
  name: Microsoft Entra Reports.print Usage By User API
  phrasing_intents:
  - id: reports.ListDailyPrintUsageByUser
    intent: List daily print usage by user
    question: How many pages has each user printed each day?
  - id: reports.CreateDailyPrintUsageByUser
    intent: Create a daily print usage summary
    question: Can I add a new daily print usage record for a user?
  - id: reports.GetDailyPrintUsageByUser
    intent: Get a daily print usage summary
    question: How many pages did one user print each day?
  - id: reports.UpdateDailyPrintUsageByUser
    intent: Update a daily print usage summary
    question: Can I change the user on an existing daily print usage record?
  - id: reports.DeleteDailyPrintUsageByUser
    intent: Delete a daily print usage summary
    question: Can I remove a daily print usage record?
  - id: reports.dailyPrintUsageByUser.GetCount-e839
    intent: Count daily print usage summaries
    question: How many daily print usage records exist?
  - id: reports.ListMonthlyPrintUsageByUser
    intent: List monthly print usage by user
    question: How many pages has each user printed per month?
  - id: reports.CreateMonthlyPrintUsageByUser
    intent: Create a monthly print usage summary
    question: Can I add a new monthly print usage record for a user?
  phrasing_ops: 12
  slug: microsoft-entra-reports-printusagebyuser-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.reportRoot API from Microsoft Entra — 1 operation(s) for reports.reportroot.
  name: Microsoft Entra Reports.report Root API
  phrasing_intents:
  - id: reports.reportRoot.GetReportRoot
    intent: Get the reports container
    question: What does the reports container hold?
  - id: reports.reportRoot.UpdateReportRoot
    intent: Update the reports container
    question: How do I update the reports container?
  phrasing_ops: 2
  slug: microsoft-entra-reports-reportroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.reportRoot.Functions API from Microsoft Entra — 102 operation(s) for reports.reportroot.functions.
  name: Microsoft Entra Reports.report Root.Functions API
  phrasing_intents:
  - id: reports.deviceConfigurationDeviceActivity
    intent: Get device configuration device activity report
    question: How many devices in my organization are running each device configuration?
  - id: reports.deviceConfigurationUserActivity
    intent: Get device configuration user activity report
    question: Which users are using each device configuration?
  - id: reports.getEmailActivityCounts
    intent: Get email activity counts for a period
    question: How many emails were sent, read and received in my organization this month?
  - id: reports.getEmailActivityUserCounts
    intent: Get unique users performing email activity
    question: How many unique users sent, read or received emails in a period?
  - id: reports.getEmailActivityUserDetail-4d91
    intent: Get email activity user details for a date
    question: What email activities did each user perform on a specific day?
  - id: reports.getEmailActivityUserDetail-6549
    intent: Get email activity by user
    question: How many emails has each user sent and received this period?
  - id: reports.getEmailAppUsageAppsUserCounts
    intent: Get unique users per email app
    question: How many unique users use each email app?
  - id: reports.getEmailAppUsageUserCounts
    intent: Get users connecting to Exchange Online
    question: How many users connect to Exchange Online using any email app?
  phrasing_ops: 102
  slug: microsoft-entra-reports-reportroot-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.securityReportsRoot API from Microsoft Entra — 4 operation(s) for reports.securityreportsroot.
  name: Microsoft Entra Reports.security Reports Root API
  phrasing_intents:
  - id: reports.GetSecurity
    intent: Get the security reports container
    question: What does the security reports container hold for attack simulation and training?
  - id: reports.UpdateSecurity
    intent: Update the security reports container
    question: How do I update the security reports container?
  - id: reports.DeleteSecurity
    intent: Delete the security reports container
    question: Can I delete the security reports container?
  - id: reports.security.getAttackSimulationRepeatOffenders
    intent: List repeat offenders in attack simulations
    question: Which users keep falling for phishing simulations?
  - id: reports.security.getAttackSimulationSimulationUserCoverage
    intent: Report simulation coverage per user
    question: What percentage of users have taken the attack simulation?
  - id: reports.security.getAttackSimulationTrainingUserCoverage
    intent: Report training coverage per user
    question: Which users have completed the security training?
  phrasing_ops: 6
  slug: microsoft-entra-reports-securityreportsroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The solutions.backupRestoreRoot API from Microsoft Entra — 2 operation(s) for solutions.backuprestoreroot.
  name: Microsoft Entra Solutions.backup Restore Root API
  phrasing_intents:
  - id: solutions.backupRestore.GetReports
    intent: List backup restore reports
    question: What backup restore reports are available in my tenant?
  - id: solutions.backupRestore.UpdateReports
    intent: Update backup restore reports
    question: Can I update the backup restore reports in my tenant?
  - id: solutions.backupRestore.DeleteReports
    intent: Delete backup restore reports
    question: How do I delete the backup restore reports from my tenant?
  - id: solutions.backupRestore.reports.getStatisticsByPolicy
    intent: Get backup policy statistics
    question: What statistics are available for a backup policy?
  phrasing_ops: 4
  slug: microsoft-entra-solutions-backuprestoreroot-api
arazzos:
- description: Find a user by UPN, read its profile, and list its group memberships.
  name: Microsoft Entra Audit User Memberships
  slug: microsoft-entra-audit-user-memberships-workflow
- description: Create a security group, add a member, and list its members.
  name: Microsoft Entra Create Group With Member
  slug: microsoft-entra-create-group-with-member-workflow
- description: Create a Unified M365 group, add a member, and read the group back.
  name: Microsoft Entra Create Microsoft 365 Group With Member
  slug: microsoft-entra-create-m365-group-with-owner-member-workflow
- description: Find a service principal by appId, delete it, then delete the app.
  name: Microsoft Entra Decommission Application
  slug: microsoft-entra-decommission-application-workflow
- description: Disable a user account, then delete the user from the directory.
  name: Microsoft Entra Deprovision User
  slug: microsoft-entra-deprovision-user-workflow
- description: Find an app by appId, update its display name, and read it back.
  name: Microsoft Entra Find And Update Application
  slug: microsoft-entra-find-and-update-application-workflow
- description: Find a group by display name, update it, and read it back.
  name: Microsoft Entra Find And Update Group
  slug: microsoft-entra-find-and-update-group-workflow
- description: Find a user by UPN, update its profile, and read the result.
  name: Microsoft Entra Find And Update User
  slug: microsoft-entra-find-and-update-user-workflow
- description: Grant an app role to a service principal then list its assignments.
  name: Microsoft Entra Grant App Role Assignment
  slug: microsoft-entra-grant-app-role-assignment-workflow
- description: Find a user by UPN, remove it from a group, and verify removal.
  name: Microsoft Entra Offboard User From Group
  slug: microsoft-entra-offboard-user-from-group-workflow
- description: Create a user, add it to an existing group, and confirm membership.
  name: Microsoft Entra Onboard User To Group
  slug: microsoft-entra-onboard-user-to-group-workflow
- description: Create a new Entra ID user and read back the provisioned account.
  name: Microsoft Entra Provision User
  slug: microsoft-entra-provision-user-workflow
- description: Create an app registration then instantiate its service principal.
  name: Microsoft Entra Register Application With Service Principal
  slug: microsoft-entra-register-app-with-service-principal-workflow
- description: Add a fresh client secret to an app, then remove the old one.
  name: Microsoft Entra Rotate Application Secret
  slug: microsoft-entra-rotate-application-secret-workflow
artifact_total: 286
collections:
- collection_type: postman
  name: Microsoft Entra Microsoft Graph Identity API
  slug: postman-microsoft-entra-graph-identity
- collection_type: open
  name: Microsoft Entra Microsoft Graph Identity Applications API
  slug: open-microsoft-entra-applications-api
- collection_type: open
  name: Microsoft Entra Microsoft Graph Identity API
  slug: open-microsoft-entra-graph-identity
- collection_type: open
  name: Microsoft Entra Microsoft Graph Identity Applications Groups API
  slug: open-microsoft-entra-groups-api
- collection_type: open
  name: Microsoft Entra Microsoft Graph Identity Applications ServicePrincipals API
  slug: open-microsoft-entra-serviceprincipals-api
- collection_type: open
  name: Microsoft Entra Microsoft Graph Identity Applications Users API
  slug: open-microsoft-entra-users-api
common:
- group: auth
  href: https://artifacts.apis.io/microsoft-entra/well-known/microsoft-entra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-entra-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-entra/well-known/microsoft-entra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-entra-well-known.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/rules/microsoft-entra-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-entra-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/rules/microsoft-entra-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-entra-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/rules/microsoft-entra-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-entra-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/json-ld/microsoft-entra-graph-identity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-entra-graph-identity-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-entra/vocabulary/microsoft-entra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-entra-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-entra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/data-model/microsoft-entra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-entra-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/conventions/microsoft-entra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-entra-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft-entra/lifecycle/microsoft-entra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-entra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/errors/microsoft-entra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-entra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/conformance/microsoft-entra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-entra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-entra/llms/microsoft-entra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-entra-llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-entra/hosts/microsoft-entra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-entra-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-entra/integrations/microsoft-entra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-entra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-entra/vendors/microsoft-entra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-entra-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-entra/packages/microsoft-entra-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-entra-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-entra/security/microsoft-entra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-entra-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-entra/finops/microsoft-entra-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-entra-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-entra/vendor-facets/microsoft-entra-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/microsoft-entra-vendor-facets.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-entra/rate-limits/microsoft-entra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-entra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-entra/plans/microsoft-entra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-entra-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/microsoft-entra/capabilities/microsoft-entra-capability-edges.yml
  title: Microsoft Entra Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-entra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-entra/agentic-access/microsoft-entra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-entra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-entra/security/microsoft-entra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-entra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-entra/security/microsoft-entra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-entra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-entra/authentication/microsoft-entra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-entra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-entra/scopes/microsoft-entra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-entra-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-entra/overview
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-audit-user-memberships-workflow.yml
  title: Microsoft Entra Audit User Memberships
  type: Arazzo
  url: arazzo/microsoft-entra-audit-user-memberships-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-create-group-with-member-workflow.yml
  title: Microsoft Entra Create Group With Member
  type: Arazzo
  url: arazzo/microsoft-entra-create-group-with-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-create-m365-group-with-owner-member-workflow.yml
  title: Microsoft Entra Create Microsoft 365 Group With Member
  type: Arazzo
  url: arazzo/microsoft-entra-create-m365-group-with-owner-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-decommission-application-workflow.yml
  title: Microsoft Entra Decommission Application
  type: Arazzo
  url: arazzo/microsoft-entra-decommission-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-deprovision-user-workflow.yml
  title: Microsoft Entra Deprovision User
  type: Arazzo
  url: arazzo/microsoft-entra-deprovision-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-find-and-update-application-workflow.yml
  title: Microsoft Entra Find And Update Application
  type: Arazzo
  url: arazzo/microsoft-entra-find-and-update-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-find-and-update-group-workflow.yml
  title: Microsoft Entra Find And Update Group
  type: Arazzo
  url: arazzo/microsoft-entra-find-and-update-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-find-and-update-user-workflow.yml
  title: Microsoft Entra Find And Update User
  type: Arazzo
  url: arazzo/microsoft-entra-find-and-update-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-grant-app-role-assignment-workflow.yml
  title: Microsoft Entra Grant App Role Assignment
  type: Arazzo
  url: arazzo/microsoft-entra-grant-app-role-assignment-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-offboard-user-from-group-workflow.yml
  title: Microsoft Entra Offboard User From Group
  type: Arazzo
  url: arazzo/microsoft-entra-offboard-user-from-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-onboard-user-to-group-workflow.yml
  title: Microsoft Entra Onboard User To Group
  type: Arazzo
  url: arazzo/microsoft-entra-onboard-user-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-provision-user-workflow.yml
  title: Microsoft Entra Provision User
  type: Arazzo
  url: arazzo/microsoft-entra-provision-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-register-app-with-service-principal-workflow.yml
  title: Microsoft Entra Register Application With Service Principal
  type: Arazzo
  url: arazzo/microsoft-entra-register-app-with-service-principal-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-entra/arazzo/microsoft-entra-rotate-application-secret-workflow.yml
  title: Microsoft Entra Rotate Application Secret
  type: Arazzo
  url: arazzo/microsoft-entra-rotate-application-secret-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://entra.microsoft.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/entra/fundamentals/
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/microsoft-entra-azure-ad-blog/bg-p/Identity
- group: operate
  title: ''
  type: Support
  url: https://learn.microsoft.com/en-us/entra/fundamentals/how-to-get-support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/licensing/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/entra/fundamentals/whats-new
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing
- group: design
  href: https://artifacts.apis.io/microsoft-entra/json-ld/microsoft-entra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-entra-context.jsonld
- group: docs
  href: https://artifacts.apis.io/microsoft-entra/json-schema/microsoft-entra-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-entra-user-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft-entra/json-schema/microsoft-entra-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-entra-application-schema.json
- group: commercial
  href: https://artifacts.apis.io/microsoft-entra/terms/microsoft-entra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-entra-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-entra/deprecation/microsoft-entra-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-entra-deprecation-policy.yml
created: '2024-01-01'
description: Microsoft Entra (formerly Azure Active Directory) is Microsoft's family of identity and network access products, providing authentication, authorization, directory, identity governance, external identities, verifiable credentials and secure access services. Its APIs are exposed mainly through Microsoft Graph, the Microsoft identity platform (OAuth 2.0 / OpenID Connect) and a hosted MCP server for enterprise data.
examples:
- key_count: 5
  name: Microsoft Entra Graph Identity Api Application Example
  slug: microsoft-entra-graph-identity-api-application-example
- key_count: 4
  name: Microsoft Entra Graph Identity App Role Assignment Collection Response Example
  slug: microsoft-entra-graph-identity-app-role-assignment-collection-response-example
- key_count: 8
  name: Microsoft Entra Graph Identity App Role Assignment Example
  slug: microsoft-entra-graph-identity-app-role-assignment-example
- key_count: 6
  name: Microsoft Entra Graph Identity App Role Example
  slug: microsoft-entra-graph-identity-app-role-example
- key_count: 4
  name: Microsoft Entra Graph Identity Application Collection Response Example
  slug: microsoft-entra-graph-identity-application-collection-response-example
- key_count: 13
  name: Microsoft Entra Graph Identity Application Example
  slug: microsoft-entra-graph-identity-application-example
- key_count: 2
  name: Microsoft Entra Graph Identity Assigned License Example
  slug: microsoft-entra-graph-identity-assigned-license-example
- key_count: 4
  name: Microsoft Entra Graph Identity Directory Object Collection Response Example
  slug: microsoft-entra-graph-identity-directory-object-collection-response-example
- key_count: 3
  name: Microsoft Entra Graph Identity Directory Object Example
  slug: microsoft-entra-graph-identity-directory-object-example
- key_count: 4
  name: Microsoft Entra Graph Identity Group Collection Response Example
  slug: microsoft-entra-graph-identity-group-collection-response-example
- key_count: 18
  name: Microsoft Entra Graph Identity Group Example
  slug: microsoft-entra-graph-identity-group-example
- key_count: 7
  name: Microsoft Entra Graph Identity Key Credential Example
  slug: microsoft-entra-graph-identity-key-credential-example
- key_count: 1
  name: Microsoft Entra Graph Identity O Data Error Example
  slug: microsoft-entra-graph-identity-o-data-error-example
- key_count: 1
  name: Microsoft Entra Graph Identity O Data Reference Example
  slug: microsoft-entra-graph-identity-o-data-reference-example
- key_count: 6
  name: Microsoft Entra Graph Identity Password Credential Example
  slug: microsoft-entra-graph-identity-password-credential-example
- key_count: 3
  name: Microsoft Entra Graph Identity Password Profile Example
  slug: microsoft-entra-graph-identity-password-profile-example
- key_count: 8
  name: Microsoft Entra Graph Identity Permission Scope Example
  slug: microsoft-entra-graph-identity-permission-scope-example
- key_count: 2
  name: Microsoft Entra Graph Identity Required Resource Access Example
  slug: microsoft-entra-graph-identity-required-resource-access-example
- key_count: 4
  name: Microsoft Entra Graph Identity Service Principal Collection Response Example
  slug: microsoft-entra-graph-identity-service-principal-collection-response-example
- key_count: 20
  name: Microsoft Entra Graph Identity Service Principal Example
  slug: microsoft-entra-graph-identity-service-principal-example
- key_count: 1
  name: Microsoft Entra Graph Identity Spa Application Example
  slug: microsoft-entra-graph-identity-spa-application-example
- key_count: 4
  name: Microsoft Entra Graph Identity User Collection Response Example
  slug: microsoft-entra-graph-identity-user-collection-response-example
- key_count: 31
  name: Microsoft Entra Graph Identity User Example
  slug: microsoft-entra-graph-identity-user-example
- key_count: 4
  name: Microsoft Entra Graph Identity Web Application Example
  slug: microsoft-entra-graph-identity-web-application-example
features:
- description: Manage user identities, authentication, and authorization across cloud and hybrid environments with single sign-on.
  name: Identity and Access Management
- description: Enforce adaptive access policies based on user, device, location, and risk signals for zero trust security.
  name: Conditional Access
- description: Automate access reviews, entitlement management, and lifecycle workflows to ensure proper access controls.
  name: Identity Governance
- description: Manage, control, and monitor privileged access with just-in-time and approval-based activation.
  name: Privileged Identity Management
- description: Issue and verify decentralized identity credentials using open standards for portable, self-sovereign identity.
  name: Verified ID
- description: Enable secure collaboration with external partners and customers through B2B and B2C identity management.
  name: External Identities
- description: Provide identity-centric secure web gateway and zero-trust network access for internet and private resources.
  name: Global Secure Access
- description: Secure and manage identities for applications, services, scripts, and containers running as software workloads.
  name: Workload Identities
finops:
- has_sources: true
  method: derived
  name: Microsoft Entra Finops
  primary_unit: user
  service_category: ''
  slug: microsoft-entra-finops
  template: false
image: https://www.microsoft.com/en-us/security/content/dam/microsoft/final/security/includes/microsoft-entra-logo.svg
integrations:
- description: Deep integration for identity and access management across all Microsoft 365 applications and services.
  name: Microsoft 365
- description: Native identity provider for Azure resources including VMs, databases, storage, and managed identities.
  name: Azure Services
- description: Hybrid identity synchronization with on-premises Active Directory using Azure AD Connect.
  name: Active Directory
- description: SAML and SCIM integration for single sign-on and automated user provisioning with Salesforce.
  name: Salesforce
- description: SSO and automated provisioning integration with ServiceNow ITSM platform.
  name: ServiceNow
- description: Inbound provisioning from Workday HR to automate user lifecycle management.
  name: Workday
- description: SSO and provisioning integration with SAP applications and S/4HANA.
  name: SAP
- description: Cross-platform identity federation and migration support with Okta identity provider.
  name: Okta
json_schemas:
- name: ApiApplication
  property_count: 5
  slug: microsoft-entra-apiapplication
- name: AppRoleAssignmentCollectionResponse
  property_count: 4
  slug: microsoft-entra-app-role-assignment-collection-response
- name: AppRoleAssignment
  property_count: 8
  slug: microsoft-entra-app-role-assignment
- name: ApplicationCollectionResponse
  property_count: 4
  slug: microsoft-entra-application-collection-response
- name: Microsoft Entra Application
  property_count: 24
  slug: microsoft-entra-application
- name: ApplicationCollectionResponse
  property_count: 4
  slug: microsoft-entra-applicationcollectionresponse
- name: AppRole
  property_count: 6
  slug: microsoft-entra-approle
- name: AppRoleAssignment
  property_count: 8
  slug: microsoft-entra-approleassignment
- name: AppRoleAssignmentCollectionResponse
  property_count: 4
  slug: microsoft-entra-approleassignmentcollectionresponse
- name: AssignedLicense
  property_count: 2
  slug: microsoft-entra-assignedlicense
- name: Base collection pagination and count responses
  property_count: 2
  slug: microsoft-entra-base-collection-pagination-count-response
- name: DirectoryObjectCollectionResponse
  property_count: 4
  slug: microsoft-entra-directory-object-collection-response
- name: DirectoryObject
  property_count: 3
  slug: microsoft-entra-directoryobject
- name: DirectoryObjectCollectionResponse
  property_count: 4
  slug: microsoft-entra-directoryobjectcollectionresponse
- name: ApiApplication
  property_count: 5
  slug: microsoft-entra-graph-identity-api-application
- name: AppRoleAssignmentCollectionResponse
  property_count: 4
  slug: microsoft-entra-graph-identity-app-role-assignment-collection-response
- name: AppRoleAssignment
  property_count: 8
  slug: microsoft-entra-graph-identity-app-role-assignment
- name: AppRole
  property_count: 6
  slug: microsoft-entra-graph-identity-app-role
- name: ApplicationCollectionResponse
  property_count: 4
  slug: microsoft-entra-graph-identity-application-collection-response
- name: Application
  property_count: 13
  slug: microsoft-entra-graph-identity-application
- name: AssignedLicense
  property_count: 2
  slug: microsoft-entra-graph-identity-assigned-license
- name: DirectoryObjectCollectionResponse
  property_count: 4
  slug: microsoft-entra-graph-identity-directory-object-collection-response
- name: DirectoryObject
  property_count: 3
  slug: microsoft-entra-graph-identity-directory-object
- name: GroupCollectionResponse
  property_count: 4
  slug: microsoft-entra-graph-identity-group-collection-response
- name: Group
  property_count: 18
  slug: microsoft-entra-graph-identity-group
- name: KeyCredential
  property_count: 7
  slug: microsoft-entra-graph-identity-key-credential
- name: ODataError
  property_count: 1
  slug: microsoft-entra-graph-identity-o-data-error
- name: ODataReference
  property_count: 1
  slug: microsoft-entra-graph-identity-o-data-reference
- name: PasswordCredential
  property_count: 6
  slug: microsoft-entra-graph-identity-password-credential
- name: PasswordProfile
  property_count: 3
  slug: microsoft-entra-graph-identity-password-profile
- name: PermissionScope
  property_count: 8
  slug: microsoft-entra-graph-identity-permission-scope
- name: RequiredResourceAccess
  property_count: 2
  slug: microsoft-entra-graph-identity-required-resource-access
- name: ServicePrincipalCollectionResponse
  property_count: 4
  slug: microsoft-entra-graph-identity-service-principal-collection-response
- name: ServicePrincipal
  property_count: 20
  slug: microsoft-entra-graph-identity-service-principal
- name: SpaApplication
  property_count: 1
  slug: microsoft-entra-graph-identity-spa-application
- name: UserCollectionResponse
  property_count: 4
  slug: microsoft-entra-graph-identity-user-collection-response
- name: User
  property_count: 31
  slug: microsoft-entra-graph-identity-user
- name: WebApplication
  property_count: 4
  slug: microsoft-entra-graph-identity-web-application
- name: GroupCollectionResponse
  property_count: 4
  slug: microsoft-entra-group-collection-response
- name: Group
  property_count: 18
  slug: microsoft-entra-group
- name: GroupCollectionResponse
  property_count: 4
  slug: microsoft-entra-groupcollectionresponse
- name: KeyCredential
  property_count: 7
  slug: microsoft-entra-keycredential
- name: microsoft.graph.accessPackageAssignmentPolicy
  property_count: 18
  slug: microsoft-entra-microsoft-graph-access-package-assignment-policy
- name: microsoft.graph.accessPackageAssignmentRequest
  property_count: 15
  slug: microsoft-entra-microsoft-graph-access-package-assignment-request
- name: microsoft.graph.accessPackageCatalog
  property_count: 14
  slug: microsoft-entra-microsoft-graph-access-package-catalog
- name: microsoft.graph.accessPackageResourceEnvironment
  property_count: 11
  slug: microsoft-entra-microsoft-graph-access-package-resource-environment
- name: microsoft.graph.accessPackageResource
  property_count: 14
  slug: microsoft-entra-microsoft-graph-access-package-resource
- name: microsoft.graph.accessPackage
  property_count: 13
  slug: microsoft-entra-microsoft-graph-access-package
- name: microsoft.graph.accessReviewHistoryDefinition
  property_count: 12
  slug: microsoft-entra-microsoft-graph-access-review-history-definition
- name: microsoft.graph.accessReviewHistoryInstance
  property_count: 9
  slug: microsoft-entra-microsoft-graph-access-review-history-instance
- name: microsoft.graph.accessReviewInstanceDecisionItem
  property_count: 18
  slug: microsoft-entra-microsoft-graph-access-review-instance-decision-item
- name: microsoft.graph.accessReviewInstance
  property_count: 12
  slug: microsoft-entra-microsoft-graph-access-review-instance
- name: microsoft.graph.accessReviewScheduleDefinition
  property_count: 17
  slug: microsoft-entra-microsoft-graph-access-review-schedule-definition
- name: microsoft.graph.accessReviewStage
  property_count: 8
  slug: microsoft-entra-microsoft-graph-access-review-stage
- name: microsoft.graph.agreementAcceptance
  property_count: 15
  slug: microsoft-entra-microsoft-graph-agreement-acceptance
- name: microsoft.graph.agreementFileLocalization
  property_count: 10
  slug: microsoft-entra-microsoft-graph-agreement-file-localization
- name: microsoft.graph.agreementFile
  property_count: 10
  slug: microsoft-entra-microsoft-graph-agreement-file
- name: microsoft.graph.agreementFileVersion
  property_count: 9
  slug: microsoft-entra-microsoft-graph-agreement-file-version
- name: microsoft.graph.agreement
  property_count: 10
  slug: microsoft-entra-microsoft-graph-agreement
- name: microsoft.graph.appConsentApprovalRoute
  property_count: 3
  slug: microsoft-entra-microsoft-graph-app-consent-approval-route
- name: microsoft.graph.appConsentRequest
  property_count: 6
  slug: microsoft-entra-microsoft-graph-app-consent-request
- name: microsoft.graph.approval
  property_count: 3
  slug: microsoft-entra-microsoft-graph-approval
- name: microsoft.graph.approvalStage
  property_count: 9
  slug: microsoft-entra-microsoft-graph-approval-stage
- name: archivedPrintJob
  property_count: 11
  slug: microsoft-entra-microsoft-graph-archived-print-job
- name: attackSimulationRepeatOffender
  property_count: 3
  slug: microsoft-entra-microsoft-graph-attack-simulation-repeat-offender
- name: attackSimulationSimulationUserCoverage
  property_count: 6
  slug: microsoft-entra-microsoft-graph-attack-simulation-simulation-user-coverage
- name: attackSimulationTrainingUserCoverage
  property_count: 3
  slug: microsoft-entra-microsoft-graph-attack-simulation-training-user-coverage
- name: microsoft.graph.auditLogRoot
  property_count: 5
  slug: microsoft-entra-microsoft-graph-audit-log-root
- name: backupPolicyReport
  property_count: 4
  slug: microsoft-entra-microsoft-graph-backup-policy-report
- name: microsoft.graph.backupReport
  property_count: 2
  slug: microsoft-entra-microsoft-graph-backup-report
- name: microsoft.graph.copilotReportRoot
  property_count: 2
  slug: microsoft-entra-microsoft-graph-copilot-report-root
- name: microsoft.graph.customCalloutExtension
  property_count: 7
  slug: microsoft-entra-microsoft-graph-custom-callout-extension
- name: microsoft.graph.customDataProvidedResourceUploadSession
  property_count: 9
  slug: microsoft-entra-microsoft-graph-custom-data-provided-resource-upload-session
- name: microsoft.graph.deviceManagementExportJob
  property_count: 12
  slug: microsoft-entra-microsoft-graph-device-management-export-job
- name: microsoft.graph.deviceManagementReports
  property_count: 3
  slug: microsoft-entra-microsoft-graph-device-management-reports
- name: microsoft.graph.directoryAudit
  property_count: 13
  slug: microsoft-entra-microsoft-graph-directory-audit
- name: microsoft.graph.directoryObject
  property_count: 3
  slug: microsoft-entra-microsoft-graph-directory-object
- name: microsoft.graph.entitlementManagement
  property_count: 19
  slug: microsoft-entra-microsoft-graph-entitlement-management
- name: microsoft.graph.group
  property_count: 82
  slug: microsoft-entra-microsoft-graph-group
- name: microsoft.graph.identityGovernance.run
  property_count: 19
  slug: microsoft-entra-microsoft-graph-identity-governance-run
- name: identityGovernance
  property_count: 8
  slug: microsoft-entra-microsoft-graph-identity-governance
- name: microsoft.graph.identityGovernance.taskReport
  property_count: 14
  slug: microsoft-entra-microsoft-graph-identity-governance-task-report
- name: microsoft.graph.identityGovernance.userProcessingResult
  property_count: 14
  slug: microsoft-entra-microsoft-graph-identity-governance-user-processing-result
- name: microsoft.graph.identityGovernance.workflow
  property_count: 27
  slug: microsoft-entra-microsoft-graph-identity-governance-workflow
- name: identityProtectionRoot
  property_count: 5
  slug: microsoft-entra-microsoft-graph-identity-protection-root
- name: microsoft.graph.partners.billing.azureUsage
  property_count: 4
  slug: microsoft-entra-microsoft-graph-partners-billing-azure-usage
- name: microsoft.graph.partners.billing.billingReconciliation
  property_count: 4
  slug: microsoft-entra-microsoft-graph-partners-billing-billing-reconciliation
- name: microsoft.graph.partners.billing.billing
  property_count: 7
  slug: microsoft-entra-microsoft-graph-partners-billing-billing
- name: microsoft.graph.partners.billing.manifest
  property_count: 12
  slug: microsoft-entra-microsoft-graph-partners-billing-manifest
- name: microsoft.graph.partners.billing.operation
  property_count: 5
  slug: microsoft-entra-microsoft-graph-partners-billing-operation
- name: microsoft.graph.partners
  property_count: 3
  slug: microsoft-entra-microsoft-graph-partners
- name: microsoft.graph.printUsageByPrinter
  property_count: 15
  slug: microsoft-entra-microsoft-graph-print-usage-by-printer
- name: microsoft.graph.printUsageByUser
  property_count: 14
  slug: microsoft-entra-microsoft-graph-print-usage-by-user
- name: microsoft.graph.privilegedAccessGroupAssignmentScheduleInstance
  property_count: 13
  slug: microsoft-entra-microsoft-graph-privileged-access-group-assignment-schedule-instance
- name: microsoft.graph.privilegedAccessGroupAssignmentScheduleRequest
  property_count: 21
  slug: microsoft-entra-microsoft-graph-privileged-access-group-assignment-schedule-request
- name: microsoft.graph.privilegedAccessGroupAssignmentSchedule
  property_count: 15
  slug: microsoft-entra-microsoft-graph-privileged-access-group-assignment-schedule
- name: microsoft.graph.privilegedAccessGroupEligibilityScheduleInstance
  property_count: 11
  slug: microsoft-entra-microsoft-graph-privileged-access-group-eligibility-schedule-instance
- name: microsoft.graph.provisioningObjectSummary
  property_count: 18
  slug: microsoft-entra-microsoft-graph-provisioning-object-summary
- name: microsoft.graph.readingAssignmentSubmission
  property_count: 23
  slug: microsoft-entra-microsoft-graph-reading-assignment-submission
- name: microsoft.graph.readingCoachPassage
  property_count: 11
  slug: microsoft-entra-microsoft-graph-reading-coach-passage
- name: microsoft.graph.reflectCheckInResponse
  property_count: 12
  slug: microsoft-entra-microsoft-graph-reflect-check-in-response
- name: microsoft.graph.relyingPartyDetailedSummary
  property_count: 13
  slug: microsoft-entra-microsoft-graph-relying-party-detailed-summary
- name: reportRoot
  property_count: 8
  slug: microsoft-entra-microsoft-graph-report-root
- name: report
  property_count: 2
  slug: microsoft-entra-microsoft-graph-report
- name: microsoft.graph.reportsRoot
  property_count: 6
  slug: microsoft-entra-microsoft-graph-reports-root
- name: microsoft.graph.riskDetection
  property_count: 21
  slug: microsoft-entra-microsoft-graph-risk-detection
- name: microsoft.graph.riskyServicePrincipalHistoryItem
  property_count: 14
  slug: microsoft-entra-microsoft-graph-risky-service-principal-history-item
- name: microsoft.graph.riskyServicePrincipal
  property_count: 12
  slug: microsoft-entra-microsoft-graph-risky-service-principal
- name: microsoft.graph.riskyUserHistoryItem
  property_count: 14
  slug: microsoft-entra-microsoft-graph-risky-user-history-item
- name: microsoft.graph.riskyUser
  property_count: 11
  slug: microsoft-entra-microsoft-graph-risky-user
- name: microsoft.graph.securityReportsRoot
  property_count: 2
  slug: microsoft-entra-microsoft-graph-security-reports-root
- name: microsoft.graph.servicePrincipalRiskDetection
  property_count: 22
  slug: microsoft-entra-microsoft-graph-service-principal-risk-detection
- name: microsoft.graph.signIn
  property_count: 31
  slug: microsoft-entra-microsoft-graph-sign-in
- name: microsoft.graph.speakerAssignmentSubmission
  property_count: 21
  slug: microsoft-entra-microsoft-graph-speaker-assignment-submission
- name: microsoft.graph.termsOfUseContainer
  property_count: 4
  slug: microsoft-entra-microsoft-graph-terms-of-use-container
- name: microsoft.graph.userConsentRequest
  property_count: 10
  slug: microsoft-entra-microsoft-graph-user-consent-request
- name: microsoft.graph.userRegistrationDetails
  property_count: 17
  slug: microsoft-entra-microsoft-graph-user-registration-details
- name: userRegistrationFeatureSummary
  property_count: 5
  slug: microsoft-entra-microsoft-graph-user-registration-feature-summary
- name: microsoft.graph.user
  property_count: 139
  slug: microsoft-entra-microsoft-graph-user
- name: ODataReference
  property_count: 1
  slug: microsoft-entra-odata-reference
- name: ODataError
  property_count: 1
  slug: microsoft-entra-odataerror
- name: ODataReference
  property_count: 1
  slug: microsoft-entra-odatareference
- name: PasswordCredential
  property_count: 6
  slug: microsoft-entra-password-credential
- name: PasswordCredential
  property_count: 6
  slug: microsoft-entra-passwordcredential
- name: PasswordProfile
  property_count: 3
  slug: microsoft-entra-passwordprofile
- name: PermissionScope
  property_count: 8
  slug: microsoft-entra-permissionscope
- name: RequiredResourceAccess
  property_count: 2
  slug: microsoft-entra-requiredresourceaccess
- name: ServicePrincipalCollectionResponse
  property_count: 4
  slug: microsoft-entra-service-principal-collection-response
- name: ServicePrincipal
  property_count: 20
  slug: microsoft-entra-service-principal
- name: ServicePrincipal
  property_count: 20
  slug: microsoft-entra-serviceprincipal
- name: ServicePrincipalCollectionResponse
  property_count: 4
  slug: microsoft-entra-serviceprincipalcollectionresponse
- name: SpaApplication
  property_count: 1
  slug: microsoft-entra-spaapplication
- name: UserCollectionResponse
  property_count: 4
  slug: microsoft-entra-user-collection-response
- name: Microsoft Entra User
  property_count: 39
  slug: microsoft-entra-user
- name: UserCollectionResponse
  property_count: 4
  slug: microsoft-entra-usercollectionresponse
- name: WebApplication
  property_count: 4
  slug: microsoft-entra-webapplication
json_structures:
- name: Microsoft Entra Graph Identity Api Application Structure
  property_count: 5
  slug: microsoft-entra-graph-identity-api-application-structure
- name: Microsoft Entra Graph Identity App Role Assignment Collection Response Structure
  property_count: 4
  slug: microsoft-entra-graph-identity-app-role-assignment-collection-response-structure
- name: Microsoft Entra Graph Identity App Role Assignment Structure
  property_count: 8
  slug: microsoft-entra-graph-identity-app-role-assignment-structure
- name: Microsoft Entra Graph Identity App Role Structure
  property_count: 6
  slug: microsoft-entra-graph-identity-app-role-structure
- name: Microsoft Entra Graph Identity Application Collection Response Structure
  property_count: 4
  slug: microsoft-entra-graph-identity-application-collection-response-structure
- name: Microsoft Entra Graph Identity Application Structure
  property_count: 13
  slug: microsoft-entra-graph-identity-application-structure
- name: Microsoft Entra Graph Identity Assigned License Structure
  property_count: 2
  slug: microsoft-entra-graph-identity-assigned-license-structure
- name: Microsoft Entra Graph Identity Directory Object Collection Response Structure
  property_count: 4
  slug: microsoft-entra-graph-identity-directory-object-collection-response-structure
- name: Microsoft Entra Graph Identity Directory Object Structure
  property_count: 3
  slug: microsoft-entra-graph-identity-directory-object-structure
- name: Microsoft Entra Graph Identity Group Collection Response Structure
  property_count: 4
  slug: microsoft-entra-graph-identity-group-collection-response-structure
- name: Microsoft Entra Graph Identity Group Structure
  property_count: 18
  slug: microsoft-entra-graph-identity-group-structure
- name: Microsoft Entra Graph Identity Key Credential Structure
  property_count: 7
  slug: microsoft-entra-graph-identity-key-credential-structure
- name: Microsoft Entra Graph Identity O Data Error Structure
  property_count: 1
  slug: microsoft-entra-graph-identity-o-data-error-structure
- name: Microsoft Entra Graph Identity O Data Reference Structure
  property_count: 1
  slug: microsoft-entra-graph-identity-o-data-reference-structure
- name: Microsoft Entra Graph Identity Password Credential Structure
  property_count: 6
  slug: microsoft-entra-graph-identity-password-credential-structure
- name: Microsoft Entra Graph Identity Password Profile Structure
  property_count: 3
  slug: microsoft-entra-graph-identity-password-profile-structure
- name: Microsoft Entra Graph Identity Permission Scope Structure
  property_count: 8
  slug: microsoft-entra-graph-identity-permission-scope-structure
- name: Microsoft Entra Graph Identity Required Resource Access Structure
  property_count: 2
  slug: microsoft-entra-graph-identity-required-resource-access-structure
- name: Microsoft Entra Graph Identity Service Principal Collection Response Structure
  property_count: 4
  slug: microsoft-entra-graph-identity-service-principal-collection-response-structure
- name: Microsoft Entra Graph Identity Service Principal Structure
  property_count: 20
  slug: microsoft-entra-graph-identity-service-principal-structure
- name: Microsoft Entra Graph Identity Spa Application Structure
  property_count: 1
  slug: microsoft-entra-graph-identity-spa-application-structure
- name: Microsoft Entra Graph Identity User Collection Response Structure
  property_count: 4
  slug: microsoft-entra-graph-identity-user-collection-response-structure
- name: Microsoft Entra Graph Identity User Structure
  property_count: 31
  slug: microsoft-entra-graph-identity-user-structure
- name: Microsoft Entra Graph Identity Web Application Structure
  property_count: 4
  slug: microsoft-entra-graph-identity-web-application-structure
- name: Microsoft Entra Structure
  property_count: 0
  slug: microsoft-entra-structure
jsonld:
- class_count: 0
  name: Microsoft Entra Context
  property_count: 5
  slug: microsoft-entra-context
- class_count: 0
  name: Microsoft Entra Graph Identity Context
  property_count: 0
  slug: microsoft-entra-graph-identity-context
layout: provider
mcp_servers:
- description: Microsoft's hosted, preview MCP server that lets AI agents query enterprise data in a Microsoft Entra tenant in natural language; it translates requests into read-only Microsoft Graph API calls, honor
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-11-05'
name: Microsoft Entra
nav: Providers
network: true
overview: 'Microsoft Entra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Audit Logs.audit Log Root API, Audit Logs.directory Audit API, Audit Logs.provisioning Object Summary API, and 39 more. Tagged areas include Identity and Access Management, Authentication, Azure AD, Entra, and Identity.


  The Microsoft Entra catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Entra''s developer surface includes documentation, authentication, developer portal, getting-started guide, engineering blog, support, changelog, and 60 more developer resources.'
plans:
- name: Microsoft Entra Plans Pricing
  plan_count: 10
  slug: microsoft-entra-plans-pricing
- name: Microsoft Entra Price Estimates
  plan_count: 0
  slug: microsoft-entra-price-estimates
random_paper: 5
rate_limits:
- limit_count: 5
  name: Microsoft Entra Rate Limits
  slug: microsoft-entra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Microsoft Entra — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-entra-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Microsoft Entra API Rules
  rule_count: 43
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 5
  slug: microsoft-entra-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Microsoft Entra API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: microsoft-entra-spectral-rules
scopes:
- name: Microsoft Entra Scopes
  scope_count: 13
  slug: microsoft-entra-scopes
  summary_line: 13 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.57
  coverage:
    artifact_dirs: 47
    catalog_earned: 87.0
    catalog_earned_first_party: 24.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 62.8
    developer_ergonomics: 68.7
    discoverability: 86.7
    operational_transparency: 83.3
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-entra/microsoft-entra-2026-06-20T185457.png
security:
- kind: authentication
  name: Microsoft Entra Authentication
  slug: microsoft-entra-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Entra Domain Security
  slug: microsoft-entra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Entra Vulnerability Disclosure
  slug: microsoft-entra-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Entra Trust Center
  slug: microsoft-entra-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: microsoft-entra-provision-user
  slug: microsoft-entra-provision-user
  url: https://artifacts.apis.io/microsoft-entra/skills/microsoft-entra-provision-user.md
- name: microsoft-entra-rotate-application-secret
  slug: microsoft-entra-rotate-application-secret
  url: https://artifacts.apis.io/microsoft-entra/skills/microsoft-entra-rotate-application-secret.md
slug: microsoft-entra
tags:
- Identity and Access Management
- Authentication
- Azure AD
- Entra
- Identity
- Identity Governance
- Microsoft
- Network Security
- Security
- Zero Trust
- Identity Federation
use_cases:
- description: Implement zero trust architecture with identity-based access controls, conditional access policies, and continuous verification.
  name: Zero Trust Implementation
- description: Synchronize and manage identities across on-premises Active Directory and cloud environments.
  name: Hybrid Identity Management
- description: Enable SSO for thousands of SaaS and on-premises applications with SAML, OIDC, and password-based authentication.
  name: Application Single Sign-On
- description: Automate user lifecycle management with SCIM-based provisioning and deprovisioning across integrated applications.
  name: Automated User Provisioning
- description: Create, secure, and monitor identities for AI agents with authentication, authorization, and lifecycle management.
  name: AI Agent Identity Management
website: https://www.microsoft.com/
---
