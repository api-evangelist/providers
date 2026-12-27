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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: ThreatLocker Agentic Access
  operation_count: 83
  slug: threatlocker-agentic-access
  summary_line: 83 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Application API from ThreatLocker — 6 operation(s) for application.
  name: ThreatLocker Application API
  phrasing_intents:
  - id: getPortalapiApplicationApplicationGetById
    intent: Get an application by ID
    question: How do I look up an application by its ID?
  - id: getPortalapiApplicationApplicationGetForNetworkPolicyProcessById
    intent: Get an application for network policy
    question: How do I get an application's details for a network policy process?
  - id: getPortalapiApplicationApplicationGetResearchDetailsById
    intent: Get research details for an application
    question: How do I get research details for an application?
  - id: getPortalapiApplicationApplicationGetForMaintenanceMode
    intent: Get maintenance options for an OS
    question: Which applications can I schedule maintenance for on Windows?
  - id: postPortalapiApplicationApplicationGetMatchingList
    intent: Find applications matching a file
    question: How do I find applications that match a file hash or path?
  - id: postPortalapiApplicationApplicationGetForApplicationOptions
    intent: Load application options for a host
    question: How do I load the application options for a host?
  phrasing_ops: 6
  slug: threatlocker-application-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Computer API from ThreatLocker — 21 operation(s) for computer.
  name: ThreatLocker Computer API
  phrasing_intents:
  - id: postPortalapiComputerComputerGetByAllParameters
    intent: Search computers by name, group or action
    question: How do I find computers in a specific group that are in learning mode?
  - id: getPortalapiComputerComputerGetForEditById
    intent: Get a computer's details for editing
    question: What settings does a specific computer have before I edit it?
  - id: patchPortalapiComputerComputerUpdateForEdit
    intent: Update a computer's settings
    question: How do I change a computer's proxy settings or aliases?
  - id: postPortalapiComputerComputerUpdateBaselineRescan
    intent: Rescan a computer's baseline
    question: How do I force a computer to re-scan its baseline?
  - id: postPortalapiComputerComputerUpdateShouldRestartByIds
    intent: Restart the service on selected computers
    question: How do I restart the ThreatLocker service on several computers at once?
  - id: postPortalapiComputerComputerUpdateShouldRestartByOrganization
    intent: Restart the service on all computers in an organization
    question: How do I restart the service on every computer in an organization?
  - id: postPortalapiComputerComputerMoveToOtherOrganization
    intent: Move computers to another organization
    question: How do I move computers to a different organization?
  - id: postPortalapiComputerComputerEnableProtection
    intent: Enable protection on a computer
    question: Can I turn on protection for a computer through the API?
  phrasing_ops: 21
  slug: threatlocker-computer-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The ComputerCheckin API from ThreatLocker — 1 operation(s) for computercheckin.
  name: ThreatLocker Computer Checkin API
  phrasing_intents:
  - id: postPortalapiComputerCheckinComputerCheckinGetByParameters
    intent: Get a computer's check-in history
    question: When did a computer last check in to ThreatLocker?
  phrasing_ops: 1
  slug: threatlocker-computercheckin-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The ComputerGroup API from ThreatLocker — 4 operation(s) for computergroup.
  name: ThreatLocker Computer Group API
  phrasing_intents:
  - id: getPortalapiComputerGroupComputerGroupGetGroupAndComputer
    intent: Get a computer group with its computers
    question: Which computers are in a particular computer group?
  - id: getPortalapiComputerGroupComputerGroupGetDropdownByOrganizationId
    intent: Get computer groups for an organization
    question: Which computer groups does ThreatLocker manage for my organization?
  - id: getPortalapiComputerGroupComputerGroupGetForPermitApplication
    intent: Get computer groups for a permit application
    question: Which computer groups can I select for a permit application?
  - id: getPortalapiComputerGroupComputerGroupGetForDownload
    intent: Get installers for a computer group
    question: How do I download installers for a computer group?
  phrasing_ops: 4
  slug: threatlocker-computergroup-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The MaintenanceMode API from ThreatLocker — 4 operation(s) for maintenancemode.
  name: ThreatLocker Maintenance Mode API
  phrasing_intents:
  - id: getPortalapiMaintenanceModeMaintenanceModeGetByComputerId
    intent: Get a computer's maintenance schedule
    question: Is a particular computer on maintenance right now?
  - id: postPortalapiMaintenanceModeMaintenanceModeInsert
    intent: Add a computer to maintenance
    question: How do I put a computer into maintenance mode?
  - id: patchPortalapiMaintenanceModeMaintenanceModeEndById
    intent: End a computer's maintenance mode
    question: How do I end maintenance mode on a computer early?
  - id: postPortalapiMaintenanceModeMaintenanceModeUpdateEndDateTimeForSpecificDate
    intent: Change a computer's maintenance end date
    question: Can I push back the end date of maintenance on one computer?
  phrasing_ops: 4
  slug: threatlocker-maintenancemode-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The OnlineDevices API from ThreatLocker — 1 operation(s) for onlinedevices.
  name: ThreatLocker Online Devices API
  phrasing_intents:
  - id: getPortalapiOnlineDevicesOnlineDevicesGetByParameters
    intent: List online devices
    question: Which devices are currently online?
  phrasing_ops: 1
  slug: threatlocker-onlinedevices-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Organization API from ThreatLocker — 3 operation(s) for organization.
  name: ThreatLocker Organization API
  phrasing_intents:
  - id: getPortalapiOrganizationOrganizationGetAuthKeyById
    intent: Get the organization's auth key
    question: What is my organization's auth key?
  - id: postPortalapiOrganizationOrganizationUpdateAuthKeyById
    intent: Generate a new auth key
    question: How do I rotate the organization's auth key?
  - id: getPortalapiOrganizationOrganizationGetForMoveComputers
    intent: List organizations for moving computers
    question: Which organizations can I move computers into?
  phrasing_ops: 3
  slug: threatlocker-organization-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Policy API from ThreatLocker — 1 operation(s) for policy.
  name: ThreatLocker Policy API
  phrasing_intents:
  - id: getPortalapiPolicyPolicyGetById
    intent: Get a policy by ID
    question: How do I look up a single policy by its ID?
  phrasing_ops: 1
  slug: threatlocker-policy-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Report API from ThreatLocker — 2 operation(s) for report.
  name: ThreatLocker Report API
  phrasing_intents:
  - id: getPortalapiReportReportGetByOrganizationId
    intent: Get report data for an organization
    question: Can I fetch the report data for one organization?
  - id: postPortalapiReportReportGetDynamicData
    intent: Generate report data for a date range
    question: How do I generate report data for a specific date range?
  phrasing_ops: 2
  slug: threatlocker-report-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The SaveSearch API from ThreatLocker — 3 operation(s) for savesearch.
  name: ThreatLocker Save Search API
  phrasing_intents:
  - id: postPortalapiSaveSearchSaveSearchGetByPage
    intent: Get a saved search
    question: How do I fetch the results of a saved search?
  - id: postPortalapiSaveSearchSaveSearchInsert
    intent: Save a search
    question: How do I save a search so I can run it again?
  - id: deletePortalapiSaveSearchSaveSearchDeleteById
    intent: Delete a saved search
    question: How do I delete a saved search?
  phrasing_ops: 3
  slug: threatlocker-savesearch-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The ScheduledAgentAction API from ThreatLocker — 6 operation(s) for scheduledagentaction.
  name: ThreatLocker Scheduled Agent Action API
  phrasing_intents:
  - id: getPortalapiScheduledAgentActionList
    intent: List scheduled agent actions
    question: Which scheduled agent actions are set up in ThreatLocker?
  - id: getPortalapiScheduledAgentActionAppliesTo
    intent: List valid Applies To records
    question: Which operating systems can a scheduled agent action apply to?
  - id: getPortalapiScheduledAgentActionGetForHydration
    intent: Get a scheduled agent action
    question: How do I see the details of one scheduled agent action?
  - id: postPortalapiScheduledAgentActionGetByParameters
    intent: Filter scheduled agent actions
    question: Can I sort scheduled agent actions by schedule date?
  - id: postPortalapiScheduledAgentAction
    intent: Schedule an agent action
    question: How do I schedule a version update for my agents?
  - id: postPortalapiScheduledAgentActionAbort
    intent: Abort scheduled agent actions
    question: How do I stop a scheduled agent action before it runs?
  phrasing_ops: 6
  slug: threatlocker-scheduledagentaction-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The SystemAudit API from ThreatLocker — 3 operation(s) for systemaudit.
  name: ThreatLocker System Audit API
  phrasing_intents:
  - id: postPortalapiSystemAuditSystemAuditGetForHealthCenter
    intent: Search system audit login attempts
    question: Which users failed to log in to the portal in the last 30 days?
  - id: getPortalapiSystemAuditSystemAuditGetLoginAttemptFiltersForHealthCenter
    intent: Get login attempt filters for audit
    question: Which email addresses and IP addresses have shown up in system audit login attempts?
  - id: postPortalapiSystemAuditSystemAuditGetByParameters
    intent: Search system audit records
    question: Can I search system audit records by username, action or IP address?
  phrasing_ops: 3
  slug: threatlocker-systemaudit-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Tag API from ThreatLocker — 3 operation(s) for tag.
  name: ThreatLocker Tag API
  phrasing_intents:
  - id: getPortalapiTagTagGetById
    intent: Look up a tag by ID
    question: How do I fetch a tag's details when I know its ID?
  - id: getPortalapiTagTagGetDowndownOptionsByOrganizationId
    intent: Get dropdown options for tags
    question: What tags appear in the tag dropdown for my organization?
  - id: postPortalapiTagTagUpdate
    intent: Update a tag
    question: How do I rename an existing tag?
  phrasing_ops: 3
  slug: threatlocker-tag-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The ThreatLockerVersion API from ThreatLocker — 1 operation(s) for threatlockerversion.
  name: ThreatLocker Threat Locker Version API
  phrasing_intents:
  - id: getPortalapiThreatLockerVersionThreatLockerVersionGetForDropdownList
    intent: List ThreatLocker versions for a dropdown
    question: Which ThreatLocker versions can I choose from in the portal?
  phrasing_ops: 1
  slug: threatlocker-threatlockerversion-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The UploadRequest API from ThreatLocker — 2 operation(s) for uploadrequest.
  name: ThreatLocker Upload Request API
  phrasing_intents:
  - id: postPortalapiUploadRequestUploadRequestInsert
    intent: Submit a file for upload
    question: How do I submit a file to the ThreatLocker portal for upload?
  - id: postPortalapiUploadRequestUploadRequestGet
    intent: Look up an upload request
    question: Has the portal already received an upload request for a file?
  phrasing_ops: 2
  slug: threatlocker-uploadrequest-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The VDIHyperV API from ThreatLocker — 1 operation(s) for vdihyperv.
  name: ThreatLocker VDI Hyper V API
  phrasing_intents:
  - id: postPortalapiVDIHyperVVDIHyperVGetTestingEnvironmentDetails
    intent: Get details of a VDI Hyper-V testing environment
    question: What details are available for a VDI Hyper-V testing environment?
  phrasing_ops: 1
  slug: threatlocker-vdihyperv-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Action Log API from ThreatLocker — 9 operation(s) for action log.
  name: ThreatLocker Action Log API
  phrasing_intents:
  - id: postPortalapiActionLogActionLogGetByParametersV2
    intent: Search action logs by type and filter
    question: How do I find every file write or registry change made on a computer?
  - id: getPortalapiActionLogActionLogGetAllForFileHistory
    intent: Get file access history for a hostname
    question: Who was allowed or blocked access to a file on a specific host?
  - id: getPortalapiActionLogActionLogGetAllForFileHistoryV2
    intent: List file history for a computer ID
    question: Can I get the file history for a computer by its ID?
  - id: getPortalapiActionLogActionLogGetById
    intent: Get an action log by ID
    question: How do I look up one action log by its ID?
  - id: getPortalapiActionLogActionLogGetByIdV2
    intent: Get an action log by its E ID
    question: How do I fetch an action log using its E ID?
  - id: postPortalapiActionLogActionLogGetTestingEnvironmentDetailsById
    intent: Get testing environment details for a file
    question: How do I see the testing environment details for a file approval request?
  - id: postPortalapiActionLogActionLogGetPolicyConditionsForPermitApplication
    intent: Get policy conditions for a permit request
    question: What policy conditions apply to a permit application?
  - id: postPortalapiActionLogActionLogGetSearchString
    intent: Get a saved search string for action logs
    question: How do I retrieve the search string saved for a search?
  phrasing_ops: 9
  slug: threatlocker-action-log-api
