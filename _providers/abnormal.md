---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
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
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Abnormal AI Agentic Access
  operation_count: 67
  slug: abnormal-agentic-access
  summary_line: 67 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to manage AI Security Mailbox (formerly known as Abuse Mailbox)
  name: Abnormal AI AI Security Mailbox (formerly known as Abuse Mailbox) API
  phrasing_intents:
  - id: v1_abuse_mailbox_not_analyzed_retrieve
    intent: List unanalyzed messages in the abuse mailbox
    question: Which messages in the abuse mailbox haven't been analyzed yet?
  - id: v1_abusecampaigns_retrieve
    intent: List abuse campaigns submitted to the mailbox
    question: What phishing or spoofing campaigns have been reported to the abuse mailbox?
  - id: v1_abusecampaigns_retrieve_2
    intent: Get details of one abuse campaign
    question: What are the details of a specific abuse campaign?
  phrasing_ops: 3
  slug: abnormal-ai-security-mailbox-formerly-known-as-abuse-mailbox-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to retrieve audit logs for Portal
  name: Abnormal AI Audit Logs API
  phrasing_intents:
  - id: v1_auditlogs_retrieve
    intent: List portal audit logs
    question: Who logged in to the portal from which IP and what did they do?
  phrasing_ops: 1
  slug: abnormal-audit-logs-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: APIs to manage Abnormal Cases
  name: Abnormal AI Cases API
  phrasing_intents:
  - id: v1_cases_retrieve
    intent: List Abnormal cases
    question: Which suspicious cases has Abnormal Security identified?
  - id: v1_cases_retrieve_2
    intent: Get an Abnormal case
    question: What is the status of a specific Abnormal case?
  - id: v1_cases_create
    intent: Update an Abnormal case
    question: How do I close or reopen an Abnormal case?
  - id: v1_cases_actions_retrieve
    intent: Check an action on a case
    question: Has the action I requested on a case completed?
  - id: v1_cases_analysis_retrieve
    intent: Get a case's analysis timeline
    question: What happened in a particular Abnormal case, step by step?
  phrasing_ops: 5
  slug: abnormal-cases-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: APIs to manage Dashboard metrics
  name: Abnormal AI Dashboard Aggregations API
  phrasing_intents:
  - id: v1_aggregations_attack_frequency_retrieve
    intent: Count how often each attack type happens
    question: How frequent are different types of email attacks over a period?
  - id: v1_aggregations_attack_stopped_retrieve
    intent: Count attacks stopped by type
    question: How many attacks did Abnormal stop for each type?
  - id: v1_aggregations_attack_strategy_breakdown_retrieve
    intent: Break down attacks by strategy
    question: Which attack strategies are most common?
  - id: v1_aggregations_attack_vector_breakdown_retrieve
    intent: Break down attacks by vector
    question: What attack vectors are most common?
  - id: v1_aggregations_attacker_origin_retrieve
    intent: Show where attackers come from
    question: Which countries are attackers coming from?
  - id: v1_aggregations_dashboard_summary_retrieve
    intent: Summarize security data for a period
    question: What is the overall security summary for a period?
  - id: v1_aggregations_most_impersonated_employee_retrieve
    intent: List most impersonated employees
    question: Who is impersonated most often in phishing attacks?
  - id: v1_aggregations_most_impersonated_employee_non_vip_retrieve
    intent: List most impersonated non-VIP employees
    question: Which non-VIP employees are impersonated most often?
  phrasing_ops: 15
  slug: abnormal-dashboard-aggregations-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: The Detection360 API from Abnormal AI — 1 operation(s) for detection360.
  name: Abnormal AI Detection360 API
  phrasing_intents:
  - id: v1_detection360_reports_retrieve
    intent: List Detection 360 misclassification reports
    question: Which Detection 360 cases were missed attacks versus false positives?
  - id: v1_detection360_reports_create
    intent: Report a Detection 360 misclassification
    question: How do I report a false positive my model flagged?
  phrasing_ops: 2
  slug: abnormal-detection360-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to manage employees
  name: Abnormal AI Employee Insights API
  phrasing_intents:
  - id: v1_employee_retrieve
    intent: Get an employee's profile
    question: What is the name and role of a given employee?
  - id: v1_employee_identity_retrieve
    intent: Get an employee's identity analysis
    question: What does the employee identity analysis (Genome) say about a user?
  - id: v1_employee_logins_retrieve
    intent: Download an employee's login history
    question: Where did a user log in from over the last 30 days?
  phrasing_ops: 3
  slug: abnormal-employee-insights-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to manage message details
  name: Abnormal AI Messages API
  phrasing_intents:
  - id: v1_messages_attachment_retrieve
    intent: Get an email attachment's details
    question: What are the details of a suspicious attachment in an email?
  - id: v1_messages_attachment_download_retrieve
    intent: Download an email attachment
    question: How do I download a suspicious file from an email as a file?
  - id: v1_messages_download_retrieve
    intent: Download a threat message as an EML file
    question: Can I download the full contents of a threat email as an EML file?
  - id: v1_messages_remediation_history_retrieve
    intent: Get remediation history for a threat message
    question: What remediation actions were taken on a threat message?
  phrasing_ops: 4
  slug: abnormal-messages-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: The Resources API from Abnormal AI — 5 operation(s) for resources.
  name: Abnormal AI Resources API
  phrasing_intents:
  - id: v1_resources_retrieve
    intent: List resources
    question: Which resources are in my Abnormal account?
  - id: v1_resources_retrieve_2
    intent: Get a resource
    question: What details are stored for a resource?
  - id: v1_resources_actions_create
    intent: Perform an action on a resource
    question: How do I refresh or validate a resource?
  - id: v1_resources_update_partial_update
    intent: Update a resource's description
    question: Can I change the description on an existing resource?
  - id: v1_resources_create_create
    intent: Create a resource
    question: How do I add a new resource to my account?
  phrasing_ops: 5
  slug: abnormal-resources-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to retrieve roles from RBAC system
  name: Abnormal AI Roles API
  phrasing_intents:
  - id: v1_roles_retrieve
    intent: List RBAC roles for an account
    question: Which roles exist in the RBAC system for my account?
  phrasing_ops: 1
  slug: abnormal-roles-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: The Search and Respond API from Abnormal AI — 6 operation(s) for search and respond.
  name: Abnormal AI Search and Respond API
  phrasing_intents:
  - id: v1_search_create
    intent: Search email messages across tenants
    question: How do I find phishing emails across my tenants?
  - id: v1_search_activities_retrieve
    intent: List search and remediation activity logs
    question: What remediation actions have been taken on emails?
  - id: v1_search_activities_status_retrieve
    intent: Get the status of an email remediation
    question: Did the remediation I requested actually delete the emails?
  - id: v1_search_messages_eml_retrieve
    intent: Download an email as an EML file
    question: Can I download a quarantined email as an EML file?
  - id: v1_search_messages_attachments_download_retrieve
    intent: Download an email attachment
    question: How do I download a suspicious attachment from an email?
  - id: v1_search_remediate_create
    intent: Remediate email messages
    question: How do I delete a batch of suspicious emails?
  phrasing_ops: 6
  slug: abnormal-search-and-respond-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to retrieve security settings including session timeout configuration
  name: Abnormal AI Security Settings API
  phrasing_intents:
  - id: v1_security_settings_retrieve
    intent: Get account session timeout settings
    question: How long does an inactive session stay logged in before it times out?
  phrasing_ops: 1
  slug: abnormal-security-settings-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: The SPM API from Abnormal AI — 6 operation(s) for spm.
  name: Abnormal AI SPM API
  phrasing_intents:
  - id: v1_spm_v2_posture_catalog_retrieve
    intent: List security posture catalog
    question: What security posture areas and benchmarks are available?
  - id: v1_spm_v2_postures_retrieve
    intent: Get a posture evaluation
    question: What does one posture evaluation cover?
  - id: v1_spm_v2_postures_timeline_retrieve
    intent: Get the timeline of a posture
    question: What events led up to a posture evaluation?
  - id: v1_spm_v2_postures_query_create
    intent: Search posture evaluations
    question: Which posture evaluations are at a particular risk level?
  - id: v1_spm_v2_reports_summary_retrieve
    intent: Get a posture summary report
    question: What is the overall posture summary across the tenant?
  - id: v1_spm_v2_workflow_logs_raw_json_retrieve
    intent: Get the raw JSON of a workflow log
    question: Where can I see the raw JSON behind a workflow log?
  phrasing_ops: 6
  slug: abnormal-spm-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: APIs to manage threats notified in the Abnormal Threat Log
  name: Abnormal AI Threats API
  phrasing_intents:
  - id: v1_threats_retrieve
    intent: List detected email threats
    question: What phishing and spoofing threats has Abnormal detected?
  - id: v1_threats_retrieve_2
    intent: Get a detected threat
    question: What happened in a specific detected threat?
  - id: v1_threats_create
    intent: Remediate or unremediate a threat
    question: How do I mark a detected threat as remediated?
  - id: v1_threats_actions_retrieve
    intent: Check a threat action's status
    question: Has my remediation action on a threat finished?
  - id: v1_threats_attachments_retrieve
    intent: List attachments in a threat campaign
    question: Which attachments were sent in a threat campaign?
  - id: v1_threats_links_retrieve
    intent: List links in a threat campaign
    question: Which links were included in a threat campaign?
  - id: v1_threats_export_csv_retrieve
    intent: Export the threat log as CSV
    question: Can I download the threat log as a CSV file?
  phrasing_ops: 7
  slug: abnormal-threats-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to manage SOAR API tokens
  name: Abnormal AI Tokens API
  phrasing_intents:
  - id: v1_soar_tokens_retrieve
    intent: List API tokens
    question: Which API tokens does my customer have?
  phrasing_ops: 1
  slug: abnormal-tokens-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: The URL Rewrite API from Abnormal AI — 1 operation(s) for url rewrite.
  name: Abnormal AI URL Rewrite API
  phrasing_intents:
  - id: v1_url_rewrite_clicked_events_retrieve
    intent: List URL rewrite click events
    question: Which users clicked on rewritten URLs in phishing emails?
  phrasing_ops: 1
  slug: abnormal-url-rewrite-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to retrieve users from RBAC system
  name: Abnormal AI Users API
  phrasing_intents:
  - id: v1_users_retrieve
    intent: List users in the RBAC system
    question: Who are the users in my account's RBAC user management system?
  phrasing_ops: 1
  slug: abnormal-users-api
