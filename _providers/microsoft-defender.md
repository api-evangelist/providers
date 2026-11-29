---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 355
  human_in_the_loop: 4
  name: Microsoft Defender Agentic Access
  operation_count: 843
  slug: microsoft-defender-agentic-access
  summary_line: 843 operations · 355 acting · 4 human-in-the-loop
api_count: 3
apis:
- description: Cloud Access Security Broker (CASB) API for discovering, investigating, and governing cloud apps.
  name: Microsoft Defender for Cloud Apps API
  slug: microsoft-defender-for-cloud-apps-api
- description: Access threat intelligence data, indicators of compromise (IOCs), and threat analytics.
  name: Microsoft Defender Threat Intelligence API
  slug: microsoft-defender-threat-intelligence-api
- description: API for email and collaboration protection including anti-phishing, anti-malware, and safe attachments.
  name: Microsoft Defender for Office 365 API
  slug: microsoft-defender-for-office-365-api
- description: Unified extended detection and response API for automating workflows based on shared incident and advanced hunting tables across Microsoft security products.
  name: Microsoft Defender XDR API
  slug: microsoft-defender-xdr-api
- description: API for identity-based attack detection and investigation across on-premises Active Directory and hybrid environments, with sensor management via Microsoft Graph.
  name: Microsoft Defender for Identity API
  slug: microsoft-defender-for-identity-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The reports.securityReportsRoot API from Microsoft Defender — 4 operation(s) for reports.securityreportsroot.
  name: Microsoft Defender Reports.security Reports Root API
  slug: microsoft-defender-reports-securityreportsroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.alert API from Microsoft Defender — 9 operation(s) for security.alert.
  name: Microsoft Defender Security.alert API
  slug: microsoft-defender-security-alert-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.attackSimulationRoot API from Microsoft Defender — 40 operation(s) for security.attacksimulationroot.
  name: Microsoft Defender Security.attack Simulation Root API
  slug: microsoft-defender-security-attacksimulationroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.auditCoreRoot API from Microsoft Defender — 7 operation(s) for security.auditcoreroot.
  name: Microsoft Defender Security.audit Core Root API
  slug: microsoft-defender-security-auditcoreroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.casesRoot API from Microsoft Defender — 85 operation(s) for security.casesroot.
  name: Microsoft Defender Security.cases Root API
  slug: microsoft-defender-security-casesroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.collaborationRoot API from Microsoft Defender — 5 operation(s) for security.collaborationroot.
  name: Microsoft Defender Security.collaboration Root API
  slug: microsoft-defender-security-collaborationroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.identityContainer API from Microsoft Defender — 24 operation(s) for security.identitycontainer.
  name: Microsoft Defender Security.identity Container API
  slug: microsoft-defender-security-identitycontainer-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.incident API from Microsoft Defender — 9 operation(s) for security.incident.
  name: Microsoft Defender Security.incident API
  slug: microsoft-defender-security-incident-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.labelsRoot API from Microsoft Defender — 32 operation(s) for security.labelsroot.
  name: Microsoft Defender Security.labels Root API
  slug: microsoft-defender-security-labelsroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.rulesRoot API from Microsoft Defender — 4 operation(s) for security.rulesroot.
  name: Microsoft Defender Security.rules Root API
  slug: microsoft-defender-security-rulesroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.secureScore API from Microsoft Defender — 3 operation(s) for security.securescore.
  name: Microsoft Defender Security.secure Score API
  slug: microsoft-defender-security-securescore-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.secureScoreControlProfile API from Microsoft Defender — 3 operation(s) for security.securescorecontrolprofile.
  name: Microsoft Defender Security.secure Score Control Profile API
  slug: microsoft-defender-security-securescorecontrolprofile-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.security.Actions API from Microsoft Defender — 1 operation(s) for security.security.actions.
  name: Microsoft Defender Security.security.Actions API
  slug: microsoft-defender-security-security-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.security API from Microsoft Defender — 1 operation(s) for security.security.
  name: Microsoft Defender Security.security API
  slug: microsoft-defender-security-security-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.subjectRightsRequest API from Microsoft Defender — 23 operation(s) for security.subjectrightsrequest.
  name: Microsoft Defender Security.subject Rights Request API
  slug: microsoft-defender-security-subjectrightsrequest-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.tenantDataSecurityAndGovernance API from Microsoft Defender — 16 operation(s) for security.tenantdatasecurityandgovernance.
  name: Microsoft Defender Security.tenant Data Security And Governance API
  slug: microsoft-defender-security-tenantdatasecurityandgovernance-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.threatIntelligence API from Microsoft Defender — 121 operation(s) for security.threatintelligence.
  name: Microsoft Defender Security.threat Intelligence API
  slug: microsoft-defender-security-threatintelligence-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.triggersRoot API from Microsoft Defender — 5 operation(s) for security.triggersroot.
  name: Microsoft Defender Security.triggers Root API
  slug: microsoft-defender-security-triggersroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The security.triggerTypesRoot API from Microsoft Defender — 4 operation(s) for security.triggertypesroot.
  name: Microsoft Defender Security.trigger Types Root API
  slug: microsoft-defender-security-triggertypesroot-api