- baseURL: https://portalapi.threatlocker.com/portalapi/
  baseurl_source: declared
  description: The Approval Request API from ThreatLocker — 12 operation(s) for approval request.
  name: ThreatLocker Approval Request API
  phrasing_intents:
  - id: getPortalapiApprovalRequestApprovalRequestGetById
    intent: Get an approval request by ID
    question: How do I look up one approval request by its ID?
  - id: getPortalapiApprovalRequestApprovalRequestGetFileDownloadDetailsById
    intent: Get file download details for an approval request
    question: How do I get the file download details for an approval request?
  - id: getPortalapiApprovalRequestApprovalRequestGetPermitApplicationById
    intent: Get a permit application for an approval request
    question: How do I see the permit application details behind an approval request?
  - id: postPortalapiApprovalRequestApprovalRequestPermitApplication
    intent: Approve a permit application request
    question: How do I approve a permit application request?
  - id: getPortalapiApprovalRequestApprovalRequestGetStorageApprovalById
    intent: Get a storage approval request
    question: How do I look up a storage approval request by ID?
  - id: postPortalapiApprovalRequestApprovalRequestPermitStorageApproval
    intent: Approve a storage approval request
    question: How do I approve a storage approval request?
  - id: postPortalapiApprovalRequestApprovalRequestGetByParameters
    intent: Search approval requests
    question: How do I find approval requests by status or request type?
  - id: getPortalapiApprovalRequestApprovalRequestGetCount
    intent: Count pending approval requests
    question: How many approval requests are pending?
  phrasing_ops: 12
  slug: threatlocker-approval-request-api