- baseURL: https://api.abnormalplatform.com/v1
  baseurl_source: declared
  description: API to manage Vendorbase and threats from Vendors
  name: Abnormal AI Vendors API
  phrasing_intents:
  - id: v1_vendor_cases_retrieve
    intent: List vendor cases
    question: Which vendors have my organization been targeted by?
  - id: v1_vendor_cases_retrieve_2
    intent: Get a vendor case
    question: What happened in a specific vendor case?
  - id: v1_vendors_retrieve
    intent: List vendors your organization interacted with
    question: Which vendors has my organization interacted with?
  - id: v1_vendors_activity_retrieve
    intent: Get a vendor's activity
    question: What activity has a particular vendor had with us?
  - id: v1_vendors_details_retrieve
    intent: Get a vendor's details
    question: What details are stored about a vendor?
  phrasing_ops: 5
  slug: abnormal-vendors-api
- description: The Abnormal Security Platform REST API at api.abnormalplatform.com gives customers and integration partners programmatic access to detected threats, attack cases, abuse mailbox submissions, account t
  name: Abnormal Security Platform API
  slug: abnormal-security-api
artifact_total: 103
asyncapis:
- description: ''
  name: Abnormal Webhooks
  slug: abnormal-webhooks
collections:
- collection_type: open
  name: Abnormal Security Client AI Security Mailbox (formerly known as Abuse Mailbox) AI Security Mailbox (formerly known as Abuse Mailbox) API
  slug: open-abnormal-ai-security-mailbox-formerly-known-as-abuse-mailbox-api
