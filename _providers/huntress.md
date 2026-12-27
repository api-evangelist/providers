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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 1
  name: Huntress Agentic Access
  operation_count: 93
  slug: huntress-agentic-access
  summary_line: 93 operations · 37 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Accounts
  name: Huntress Accounts API
  phrasing_intents:
  - id: getV1Account
    intent: Get my Huntress account details
    question: Which Huntress account do my API credentials belong to?
  phrasing_ops: 1
  slug: huntress-accounts-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Actors
  name: Huntress Actor API
  phrasing_intents:
  - id: getV1Actor
    intent: Get the actor behind my API credentials
    question: Which Huntress actor do my API credentials belong to?
  phrasing_ops: 1
  slug: huntress-actor-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Agents
  name: Huntress Agents API
  phrasing_intents:
  - id: getV1Agents
    intent: List endpoints with Huntress agents
    question: Which endpoints have Huntress agents installed?
  - id: getV1AgentsId
    intent: Get an agent's details
    question: What version and OS does a specific agent report?
  - id: UpdateAgent
    intent: Set tags or tamper protection on an agent
    question: Can I tag an agent with custom classifications?
  - id: UninstallAgent
    intent: Uninstall an agent from a host
    question: How do I remove the Huntress agent from a compromised host?
  - id: IsolateAgent
    intent: Isolate an agent's host
    question: How do I cut off a suspicious host from the network?
  - id: ReleaseAgent
    intent: Release an agent from isolation
    question: How do I restore network connectivity for a host I isolated?
  phrasing_ops: 6
  slug: huntress-agents-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Escalations
  name: Huntress Escalations API
  phrasing_intents:
  - id: getV1Escalations
    intent: List escalation requests
    question: Which escalation requests are open on my Huntress account?
  - id: getV1EscalationsId
    intent: Get an escalation request
    question: What details are on a specific escalation request?
  - id: EscalationResolutionParameters
    intent: Resolve an escalation request
    question: How do I resolve an escalation request?
  phrasing_ops: 3
  slug: huntress-escalations-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about External Recons
  name: Huntress External Recon API
  phrasing_intents:
  - id: getV1ExternalPorts
    intent: List external ports from recon scans
    question: Which open ports did our external recon scans find?
  - id: getV1ExternalPortsId
    intent: Get an external port record
    question: What service and risk level does a specific external port record show?
  phrasing_ops: 2
  slug: huntress-external-recon-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Identities
  name: Huntress Identities API
  phrasing_intents:
  - id: getV1Identities
    intent: List identities in my account
    question: Which identities are in my Huntress account?
  - id: getV1IdentitiesId
    intent: Get one identity's details
    question: What are the details of a single identity?
  phrasing_ops: 2
  slug: huntress-identities-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Incident Reports
  name: Huntress Incident Reports API
  phrasing_intents:
  - id: getV1IncidentReports
    intent: List incident reports
    question: Which malware detections or ransomware canaries have been reported on my network?
  - id: getV1IncidentReportsId
    intent: Get an incident report
    question: What details are in a specific incident report?
  - id: postV1IncidentReportsIdResolution
    intent: Resolve an incident report
    question: How do I mark an incident report as resolved?
  - id: getV1IncidentReportsIncidentReportIdRemediations
    intent: List remediations for an incident report
    question: Which remediations are planned for an incident report?
  - id: getV1IncidentReportsIncidentReportIdRemediationsRemediationId
    intent: Get a remediation
    question: What is the status of one remediation on an incident report?
  - id: postV1IncidentReportsIncidentReportIdRemediationsBulkApproval
    intent: Approve all remediations on an incident report
    question: How do I approve every unapproved remediation on an incident report at once?
  - id: RemediationBulkRejectionParameters
    intent: Reject all remediations on an incident report
    question: How do I send an incident report back to the SOC by rejecting its remediations?
  phrasing_ops: 7
  slug: huntress-incident-reports-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Invoices
  name: Huntress Invoices API
  phrasing_intents:
  - id: getV1Invoices
    intent: List my invoices
    question: What invoices have I been charged for?
  - id: getV1InvoicesId
    intent: Get an invoice
    question: How do I see the details of one invoice?
  phrasing_ops: 2
  slug: huntress-invoices-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Known VPNs
  name: Huntress Known VPNs API
  phrasing_intents:
  - id: getV1KnownVpns
    intent: List known VPN and proxy operators
    question: Which VPN and proxy operators does Huntress recognize?
  phrasing_ops: 1
  slug: huntress-known-vpns-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Organizations
  name: Huntress Organizations API
  phrasing_intents:
  - id: getV1Organizations
    intent: List organizations in my account
    question: Which organizations belong to my Huntress account?
  - id: OrganizationCreationParameters
    intent: Create an organization
    question: How do I create a new organization for my account?
  - id: getV1OrganizationsId
    intent: Get an organization
    question: What are the details of one organization in my account?
  - id: OrganizationUpdateParameters
    intent: Update an organization
    question: Can I rename an organization or change its key?
  - id: deleteV1OrganizationsId
    intent: Delete an organization
    question: How do I delete an organization from my account?
  phrasing_ops: 5
  slug: huntress-organizations-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Platform Actions
  name: Huntress Platform Actions API
  phrasing_intents:
  - id: getV1PlatformActions
    intent: List platform actions
    question: What platform actions are open on my account?
  - id: getV1PlatformActionsId
    intent: Get a platform action
    question: What does a specific platform action mean?
  phrasing_ops: 2
  slug: huntress-platform-actions-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations for Reseller-level API credentials. These are mostly the same endpoints available in the rest of the API. However, the account ID is included in the URL, so that you can specify which accou
  name: Huntress Reseller API
  phrasing_intents:
  - id: getV1ResellerInvoices
    intent: List my reseller invoices
    question: Which invoices have I issued to my customers?
  - id: getV1ResellerInvoicesId
    intent: Get a reseller invoice
    question: What are the details of one reseller invoice?
  - id: getV1ResellerInvoicesIdAccountUsageLineItems
    intent: List account usage on a reseller invoice
    question: How much did each account pay on a reseller invoice?
  - id: getV1ResellerInvoicesIdOrganizationUsageLineItems
    intent: List organization usage on a reseller invoice
    question: How much did each organization pay on a reseller invoice?
  - id: getV1ResellerSubscriptions
    intent: List my reseller subscriptions
    question: Which subscriptions are managed under my reseller account?
  - id: SubscriptionCreationParameters
    intent: Create a subscription on a reseller account
    question: How do I create a subscription for a customer account?
  - id: getV1ResellerSubscriptionsId
    intent: Get a reseller subscription
    question: What are the details of one reseller subscription?
  - id: SubscriptionUpdateParameters
    intent: Update a reseller subscription
    question: How do I change the minimum usage on a reseller subscription?
  phrasing_ops: 46
  slug: huntress-reseller-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Query your SIEM logs programmatically using <a href="https://support.huntress.io/hc/en-us/articles/30113222043155-Searching-Logs-ESQL">ES|QL (Elasticsearch Query Language)</a>.
  name: Huntress SIEM API
  phrasing_intents:
  - id: postV1SiemQuery
    intent: Query SIEM logs with ESQL
    question: How do I run an ESQL query against my SIEM logs?
  phrasing_ops: 1
  slug: huntress-siem-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Signals
  name: Huntress Signals API
  phrasing_intents:
  - id: getV1Signals
    intent: List signals detected in my account
    question: What signals has Huntress detected across my organization?
  - id: getV1SignalsId
    intent: Get a single signal
    question: What details are recorded for one specific signal?
  phrasing_ops: 2
  slug: huntress-signals-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Summary Reports
  name: Huntress Summary Reports API
  phrasing_intents:
  - id: getV1Reports
    intent: List summary reports
    question: Can I see the monthly summary reports for a period?
  - id: getV1ReportsId
    intent: Get a summary report
    question: What does a particular summary report contain?
  phrasing_ops: 2
  slug: huntress-summary-reports-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Unwanted Access Rules
  name: Huntress Unwanted Access Rules API
  phrasing_intents:
  - id: getV1UnwantedAccessRules
    intent: List unwanted access rules
    question: Which countries, VPNs or IP addresses are treated as unauthorized access?
  - id: UnwantedAccessRuleCreationParameters
    intent: Create unwanted access rules
    question: How do I block all access from a country or VPN?
  - id: getV1UnwantedAccessRulesId
    intent: Get an unwanted access rule
    question: What does a specific unwanted access rule cover?
  - id: deleteV1UnwantedAccessRulesId
    intent: Delete an unwanted access rule
    question: How do I remove an unwanted access rule?
  - id: UnwantedAccessRuleUpdateParameters
    intent: Update an unwanted access rule's schedule
    question: Can I change when an unwanted access rule starts or expires?
  phrasing_ops: 5
  slug: huntress-unwanted-access-rules-api