artifact_total: 48
asyncapis:
- description: ''
  name: Threatlocker Webhooks
  slug: threatlocker-webhooks
collections:
- collection_type: open
  name: Portal Action Log API
  slug: open-threatlocker-actionlog-api
- collection_type: open
  name: Portal Application API
  slug: open-threatlocker-application-api
- collection_type: open
  name: Portal Approval Request API
  slug: open-threatlocker-approvalrequest-api
- collection_type: open
  name: Portal Computer API
  slug: open-threatlocker-computer-api
- collection_type: open
  name: Portal Computer Checkin API
  slug: open-threatlocker-computercheckin-api
- collection_type: open
  name: Portal Computer Group API
  slug: open-threatlocker-computergroup-api
- collection_type: open
  name: Portal Maintenance Mode API
  slug: open-threatlocker-maintenancemode-api
- collection_type: open
  name: Portal Online Devices API
  slug: open-threatlocker-onlinedevices-api
- collection_type: open
  name: Portal Organization API
  slug: open-threatlocker-organization-api
- collection_type: open
  name: Portal Policy API
  slug: open-threatlocker-policy-api
- collection_type: open
  name: PortalAPI
  slug: open-threatlocker-portal-openapi-original
- collection_type: open
  name: Portal Report API
  slug: open-threatlocker-report-api