- collection_type: open
  name: Abnormal Security Client Audit Logs API
  slug: open-abnormal-audit-logs-api
- collection_type: open
  name: Abnormal Security Client Cases API
  slug: open-abnormal-cases-api
- collection_type: open
  name: Abnormal Security Client Dashboard Aggregations API
  slug: open-abnormal-dashboard-aggregations-api
- collection_type: open
  name: Abnormal Security Client Detection360 API
  slug: open-abnormal-detection360-api
- collection_type: open
  name: Abnormal Security Client Employee Insights API
  slug: open-abnormal-employee-insights-api
- collection_type: open
  name: Abnormal Security Client Messages API
  slug: open-abnormal-messages-api
- collection_type: open
  name: Abnormal Security Client Resources API
  slug: open-abnormal-resources-api
- collection_type: open
  name: Abnormal Security Client Roles API
  slug: open-abnormal-roles-api
- collection_type: open
  name: Abnormal Security Client Search and Respond API
  slug: open-abnormal-search-and-respond-api
- collection_type: open
  name: Abnormal Security Client Security Settings API
  slug: open-abnormal-security-settings-api
- collection_type: open
  name: Abnormal Security Client SPM API
  slug: open-abnormal-spm-api
- collection_type: open
  name: Abnormal Security Client Threats API
  slug: open-abnormal-threats-api