- baseURL: https://api.huntress.io/v1
  baseurl_source: declared
  description: Operations about Users
  name: Huntress Users API
  phrasing_intents:
  - id: getV1Memberships
    intent: List memberships
    question: Which users are members of my organization?
  - id: MembershipCreationParameters
    intent: Invite a user to a membership
    question: How do I invite a teammate to my Huntress organization?
  - id: getV1MembershipsId
    intent: Get a membership
    question: What permissions does a given membership have?
  - id: deleteV1MembershipsId
    intent: Remove a membership
    question: How do I revoke someone's access to my organization?
  - id: MembershipUpdateParameters
    intent: Change a membership's permissions
    question: Can I change the permissions granted to a membership?
  phrasing_ops: 5
  slug: huntress-users-api
- baseURL: https://api.huntress.io
  baseurl_source: declared
  description: Operations about PDF Reports
  name: Huntress PDF Reports API
  slug: huntress-pdf-reports-api
- baseURL: https://api.huntress.io
  baseurl_source: declared
  description: Operations about Posture Assessments
  name: Huntress Posture Assessments API
  slug: huntress-posture-assessments-api
- baseURL: https://api.huntress.io
  baseurl_source: declared
  description: Our SOC monitors some third-party remote access tool activity (like ScreenConnect) in the background for suspicious signals.
  name: Huntress Remote Access API
  slug: huntress-remote-access-api