artifact_total: 113
collections:
- collection_type: open
  name: Microsoft Defender for Endpoint Alerts API
  slug: open-microsoft-defender-alerts-api
- collection_type: open
  name: Microsoft Defender for Endpoint API
  slug: open-microsoft-defender-for-endpoint-api
- collection_type: open
  name: Microsoft Defender for Endpoint Alerts Machines API
  slug: open-microsoft-defender-machines-api
- collection_type: open
  name: Microsoft Defender for Endpoint Alerts Vulnerabilities API
  slug: open-microsoft-defender-vulnerabilities-api
common:
- group: design
  href: https://artifacts.apis.io/microsoft-defender/rules/microsoft-defender-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-defender-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender/rules/microsoft-defender-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-defender-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender/vocabulary/microsoft-defender-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-defender-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender/data-model/microsoft-defender-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-defender-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender/conventions/microsoft-defender-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-defender-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-defender/errors/microsoft-defender-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-defender-error-codes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender/errors/microsoft-defender-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-defender-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender/conformance/microsoft-defender-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-defender-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-defender/llms/microsoft-defender-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-defender-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-defender/well-known/microsoft-defender-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-defender-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-defender/well-known/microsoft-defender-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-defender-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender/hosts/microsoft-defender-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-defender-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender/vendors/microsoft-defender-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-defender-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-defender/packages/microsoft-defender-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-defender-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/azuredevcommunityblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-defender/security/microsoft-defender-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-defender-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-defender/plans/microsoft-defender-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-defender-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-defender/rate-limits/microsoft-defender-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-defender-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-defender/finops/microsoft-defender-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-defender-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/microsoft-defender/capabilities/microsoft-defender-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-defender-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-defender/agentic-access/microsoft-defender-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-defender-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender/security/microsoft-defender-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-defender-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender/security/microsoft-defender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-defender-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender/authentication/microsoft-defender-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-defender-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender/scopes/microsoft-defender-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-defender-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MicrosoftDocs
- group: start
  title: ''
  type: Portal
  url: https://security.microsoft.com
- group: docs
  title: ''
  type: Documentation Hub
  url: https://learn.microsoft.com/en-us/microsoft-365/security/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Developer Changelog
  url: https://developer.microsoft.com/en-us/changelog
- group: auth
  title: ''
  type: Security Blog
  url: https://www.microsoft.com/en-us/security/blog/
- group: other
  title: ''
  type: Microsoft Graph Explorer
  url: https://developer.microsoft.com/en-us/graph/graph-explorer
- group: auth
  title: ''
  type: Authentication Overview
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: auth
  title: ''
  type: Security Pricing Overview
  url: https://www.microsoft.com/en-us/security/pricing-overview
- group: commercial
  href: https://artifacts.apis.io/microsoft-defender/terms/microsoft-defender-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-defender-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender/privacy/microsoft-defender-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-defender-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender/compliance/microsoft-defender-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-defender-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender/eligibility/microsoft-defender-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-defender-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-defender/ai-preferences/microsoft-defender-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-defender-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-defender/data-license/microsoft-defender-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-defender-data-license.yml