- collection_type: open
  name: Portal Save Search API
  slug: open-threatlocker-savesearch-api
- collection_type: open
  name: Portal Scheduled Agent Action API
  slug: open-threatlocker-scheduledagentaction-api
- collection_type: open
  name: Portal System Audit API
  slug: open-threatlocker-systemaudit-api
- collection_type: open
  name: Portal Tag API
  slug: open-threatlocker-tag-api
- collection_type: open
  name: Portal Threat Locker Version API
  slug: open-threatlocker-threatlockerversion-api
- collection_type: open
  name: Portal Upload Request API
  slug: open-threatlocker-uploadrequest-api
- collection_type: open
  name: Portal VDI Hyper V API
  slug: open-threatlocker-vdihyperv-api
common:
- group: commercial
  href: https://artifacts.apis.io/threatlocker/plans/threatlocker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/threatlocker-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.threatlocker.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/threatlocker/capabilities/threatlocker-capability-edges.yml
  title: ThreatLocker Business Capability Map
  type: CapabilityMap
  url: capabilities/threatlocker-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/threatlocker/agentic-access/threatlocker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/threatlocker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/threatlocker/security/threatlocker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threatlocker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.threatlocker.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://threatlocker.kb.help/api-documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://threatlocker.kb.help/api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://portalapi.threatlocker.com/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://threatlocker.kb.help/getting-started-with-threatlocker-portalapis/
- group: operate
  title: ''
  type: Support
  url: https://threatlocker.kb.help/
- group: operate
  title: ''
  type: HelpCenter
  url: https://threatlocker.kb.help/
- group: company
  title: ''
  type: Blog
  url: https://www.threatlocker.com/resources/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.threatlocker.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.threatlocker.com/try-threatlocker
- group: start
  title: ''
  type: Login
  url: https://portal.threatlocker.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.threatlocker.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.threatlocker.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://threatlockerstatus.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://threatlocker.kb.help/portal-release-notes/
- group: operate
  href: https://artifacts.apis.io/threatlocker/changelog/threatlocker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/threatlocker-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://threatlocker.kb.help/compliance/
- group: auth
  href: https://artifacts.apis.io/threatlocker/security/threatlocker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/threatlocker-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/threatlocker/llms/threatlocker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threatlocker-llms.txt