- baseURL: https://api.huntress.io
  baseurl_source: declared
  description: Operations about Security Controls
  name: Huntress Security Controls API
  slug: huntress-security-controls-api
- baseURL: https://api.huntress.io
  baseurl_source: declared
  description: Operations about Trials
  name: Huntress Trials API
  slug: huntress-trials-api
artifact_total: 95
asyncapis:
- description: ''
  name: Huntress Webhooks
  slug: huntress-webhooks
collections:
- collection_type: open
  name: Huntress API Reference Accounts API
  slug: open-huntress-accounts-api
- collection_type: open
  name: Huntress API Reference Accounts Actor API
  slug: open-huntress-actor-api
- collection_type: open
  name: Huntress API Reference Accounts Agents API
  slug: open-huntress-agents-api
- collection_type: open
  name: Huntress API Reference Accounts Escalations API
  slug: open-huntress-escalations-api
- collection_type: open
  name: Huntress API Reference Accounts External Recon API
  slug: open-huntress-external-recon-api
- collection_type: open
  name: Huntress API Reference Accounts Identities API
  slug: open-huntress-identities-api
- collection_type: open
  name: Huntress API Reference Accounts Incident Reports API
  slug: open-huntress-incident-reports-api
- collection_type: open
  name: Huntress API Reference Accounts Invoices API
  slug: open-huntress-invoices-api
- collection_type: open
  name: Huntress API Reference Accounts Known VPNs API
  slug: open-huntress-known-vpns-api
- collection_type: open
  name: Huntress API Reference Accounts Organizations API
  slug: open-huntress-organizations-api
- collection_type: open
  name: Huntress API Reference Accounts Platform Actions API
  slug: open-huntress-platform-actions-api
- collection_type: open
  name: Huntress API Reference Accounts Reseller API
  slug: open-huntress-reseller-api
- collection_type: open
  name: Huntress API Reference Accounts SIEM API
  slug: open-huntress-siem-api
- collection_type: open
  name: Huntress API Reference Accounts Signals API
  slug: open-huntress-signals-api
- collection_type: open
  name: Huntress API Reference Accounts Summary Reports API
  slug: open-huntress-summary-reports-api
- collection_type: open
  name: Huntress API Reference Accounts Unwanted Access Rules API
  slug: open-huntress-unwanted-access-rules-api
- collection_type: open
  name: Huntress API Reference Accounts Users API
  slug: open-huntress-users-api
- collection_type: open
  name: Huntress Webhooks
  slug: open-huntress-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/huntress/finops/huntress-finops.yml
  title: ''
  type: FinOps
  url: finops/huntress-finops.yml
- group: design
  href: https://artifacts.apis.io/huntress/rules/huntress-rules.yml
  title: ''
  type: Spectral
  url: rules/huntress-rules.yml
- group: design
  href: https://artifacts.apis.io/huntress/json-ld/huntress-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/huntress-context.jsonld
- group: design
  href: https://artifacts.apis.io/huntress/vocabulary/huntress-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/huntress-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/huntress/hosts/huntress-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huntress-hosts.yml
- group: build
  href: https://artifacts.apis.io/huntress/integrations/huntress-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/huntress-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/huntress/vendors/huntress-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huntress-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/huntress/plans/huntress-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/huntress-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.huntress.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/huntress/capabilities/huntress-capability-edges.yml
  title: Huntress Business Capability Map
  type: CapabilityMap
  url: capabilities/huntress-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.huntress.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.huntress.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.huntress.io/docs