- collection_type: open
  name: Abnormal Security Client Tokens API
  slug: open-abnormal-tokens-api
- collection_type: open
  name: Abnormal Security Client URL Rewrite API
  slug: open-abnormal-url-rewrite-api
- collection_type: open
  name: Abnormal Security Client Users API
  slug: open-abnormal-users-api
- collection_type: open
  name: Abnormal Security Client Vendors API
  slug: open-abnormal-vendors-api
common:
- group: agent
  href: https://artifacts.apis.io/abnormal/agentic-access/abnormal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abnormal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/abnormal/rules/abnormal-rules.yml
  title: ''
  type: Spectral
  url: rules/abnormal-rules.yml
- group: design
  href: https://artifacts.apis.io/abnormal/json-ld/abnormal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abnormal-context.jsonld
- group: design
  href: https://artifacts.apis.io/abnormal/vocabulary/abnormal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abnormal-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/abnormal/hosts/abnormal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/abnormal-hosts.yml
- group: build
  href: https://artifacts.apis.io/abnormal/integrations/abnormal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/abnormal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/abnormal/vendors/abnormal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/abnormal-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://abnormal.ai/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://abnormal.ai/about/team
- group: other
  href: https://artifacts.apis.io/abnormal/capabilities/abnormal-capability-edges.yml
  title: Abnormal AI Business Capability Map
  type: X-CapabilityMap
  url: capabilities/abnormal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/abnormal/mcp/abnormal-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/abnormal-mcp.yml
- group: auth
  href: https://artifacts.apis.io/abnormal/security/abnormal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/abnormal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/abnormal/security/abnormal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abnormal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abnormal.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.abnormalsecurity.com/home/settings/integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://abnormalsecurity.my.site.com/knowledgebase/s/article/Abnormal-REST-API-Integration
- group: operate
  title: ''
  type: Support
  url: https://abnormal.ai/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://abnormalsecurity.my.site.com/knowledgebase/s/
- group: company
  title: ''
  type: Blog
  url: https://abnormal.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abnormal-ai
- group: start
  title: ''
  type: SignUp
  url: https://portal.abnormalsecurity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abnormal.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abnormal.ai/legal/privacy
- group: build
  title: ''
  type: Integrations
  url: https://abnormal.ai/resources/abnormal-technology-integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://abnormal.ai/legal/subprocessors
- group: other
  title: ''
  type: Patents
  url: https://abnormal.ai/legal/patents
- group: auth
  href: https://artifacts.apis.io/abnormal/authentication/abnormal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abnormal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/abnormal/security/abnormal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abnormal-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://abnormal.ai/legal/disclosure
- group: auth
  title: ''
  type: Compliance
  url: https://security.abnormal.ai/
- group: design
  href: https://artifacts.apis.io/abnormal/conformance/abnormal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abnormal-conformance.yml
- group: design
  href: https://artifacts.apis.io/abnormal/conventions/abnormal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abnormal-conventions.yml
- group: design
  href: https://artifacts.apis.io/abnormal/errors/abnormal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abnormal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abnormal/data-model/abnormal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abnormal-data-model.yml
- group: design
  href: https://artifacts.apis.io/abnormal/lifecycle/abnormal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abnormal-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.abnormalsecurity.com/
- group: operate
  href: https://artifacts.apis.io/abnormal/changelog/abnormal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/abnormal-changelog.yml
- group: start
  href: https://artifacts.apis.io/abnormal/sandbox/abnormal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/abnormal-sandbox.yml
- group: design
  href: https://artifacts.apis.io/abnormal/asyncapi/abnormal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/abnormal-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/abnormal/well-known/abnormal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abnormal-well-known.yml
- group: agent
  href: https://artifacts.apis.io/abnormal/llms/abnormal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abnormal-llms.txt