- group: design
  href: https://artifacts.apis.io/threatlocker/lifecycle/threatlocker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/threatlocker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/threatlocker/conformance/threatlocker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threatlocker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/threatlocker/mcp/threatlocker-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/threatlocker-mcp.yml
- group: agent
  href: https://artifacts.apis.io/threatlocker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/threatlocker/packages/threatlocker-packages.yml
  title: ''
  type: Packages
  url: packages/threatlocker-packages.yml
- group: design
  href: https://artifacts.apis.io/threatlocker/asyncapi/threatlocker-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/threatlocker-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/threatlocker/authentication/threatlocker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/threatlocker-authentication.yml
- group: design
  href: https://artifacts.apis.io/threatlocker/errors/threatlocker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/threatlocker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/threatlocker/conventions/threatlocker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/threatlocker-conventions.yml
- group: design
  href: https://artifacts.apis.io/threatlocker/data-model/threatlocker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threatlocker-data-model.yml
- group: other
  href: https://artifacts.apis.io/threatlocker/overlays/threatlocker-portal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/threatlocker-portal-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/threatlocker/terms/threatlocker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/threatlocker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/threatlocker/privacy/threatlocker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/threatlocker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/threatlocker/eligibility/threatlocker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/threatlocker-eligibility.yml
created: '2026-08-02'
description: ThreatLocker is a Zero Trust endpoint and cloud security platform used by enterprises and managed service providers to enforce least privilege across endpoints, networks, and cloud workloads. Its capabilities include Application Control (allowlisting), Ringfencing, Elevation Control, Storage Control, Network Control / ZTNA, Web Content Control, Patch Management, and ThreatLocker Detect (managed detection and response). The multi-tenant ThreatLocker Portal is exposed programmatically through the PortalAPI — a public OpenAPI 3.0 REST contract covering action logs, applications, approval requests, computers and computer groups, maintenance mode, organizations, policies, reports, saved searches, scheduled agent actions, system audit, tags, upload requests, and agent versions. The platform is deployed as regionally isolated instances (A–H plus AE1, AU1, CA1, EU1, SA1 and a FedRAMP instance), so both the portal and the API are addressed per instance.
finops:
- has_sources: true
  method: derived
  name: ThreatLocker Finops
  primary_unit: ''
  service_category: ''
  slug: threatlocker-finops
  template: true
image: https://cdn.prod.website-files.com/6356c441ce34029b327802bf/6972a0af939532eaa67988e1_ThreatLocker_Generic%20OpenGraph-Meta%20image.png
layout: provider
modified: '2026-10-06'
name: ThreatLocker
nav: Providers
network: true
overview: 'ThreatLocker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Application API, Computer API, Computer Checkin API, and 15 more. Tagged areas include Cybersecurity, Zero Trust, Endpoint Security, Application-Control, and allowlisting.


  The ThreatLocker catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ThreatLocker''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: ThreatLocker Plans Pricing
  plan_count: 1
  slug: threatlocker-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ThreatLocker API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 8
  slug: threatlocker-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.93
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 45.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/threatlocker/threatlocker-2026-08-17T082347.png
security:
- kind: authentication
  name: ThreatLocker Authentication
  slug: threatlocker-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: ThreatLocker Domain Security
  slug: threatlocker-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: ThreatLocker Trust Center
  slug: threatlocker-trust-center
  summary_line: SOC 2 Type II, ISO 27001, FedRAMP
skill_count: 3
skills:
- name: Approve a blocked application in ThreatLocker
  slug: threatlocker-approve-blocked-application
  url: https://artifacts.apis.io/threatlocker/skills/threatlocker-approve-blocked-application.md
- name: Investigate endpoint activity in ThreatLocker
  slug: threatlocker-investigate-endpoint-activity
  url: https://artifacts.apis.io/threatlocker/skills/threatlocker-investigate-endpoint-activity.md
- name: Run a ThreatLocker maintenance window and agent rollout
  slug: threatlocker-maintenance-and-agent-rollout
  url: https://artifacts.apis.io/threatlocker/skills/threatlocker-maintenance-and-agent-rollout.md
slug: threatlocker
tags:
- Cybersecurity
- Zero Trust
- Endpoint Security
- Application-Control
- allowlisting
- Ransomware Prevention
- Privileged Access Management
- Network Access Control
- Managed Detection and Response
- Device Management
- MSP
- Compliance
website: https://www.threatlocker.com/
---