coverage:
  checked: '2026-11-12'
  detail: Every Defender API (XDR at api.security.microsoft.com, Graph security, Cloud Apps tenant portals) requires an Entra ID app registration in a licensed Defender tenant; the security.microsoft.com portal root redirects to login.microsoftonline.com, while the vendor Graph OpenAPI and learn.microsoft.com reference stay public.
  evidence:
  - status: 302
    url: https://security.microsoft.com/
  - status: 200
    url: https://learn.microsoft.com/en-us/defender-endpoint/api/exposed-apis-list
  reason: auth-required
  state: gated
created: '2024-01-15'
description: Collection of Microsoft Defender security APIs for threat protection, endpoint security, and security operations, spanning Defender XDR (api.security.microsoft.com), Defender for Endpoint, Defender for Cloud Apps, Defender Threat Intelligence and Office 365 via Microsoft Graph security, and Defender for Cloud through the Azure Resource Manager Microsoft.Security provider whose OpenAPI is published in Azure/azure-rest-api-specs.
finops:
- has_sources: true
  method: derived
  name: Microsoft Defender Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-defender-finops
  template: true
image: https://www.microsoft.com/favicon.ico
json_schemas:
- name: Microsoft Defender for Endpoint Alert
  property_count: 29
  slug: microsoft-defender-alert
- name: AlertComment
  property_count: 3
  slug: microsoft-defender-alertcomment
- name: AlertEvidence
  property_count: 25
  slug: microsoft-defender-alertevidence
- name: AlertUpdate
  property_count: 5
  slug: microsoft-defender-alertupdate
- name: Base collection pagination and count responses
  property_count: 2
  slug: microsoft-defender-base-collection-pagination-count-response
- name: IpAddress
  property_count: 4
  slug: microsoft-defender-ipaddress
- name: Machine
  property_count: 21
  slug: microsoft-defender-machine
- name: MachineReference
  property_count: 4
  slug: microsoft-defender-machinereference
- name: microsoft.graph.alert
  property_count: 41
  slug: microsoft-defender-microsoft-graph-alert
- name: attackSimulationRepeatOffender
  property_count: 3
  slug: microsoft-defender-microsoft-graph-attack-simulation-repeat-offender
- name: attackSimulationSimulationUserCoverage
  property_count: 6
  slug: microsoft-defender-microsoft-graph-attack-simulation-simulation-user-coverage
- name: attackSimulationTrainingUserCoverage
  property_count: 3
  slug: microsoft-defender-microsoft-graph-attack-simulation-training-user-coverage
- name: microsoft.graph.authoredNote
  property_count: 5
  slug: microsoft-defender-microsoft-graph-authored-note
- name: computeRightsAndInheritanceResult
  property_count: 4
  slug: microsoft-defender-microsoft-graph-compute-rights-and-inheritance-result
- name: deviceMetadata
  property_count: 4
  slug: microsoft-defender-microsoft-graph-device-metadata
- name: microsoft.graph.endUserNotification
  property_count: 13
  slug: microsoft-defender-microsoft-graph-end-user-notification
- name: microsoft.graph.group
  property_count: 82
  slug: microsoft-defender-microsoft-graph-group
- name: microsoft.graph.landingPage
  property_count: 13
  slug: microsoft-defender-microsoft-graph-landing-page
- name: mailboxSettings
  property_count: 10
  slug: microsoft-defender-microsoft-graph-mailbox-settings
- name: microsoft.graph.payload
  property_count: 24
  slug: microsoft-defender-microsoft-graph-payload
- name: policyLocation
  property_count: 2
  slug: microsoft-defender-microsoft-graph-policy-location
- name: microsoft.graph.policyTenantScope
  property_count: 6
  slug: microsoft-defender-microsoft-graph-policy-tenant-scope
- name: processContentBatchRequest
  property_count: 4
  slug: microsoft-defender-microsoft-graph-process-content-batch-request
- name: microsoft.graph.secureScoreControlProfile
  property_count: 21
  slug: microsoft-defender-microsoft-graph-secure-score-control-profile