- group: other
  href: https://artifacts.apis.io/abnormal/overlays/abnormal-client-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abnormal-client-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/abnormal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/abnormal/terms/abnormal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abnormal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abnormal/privacy/abnormal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abnormal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abnormal/eligibility/abnormal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abnormal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abnormal/ai-preferences/abnormal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abnormal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abnormal/data-license/abnormal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abnormal-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://abnormal.ai/products
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/abnormal-ai/claude-plugins
created: '2026-08-02'
description: 'Abnormal AI (formerly Abnormal Security) is a San Francisco based cloud email and human-behavior security company whose behavioral AI platform protects Microsoft 365 and Google Workspace against phishing, business email compromise, vendor fraud, account takeover and misdirected email. The platform is API-first: it integrates with Microsoft and Google over their APIs rather than by rewriting MX records, and every capability in the Abnormal Portal — threats, cases, AI Security Mailbox, employee and vendor insights, audit logs, RBAC roles and users, security posture management and dashboard aggregations — is also reachable through the Abnormal Security Client API, a bearer-token REST API published as OpenAPI 3.0.3 on SwaggerHub with separate US and EU production hosts. Abnormal also streams the same event data to SIEM and SOAR platforms over near-real-time webhooks.'
image: https://www.abnormal.ai/og/home.png
json_schemas:
- name: AbnormalCaseDetails
  property_count: 13
  slug: abnormal-abnormal-case-details
- name: AbuseCampaignDetails
  property_count: 12
  slug: abnormal-abuse-campaign-details
- name: AbuseMailboxUnanalyzedResponse
  property_count: 1
  slug: abnormal-abuse-mailbox-unanalyzed-response
- name: ActionStatus
  property_count: 4
  slug: abnormal-action-status
- name: ActivitiesResponse
  property_count: 5
  slug: abnormal-activities-response
- name: ActivityStatusResponse
  property_count: 9
  slug: abnormal-activity-status-response
- name: AuditLogResponse
  property_count: 3
  slug: abnormal-audit-log-response
- name: CaseAnalysis
  property_count: 2
  slug: abnormal-case-analysis
- name: ClickedEventsResponse
  property_count: 2
  slug: abnormal-clicked-events-response
- name: CreateResourceResponse
  property_count: 2
  slug: abnormal-create-resource-response
- name: CreateResource
  property_count: 2
  slug: abnormal-create-resource
- name: DashboardSummary
  property_count: 14
  slug: abnormal-dashboard-summary
- name: Detection360Case
  property_count: 7
  slug: abnormal-detection360-case
- name: Detection360ReportRequest
  property_count: 0
  slug: abnormal-detection360-report-request
- name: EmployeeDetails
  property_count: 4
  slug: abnormal-employee-details
- name: EmployeeIdentityDetails
  property_count: 1
  slug: abnormal-employee-identity-details
- name: ListResourcesResponse
  property_count: 4
  slug: abnormal-list-resources-response
- name: MostImpersonatedEmployeeNonVIPResponse
  property_count: 1
  slug: abnormal-most-impersonated-employee-non-vipresponse
- name: MostImpersonatedEmployeeVIPResponse
  property_count: 1
  slug: abnormal-most-impersonated-employee-vipresponse
- name: PaginatedAbuseCampaings
  property_count: 3
  slug: abnormal-paginated-abuse-campaings
- name: PaginatedCases
  property_count: 3
  slug: abnormal-paginated-cases
- name: PaginatedThreats
  property_count: 3
  slug: abnormal-paginated-threats
- name: PaginatedVendorCases
  property_count: 3
  slug: abnormal-paginated-vendor-cases
- name: PaginatedVendors
  property_count: 3
  slug: abnormal-paginated-vendors
- name: PerformActionResponse
  property_count: 3
  slug: abnormal-perform-action-response
- name: PerformAction
  property_count: 1
  slug: abnormal-perform-action
- name: PostCaseRequest
  property_count: 1
  slug: abnormal-post-case-request
- name: PostCaseResponse
  property_count: 2
  slug: abnormal-post-case-response
- name: PostThreatResponse
  property_count: 4
  slug: abnormal-post-threat-response
- name: PostureCatalogResponse
  property_count: 2
  slug: abnormal-posture-catalog-response
- name: PostureDetail
  property_count: 8
  slug: abnormal-posture-detail
- name: PostureListParams
  property_count: 7
  slug: abnormal-posture-list-params
- name: PostureListResponse
  property_count: 2
  slug: abnormal-posture-list-response
- name: PostureTimelineResponse
  property_count: 2
  slug: abnormal-posture-timeline-response
- name: RecipientEmployeeNonVIPResponse
  property_count: 1
  slug: abnormal-recipient-employee-non-vipresponse