- group: operate
  title: ''
  type: Support
  url: https://support.huntress.io
- group: company
  title: ''
  type: Blog
  url: https://www.huntress.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huntresslabs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.huntress.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.huntress.com/start-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.huntress.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huntress.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.huntress.io
- group: operate
  href: https://artifacts.apis.io/huntress/changelog/huntress-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/huntress-changelog.yml
- group: agent
  href: https://artifacts.apis.io/huntress/mcp/huntress-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/huntress-mcp.yml
- group: agent
  href: https://artifacts.apis.io/huntress/well-known/huntress-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/huntress-well-known.yml
- group: auth
  href: https://artifacts.apis.io/huntress/well-known/huntress-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/huntress-security.txt
- group: agent
  href: https://artifacts.apis.io/huntress/llms/huntress-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huntress-llms.txt
- group: other
  href: https://artifacts.apis.io/huntress/overlays/huntress-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/huntress-rest-overlay.yaml
- group: design
  href: https://artifacts.apis.io/huntress/conformance/huntress-conformance.yml
  title: ''
  type: Conformance
  url: conformance/huntress-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.huntress.com
- group: design
  href: https://artifacts.apis.io/huntress/errors/huntress-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/huntress-problem-types.yml
- group: design
  href: https://artifacts.apis.io/huntress/lifecycle/huntress-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/huntress-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/huntress/scopes/huntress-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/huntress-scopes.yml
- group: design
  href: https://artifacts.apis.io/huntress/conventions/huntress-conventions.yml
  title: ''
  type: Conventions
  url: conventions/huntress-conventions.yml
- group: design
  href: https://artifacts.apis.io/huntress/data-model/huntress-data-model.yml
  title: ''
  type: DataModel
  url: data-model/huntress-data-model.yml
- group: design
  href: https://artifacts.apis.io/huntress/asyncapi/huntress-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/huntress-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/huntress/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://support.huntress.io/hc/en-us/articles/24119617302291-Huntress-Vulnerability-Disclosure-Program-Terms-and-Conditions
- group: auth
  href: https://artifacts.apis.io/huntress/security/huntress-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/huntress-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/huntress/security/huntress-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/huntress-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/huntress/security/huntress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huntress-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/huntress/agentic-access/huntress-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/huntress-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/huntress/authentication/huntress-authentication.yml
  title: ''
  type: Authentication
  url: authentication/huntress-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.huntress.com
- group: commercial
  href: https://artifacts.apis.io/huntress/terms/huntress-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/huntress-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/huntress/privacy/huntress-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/huntress-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/huntress/eligibility/huntress-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/huntress-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/huntress/data-license/huntress-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/huntress-data-license.yml
created: '2026-07-17'
description: Huntress is a managed cybersecurity platform built for small and mid-sized businesses and the MSPs/MSSPs that serve them, pairing purpose-built software with a human-powered 24/7 Security Operations Center (SOC). Its products span Managed EDR (including macOS and Managed Microsoft Defender), Managed ITDR for Microsoft 365 identities, Managed SIEM, and Managed Security Awareness Training. The Huntress REST API (api.huntress.io/v1) gives partners programmatic access to accounts, organizations, agents, incident reports, remediations, escalations, platform actions, signals, external recon, billing and reseller subscriptions, plus a SIEM ES|QL query endpoint — secured with HTTP Basic API keys, cursor-paginated, with real-time webhooks and an official remote MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: Huntress Finops
  primary_unit: licensed identity
  service_category: ''
  slug: huntress-finops
  template: false
image: https://huntresscdn.com/portal/assets/huntress_logo_wide_teal_small-34bc9ba6.png
json_schemas:
- name: AccountCreationParameters
  property_count: 11
  slug: huntress-account-creation-parameters
- name: Account
  property_count: 8
  slug: huntress-account
- name: Actor
  property_count: 3
  slug: huntress-actor
- name: Agent
  property_count: 33
  slug: huntress-agent
- name: Connection
  property_count: 6
  slug: huntress-connection
- name: EscalationResolutionParameters
  property_count: 2
  slug: huntress-escalation-resolution-parameters
- name: EscalationResolution
  property_count: 2
  slug: huntress-escalation-resolution
- name: Escalation
  property_count: 11
  slug: huntress-escalation
- name: EscalationWithEntities
  property_count: 12
  slug: huntress-escalation-with-entities
- name: ExternalPort
  property_count: 9
  slug: huntress-external-port
- name: Identity
  property_count: 19
  slug: huntress-identity
- name: IncidentReport
  property_count: 17
  slug: huntress-incident-report
- name: Invoice
  property_count: 10
  slug: huntress-invoice