- name: microsoft.graph.secureScore
  property_count: 12
  slug: microsoft-defender-microsoft-graph-secure-score
- name: alertComment
  property_count: 4
  slug: microsoft-defender-microsoft-graph-security-alert-comment
- name: microsoft.graph.security.alert
  property_count: 37
  slug: microsoft-defender-microsoft-graph-security-alert
- name: microsoft.graph.security.analyzedEmail
  property_count: 39
  slug: microsoft-defender-microsoft-graph-security-analyzed-email
- name: microsoft.graph.security.auditCoreRoot
  property_count: 3
  slug: microsoft-defender-microsoft-graph-security-audit-core-root
- name: microsoft.graph.security.auditLogQuery
  property_count: 18
  slug: microsoft-defender-microsoft-graph-security-audit-log-query
- name: microsoft.graph.security.auditLogRecord
  property_count: 14
  slug: microsoft-defender-microsoft-graph-security-audit-log-record
- name: microsoft.graph.security.caseOperation
  property_count: 9
  slug: microsoft-defender-microsoft-graph-security-case-operation
- name: microsoft.graph.security.citationTemplate
  property_count: 7
  slug: microsoft-defender-microsoft-graph-security-citation-template
- name: microsoft.graph.security.collaborationRoot
  property_count: 3
  slug: microsoft-defender-microsoft-graph-security-collaboration-root
- name: correlationReason
  property_count: 0
  slug: microsoft-defender-microsoft-graph-security-correlation-reason
- name: microsoft.graph.security.detectionRule
  property_count: 12
  slug: microsoft-defender-microsoft-graph-security-detection-rule
- name: microsoft.graph.security.dispositionReviewStage
  property_count: 5
  slug: microsoft-defender-microsoft-graph-security-disposition-review-stage
- name: microsoft.graph.security.ediscoveryAddToReviewSetOperation
  property_count: 16
  slug: microsoft-defender-microsoft-graph-security-ediscovery-add-to-review-set-operation
- name: microsoft.graph.security.ediscoveryCase
  property_count: 19
  slug: microsoft-defender-microsoft-graph-security-ediscovery-case
- name: microsoft.graph.security.ediscoveryEstimateOperation
  property_count: 18
  slug: microsoft-defender-microsoft-graph-security-ediscovery-estimate-operation
- name: microsoft.graph.security.filePlanDescriptor
  property_count: 12
  slug: microsoft-defender-microsoft-graph-security-file-plan-descriptor
- name: microsoft.graph.security.healthIssue
  property_count: 15
  slug: microsoft-defender-microsoft-graph-security-health-issue
- name: microsoft.graph.security.host
  property_count: 17
  slug: microsoft-defender-microsoft-graph-security-host
- name: huntingQueryResults
  property_count: 3
  slug: microsoft-defender-microsoft-graph-security-hunting-query-results
- name: microsoft.graph.security.identityAccounts
  property_count: 8
  slug: microsoft-defender-microsoft-graph-security-identity-accounts
- name: microsoft.graph.security.identityContainer
  property_count: 8
  slug: microsoft-defender-microsoft-graph-security-identity-container
- name: microsoft.graph.security.incident
  property_count: 22
  slug: microsoft-defender-microsoft-graph-security-incident
- name: microsoft.graph.security.labelsRoot
  property_count: 8
  slug: microsoft-defender-microsoft-graph-security-labels-root
- name: mergeResponse
  property_count: 2
  slug: microsoft-defender-microsoft-graph-security-merge-response
- name: remediationAction
  property_count: 0
  slug: microsoft-defender-microsoft-graph-security-remediation-action
- name: remediationSeverity
  property_count: 0
  slug: microsoft-defender-microsoft-graph-security-remediation-severity
- name: microsoft.graph.securityReportsRoot
  property_count: 2
  slug: microsoft-defender-microsoft-graph-security-reports-root
- name: microsoft.graph.security.retentionEvent
  property_count: 14
  slug: microsoft-defender-microsoft-graph-security-retention-event
- name: microsoft.graph.security.retentionEventType
  property_count: 8
  slug: microsoft-defender-microsoft-graph-security-retention-event-type