- name: RecipientEmployeeVIPResponse
  property_count: 1
  slug: abnormal-recipient-employee-vipresponse
- name: RemediationHistory
  property_count: 2
  slug: abnormal-remediation-history
- name: RemediationRequest
  property_count: 9
  slug: abnormal-remediation-request
- name: RemediationResponse
  property_count: 2
  slug: abnormal-remediation-response
- name: RoleListResponse
  property_count: 3
  slug: abnormal-role-list-response
- name: SearchRequest
  property_count: 3
  slug: abnormal-search-request
- name: SearchResponse
  property_count: 6
  slug: abnormal-search-response
- name: SecuritySettingsResponse
  property_count: 3
  slug: abnormal-security-settings-response
- name: SenderImpersonationResponse
  property_count: 1
  slug: abnormal-sender-impersonation-response
- name: SoarAttachmentSignalsStruct
  property_count: 11
  slug: abnormal-soar-attachment-signals-struct
- name: ThreatAttachmentsResponse
  property_count: 3
  slug: abnormal-threat-attachments-response
- name: ThreatDetails
  property_count: 7
  slug: abnormal-threat-details
- name: ThreatLinksResponse
  property_count: 3
  slug: abnormal-threat-links-response
- name: TokenListResponseSwagger
  property_count: 4
  slug: abnormal-token-list-response-swagger
- name: UpdateResourceResponse
  property_count: 2
  slug: abnormal-update-resource-response
- name: UserListResponse
  property_count: 3
  slug: abnormal-user-list-response
- name: VendorActivity
  property_count: 1
  slug: abnormal-vendor-activity
- name: VendorCaseDetails
  property_count: 6
  slug: abnormal-vendor-case-details
- name: VendorDetail
  property_count: 7
  slug: abnormal-vendor-detail
- name: WorkflowLogRawJson
  property_count: 1
  slug: abnormal-workflow-log-raw-json
jsonld:
- class_count: 120
  name: Abnormal Context
  property_count: 233
  slug: abnormal-context
layout: provider
modified: '2026-08-02'
name: Abnormal AI
nav: Providers
network: true
overview: 'Abnormal AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including AI Security Mailbox (formerly known as Abuse Mailbox) API, Audit Logs API, Cases API, and 15 more. Tagged areas include Company, Security, Email Security, Cybersecurity, and Threat Intelligence.


  The Abnormal AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Abnormal AI''s developer surface includes getting-started guide, support, engineering blog, signup flow, authentication, changelog, sandbox, and 43 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Abnormal AI API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 8
  slug: abnormal-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.21
  coverage:
    artifact_dirs: 41
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 48.3
    discoverability: 76.8
    operational_transparency: 50.0
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/abnormal/abnormal-2026-08-07T160818.png
security:
- kind: authentication
  name: Abnormal AI Authentication
  slug: abnormal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Abnormal AI Domain Security
  slug: abnormal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Abnormal AI Vulnerability Disclosure
  slug: abnormal-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Abnormal AI Trust Center
  slug: abnormal-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 5
skills:
- name: audit-abnormal-security-posture-and-portal-access
  slug: abnormal-audit-security-posture
  url: https://artifacts.apis.io/abnormal/skills/abnormal-audit-security-posture.md
- name: investigate-an-abnormal-account-takeover-case
  slug: abnormal-investigate-account-takeover-case
  url: https://artifacts.apis.io/abnormal/skills/abnormal-investigate-account-takeover-case.md
- name: search-and-remediate-messages-across-the-mail-estate
  slug: abnormal-search-and-remediate-messages
  url: https://artifacts.apis.io/abnormal/skills/abnormal-search-and-remediate-messages.md
- name: triage-and-remediate-abnormal-threats
  slug: abnormal-triage-and-remediate-threats
  url: https://artifacts.apis.io/abnormal/skills/abnormal-triage-and-remediate-threats.md
- name: work-the-abnormal-ai-security-mailbox
  slug: abnormal-work-the-ai-security-mailbox
  url: https://artifacts.apis.io/abnormal/skills/abnormal-work-the-ai-security-mailbox.md
slug: abnormal
tags:
- Company
- Security
- Email Security
- Cybersecurity
- Threat Intelligence
- Artificial Intelligence
- SOAR
- Identity
- Compliance
- Account Takeover
- Behavioral AI
- SaaS Security
- Phishing
- BEC
website: https://abnormal.ai/
---