- name: IsolateAgent
  property_count: 2
  slug: huntress-isolate-agent
- name: KnownVpn
  property_count: 2
  slug: huntress-known-vpn
- name: MemberInvitation
  property_count: 4
  slug: huntress-member-invitation
- name: MembershipCreationParameters
  property_count: 5
  slug: huntress-membership-creation-parameters
- name: Membership
  property_count: 7
  slug: huntress-membership
- name: MembershipUpdateParameters
  property_count: 1
  slug: huntress-membership-update-parameters
- name: OrganizationCreationParameters
  property_count: 2
  slug: huntress-organization-creation-parameters
- name: Organization
  property_count: 13
  slug: huntress-organization
- name: OrganizationUpdateParameters
  property_count: 3
  slug: huntress-organization-update-parameters
- name: OrganizationWithActualProductUsages
  property_count: 14
  slug: huntress-organization-with-actual-product-usages
- name: Pagination
  property_count: 2
  slug: huntress-pagination
- name: PdfReport
  property_count: 7
  slug: huntress-pdf-report
- name: PlatformAction
  property_count: 11
  slug: huntress-platform-action
- name: PlatformActionWithEntities
  property_count: 12
  slug: huntress-platform-action-with-entities
- name: postV1SiemQuery
  property_count: 4
  slug: huntress-post-v1-siem-query
- name: PostureAssessment
  property_count: 8
  slug: huntress-posture-assessment
- name: RemediationBulkRejectionParameters
  property_count: 5
  slug: huntress-remediation-bulk-rejection-parameters
- name: Remediation
  property_count: 8
  slug: huntress-remediation
- name: SecurityControl
  property_count: 14
  slug: huntress-security-control
- name: SiemQueryResult
  property_count: 2
  slug: huntress-siem-query-result
- name: Signal
  property_count: 11
  slug: huntress-signal
- name: SummaryReport
  property_count: 80
  slug: huntress-summary-report
- name: Trial
  property_count: 9
  slug: huntress-trial
- name: UnwantedAccessRuleCreationParameters
  property_count: 10
  slug: huntress-unwanted-access-rule-creation-parameters
- name: UnwantedAccessRule
  property_count: 15
  slug: huntress-unwanted-access-rule
- name: UnwantedAccessRuleUpdateParameters
  property_count: 3
  slug: huntress-unwanted-access-rule-update-parameters
- name: UpdateAgent
  property_count: 2
  slug: huntress-update-agent
jsonld:
- class_count: 49
  name: Huntress Context
  property_count: 247
  slug: huntress-context
layout: provider
mcp_servers:
- description: Huntress operates an official remote MCP server fronting the Huntress API, discoverable via RFC 8414 OAuth Authorization Server metadata and RFC 9728 OAuth Protected Resource metadata at api.huntress.
  name: Huntress MCP Server
  slug: huntress
modified: '2026-10-06'
name: Huntress
nav: Providers
network: true
overview: 'Huntress publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Accounts API, Actor API, Agents API, and 19 more. Tagged areas include Company, Security, Cybersecurity, Managed Detection and Response, and Endpoint Security.


  The Huntress catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Huntress'' developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, changelog, and 40 more developer resources.'
plans:
- name: Huntress Plans Pricing
  plan_count: 5
  slug: huntress-plans-pricing
- name: Huntress Price Estimates
  plan_count: 0
  slug: huntress-price-estimates
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Huntress API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 11
  slug: huntress-rules
scopes:
- name: Huntress Scopes
  scope_count: 1
  slug: huntress-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 68.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.34
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 84.6
    developer_ergonomics: 45.9
    discoverability: 68.3
    operational_transparency: 42.9
  previous_composite: 68.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.9
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: cmmc
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/huntress/huntress-2026-07-25T221735.png
security:
- kind: authentication
  name: Huntress Authentication
  slug: huntress-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Huntress Domain Security
  slug: huntress-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Huntress Vulnerability Disclosure
  slug: huntress-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Huntress Trust Center
  slug: huntress-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: isolate-and-release-a-compromised-endpoint
  slug: huntress-isolate-endpoint
  url: https://artifacts.apis.io/huntress/skills/huntress-isolate-endpoint.md
- name: triage-and-resolve-a-huntress-incident-report
  slug: huntress-triage-incident-report
  url: https://artifacts.apis.io/huntress/skills/huntress-triage-incident-report.md
slug: huntress
tags:
- Company
- Security
- Cybersecurity
- Managed Detection and Response
- Endpoint Security
- SOC
- SIEM
- Identity Threat Detection
- MSP
- Webhook
website: https://www.huntress.com
---