- name: microsoft.graph.security.retentionLabel
  property_count: 19
  slug: microsoft-defender-microsoft-graph-security-retention-label
- name: microsoft.graph.security.rulesRoot
  property_count: 3
  slug: microsoft-defender-microsoft-graph-security-rules-root
- name: microsoft.graph.security
  property_count: 19
  slug: microsoft-defender-microsoft-graph-security
- name: microsoft.graph.security.sensorCandidate
  property_count: 6
  slug: microsoft-defender-microsoft-graph-security-sensor-candidate
- name: microsoft.graph.security.sensor
  property_count: 13
  slug: microsoft-defender-microsoft-graph-security-sensor
- name: microsoft.graph.security.settingsContainer
  property_count: 3
  slug: microsoft-defender-microsoft-graph-security-settings-container
- name: microsoft.graph.security.triggerTypesRoot
  property_count: 3
  slug: microsoft-defender-microsoft-graph-security-trigger-types-root
- name: microsoft.graph.security.triggersRoot
  property_count: 3
  slug: microsoft-defender-microsoft-graph-security-triggers-root
- name: microsoft.graph.sensitivityLabel
  property_count: 17
  slug: microsoft-defender-microsoft-graph-sensitivity-label
- name: microsoft.graph.simulationAutomation
  property_count: 12
  slug: microsoft-defender-microsoft-graph-simulation-automation
- name: microsoft.graph.simulation
  property_count: 26
  slug: microsoft-defender-microsoft-graph-simulation
- name: microsoft.graph.site
  property_count: 34
  slug: microsoft-defender-microsoft-graph-site
- name: microsoft.graph.subjectRightsRequest
  property_count: 30
  slug: microsoft-defender-microsoft-graph-subject-rights-request
- name: microsoft.graph.team
  property_count: 31
  slug: microsoft-defender-microsoft-graph-team
- name: microsoft.graph.training
  property_count: 16
  slug: microsoft-defender-microsoft-graph-training
- name: microsoft.graph.user
  property_count: 139
  slug: microsoft-defender-microsoft-graph-user
- name: RelatedUser
  property_count: 2
  slug: microsoft-defender-relateduser
- name: Vulnerability
  property_count: 17
  slug: microsoft-defender-vulnerability
json_structures:
- name: Microsoft Defender Structure
  property_count: 0
  slug: microsoft-defender-structure
jsonld:
- class_count: 0
  name: Microsoft Defender Context
  property_count: 5
  slug: microsoft-defender-context
layout: provider
modified: '2026-09-16'
name: Microsoft Defender
nav: Providers
network: true
overview: 'Microsoft Defender publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Reports.security Reports Root API, Security.alert API, Security.attack Simulation Root API, and 21 more. Tagged areas include Cloud Security, Data Protection, Threat Intelligence, Email Security, and Endpoint Security.


  The Microsoft Defender catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Microsoft Defender''s developer surface includes support, changelog, engineering blog, getting-started guide, documentation, authentication, developer portal, and 43 more developer resources.'
plans:
- name: Microsoft Defender Plans Pricing
  plan_count: 12
  slug: microsoft-defender-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Microsoft Defender Rate Limits
  slug: microsoft-defender-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Defender — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-defender-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Microsoft Defender API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 6
  slug: microsoft-defender-rules
scopes:
- name: Microsoft Defender Scopes
  scope_count: 1
  slug: microsoft-defender-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 64.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.64
  coverage:
    artifact_dirs: 42
    catalog_earned: 69.8
    catalog_earned_first_party: 20.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 64.3
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 73.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 146
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/microsoft-defender/microsoft-defender-2026-08-17T124157.png
security:
- kind: authentication
  name: Microsoft Defender Authentication
  slug: microsoft-defender-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Defender Domain Security
  slug: microsoft-defender-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Defender Vulnerability Disclosure
  slug: microsoft-defender-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Defender Trust Center
  slug: microsoft-defender-trust-center
  summary_line: GDPR
slug: microsoft-defender
tags:
- Cloud Security
- Data Protection
- Threat Intelligence
- Email Security
- Endpoint Security
website: https://www.microsoft.com/
---
