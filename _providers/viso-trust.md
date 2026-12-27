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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-assessment-rest-resource API from VISO Trust — 7 operation(s) for client-api-assessment-rest-resource.
  name: VISO Trust Client API Assessment Rest Resource API
  phrasing_intents:
  - id: updateFollowup
    intent: Change follow-up settings for an assessment
    question: How do I set up follow-up reminders for an in-progress assessment?
  - id: updateExpirationDate
    intent: Extend the expiration date of an assessment
    question: How do I give an assessment more time before it expires?
  - id: createAssessment
    intent: Start a new assessment
    question: How do I start a new assessment for a recipient?
  - id: getAssessment
    intent: Get an assessment
    question: What are the details of a specific assessment?
  - id: getAssessmentSummary
    intent: Get a summary of an assessment
    question: What does the LLM say about an assessment in a nutshell?
  - id: exportSummaryPdf
    intent: Export an assessment summary as a PDF
    question: Can I download the assessment summary as a PDF?
  - id: downloadAssessmentArtifacts
    intent: Download an assessment's artifacts as a zip
    question: How do I download everything an assessment produced?
  phrasing_ops: 7
  slug: viso-trust-client-api-assessment-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-audit-log-rest-resource API from VISO Trust — 2 operation(s) for client-api-audit-log-rest-resource.
  name: VISO Trust Client API Audit Log Rest Resource API
  phrasing_intents:
  - id: getAllAuditLogEventsRest
    intent: List all user audit log events
    question: Who logged in or out in my organization last week?
  - id: getFilteredAuditLogEventsRest
    intent: Filter audit log events by type
    question: Can I see only failed login attempts in the audit log?
  phrasing_ops: 2
  slug: viso-trust-client-api-audit-log-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-chat-rest-resource API from VISO Trust — 1 operation(s) for client-api-chat-rest-resource.
  name: VISO Trust Client API Chat Rest Resource API
  phrasing_intents:
  - id: chat
    intent: Send a message to the VISO Agent
    question: How do I chat with the VISO Agent?
  phrasing_ops: 1
  slug: viso-trust-client-api-chat-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-context-type-rest-resource API from VISO Trust — 1 operation(s) for client-api-context-type-rest-resource.
  name: VISO Trust Client API Context Type Rest Resource API
  phrasing_intents:
  - id: getAllContextTypes
    intent: List business cases
    question: What business cases exist in my organization?
  phrasing_ops: 1
  slug: viso-trust-client-api-context-type-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-data-type-rest-resource API from VISO Trust — 1 operation(s) for client-api-data-type-rest-resource.
  name: VISO Trust Client API Data Type Rest Resource API
  phrasing_intents:
  - id: getAllDataTypesForCurrentClient
    intent: List data types available to my organization
    question: Which data types can my organization use for data types?
  phrasing_ops: 1
  slug: viso-trust-client-api-data-type-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-external-intelligence-report-rest-resource API from VISO Trust — 8 operation(s) for client-api-external-intelligence-report-rest-resource.
  name: VISO Trust Client API External Intelligence Report Rest Resource API
  phrasing_intents:
  - id: createSecurityScorecardIntelligenceReport
    intent: Create a SecurityScorecard intelligence report
    question: How do I record a SecurityScorecard grade for a vendor?
  - id: bulkCreateSecurityScorecardIntelligenceReports
    intent: Bulk create SecurityScorecard intelligence reports
    question: Can I upload many SecurityScorecard reports in one request?
  - id: createRecordedFutureIntelligenceReport
    intent: Create a Recorded Future intelligence report
    question: How do I record a Recorded Future risk score for a vendor?
  - id: bulkCreateRecordedFutureIntelligenceReports
    intent: Bulk create Recorded Future intelligence reports
    question: Can I bulk import Recorded Future intelligence reports?
  - id: createBitsightIntelligenceReport
    intent: Create a BitSight intelligence report
    question: How do I record a BitSight rating for a vendor?
  - id: bulkCreateBitsightIntelligenceReports
    intent: Bulk create BitSight intelligence reports
    question: Can I bulk upload BitSight intelligence reports?
  - id: getIntelligenceReportsByVendor
    intent: List intelligence reports for a vendor
    question: What intelligence reports exist for a given vendor?
  - id: getLatestIntelligenceReport
    intent: Get the latest intelligence report for a vendor
    question: What is the most recent intelligence report for a vendor from one source?
  phrasing_ops: 8
  slug: viso-trust-client-api-external-intelligence-report-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-questionnaire-rest-resource API from VISO Trust — 2 operation(s) for client-api-questionnaire-rest-resource.
  name: VISO Trust Client API Questionnaire Rest Resource API
  phrasing_intents:
  - id: getQuestionnairesForRelationship
    intent: List questionnaires enabled for a relationship
    question: Which questionnaires are enabled for a specific relationship?
  - id: updateQuestionnairesForRelationship
    intent: Enable questionnaires for a relationship
    question: How do I turn on specific questionnaires for one relationship?
  - id: getAllQuestionnairesForCurrentClient
    intent: List questionnaires available to my organization
    question: Which questionnaires are configured for my organization?
  phrasing_ops: 3
  slug: viso-trust-client-api-questionnaire-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-relationship-rest-resource API from VISO Trust — 11 operation(s) for client-api-relationship-rest-resource.
  name: VISO Trust Client API Relationship Rest Resource API
  phrasing_intents:
  - id: updateThirdPartyContact
    intent: Update a third-party contact on a relationship
    question: How do I update the email and name of a third-party contact on a relationship?
  - id: getAllRelationshipsForCurrentUser
    intent: List my relationships with assessment details
    question: Which relationships have I added and what are their assessment statuses?
  - id: updateRelationshipAsCurrentUser
    intent: Update a relationship's details
    question: How do I change the homepage or description of a relationship?
  - id: createRelationshipAsCurrentUser
    intent: Create a relationship
    question: How do I add a new vendor relationship with its business owner?
  - id: partiallyUpdateRelationshipAsCurrentUser
    intent: Partially update a relationship
    question: Can I change just the homepage of a relationship without resending everything?
  - id: onboardRelationship
    intent: Onboard a relationship
    question: How do I onboard a relationship so it starts getting assessments?
  - id: offboardRelationship
    intent: Mark a relationship as not onboarded
    question: How do I offboard a relationship so it stops being assessed?
  - id: archiveRelationship
    intent: Archive a relationship
    question: How do I archive a relationship I no longer need?
  phrasing_ops: 15
  slug: viso-trust-client-api-relationship-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-user-rest-resource API from VISO Trust — 2 operation(s) for client-api-user-rest-resource.
  name: VISO Trust Client API User Rest Resource API
  phrasing_intents:
  - id: getAllUsers
    intent: List users in the organization
    question: Who are all the users in my organization?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the organization?
  - id: getUserByEmail
    intent: Get a user by email
    question: How do I look up a user's profile from their email?
  phrasing_ops: 3
  slug: viso-trust-client-api-user-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-vendor-directory-rest-resource API from VISO Trust — 1 operation(s) for client-api-vendor-directory-rest-resource.
  name: VISO Trust Client API Vendor Directory Rest Resource API
  phrasing_intents:
  - id: getVendorDirectoryByDomainOrUrl
    intent: Look up a vendor by domain or URL
    question: Is a given domain or URL in the vendor directory?
  phrasing_ops: 1
  slug: viso-trust-client-api-vendor-directory-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-vendor-risk-summary-rest-resource API from VISO Trust — 2 operation(s) for client-api-vendor-risk-summary-rest-resource.
  name: VISO Trust Client API Vendor Risk Summary Rest Resource API
  phrasing_intents:
  - id: getVendorRiskSummaryById
    intent: Get a vendor's risk summary by ID
    question: What is the risk summary for a vendor when I have its ID?
  - id: getVendorRiskSummaryByNameOrDomain
    intent: Get a vendor's risk summary by name or domain
    question: How do I get a vendor's risk summary by their company name?
  phrasing_ops: 2
  slug: viso-trust-client-api-vendor-risk-summary-rest-resource-api
- baseURL: https://app.visotrust.com/api/v1
  baseurl_source: declared
  description: The client-api-webhook-rest-resource API from VISO Trust — 2 operation(s) for client-api-webhook-rest-resource.
  name: VISO Trust Client API Webhook Rest Resource API
  phrasing_intents:
  - id: getAllWebhooksForClient
    intent: List my organization's webhooks
    question: Which webhooks are registered for my organization?
  - id: updateWebhook
    intent: Update a webhook configuration
    question: How do I change the URL or event types of an existing webhook?
  - id: registerWebhook
    intent: Register a new webhook
    question: How do I start receiving webhook notifications for a service?
  - id: getWebhookByIdForClient
    intent: Get one webhook by id
    question: What URL and event types does a specific webhook have?
  - id: deleteWebhook
    intent: Un-register a webhook
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 5
  slug: viso-trust-client-api-webhook-rest-resource-api
artifact_total: 32
asyncapis:
- description: ''
  name: Viso Trust Webhooks
  slug: viso-trust-webhooks
collections:
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource API
  slug: open-viso-trust-client-api-assessment-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-audit-log-rest-resource API
  slug: open-viso-trust-client-api-audit-log-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-chat-rest-resource API
  slug: open-viso-trust-client-api-chat-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-context-type-rest-resource API
  slug: open-viso-trust-client-api-context-type-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-data-type-rest-resource API
  slug: open-viso-trust-client-api-data-type-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-external-intelligence-report-rest-resource API
  slug: open-viso-trust-client-api-external-intelligence-report-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-questionnaire-rest-resource API
  slug: open-viso-trust-client-api-questionnaire-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-relationship-rest-resource API
  slug: open-viso-trust-client-api-relationship-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-user-rest-resource API
  slug: open-viso-trust-client-api-user-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-vendor-directory-rest-resource API
  slug: open-viso-trust-client-api-vendor-directory-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-vendor-risk-summary-rest-resource API
  slug: open-viso-trust-client-api-vendor-risk-summary-rest-resource-api
- collection_type: open
  name: VISO TRUST API Documentation client-api-assessment-rest-resource client-api-webhook-rest-resource API
  slug: open-viso-trust-client-api-webhook-rest-resource-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://visotrust.com/resource-types/blog/feed/
- group: other
  href: https://artifacts.apis.io/viso-trust/capabilities/viso-trust-capability-edges.yml
  title: VISO Trust Business Capability Map
  type: CapabilityMap
  url: capabilities/viso-trust-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/viso-trust/overlays/viso-trust-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viso-trust-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://visotrust.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.visotrust.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.visotrust.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.visotrust.com/api-reference/authentication
- group: start
  title: ''
  type: Quickstart
  url: https://docs.visotrust.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.visotrust.com/
- group: company
  title: ''
  type: Blog
  url: https://visotrust.com/resource-types/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/visotrust
- group: build
  title: ''
  type: Integrations
  url: https://visotrust.com/platform/integrations/
- group: start
  title: ''
  type: Login
  url: https://app.visotrust.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visotrust.com/softwarelicenseagreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visotrust.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.visotrust.com/
- group: operate
  href: https://artifacts.apis.io/viso-trust/changelog/viso-trust-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viso-trust-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://visotrust.com/security/
- group: auth
  title: ''
  type: Security
  url: https://visotrust.com/security/
- group: auth
  href: https://artifacts.apis.io/viso-trust/authentication/viso-trust-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viso-trust-authentication.yml
- group: auth
  href: https://artifacts.apis.io/viso-trust/security/viso-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viso-trust-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/viso-trust/security/viso-trust-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/viso-trust-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/viso-trust/conventions/viso-trust-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viso-trust-conventions.yml
- group: design
  href: https://artifacts.apis.io/viso-trust/data-model/viso-trust-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viso-trust-data-model.yml
- group: design
  href: https://artifacts.apis.io/viso-trust/conformance/viso-trust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viso-trust-conformance.yml
- group: design
  href: https://artifacts.apis.io/viso-trust/lifecycle/viso-trust-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viso-trust-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/viso-trust/asyncapi/viso-trust-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/viso-trust-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/viso-trust/mcp/viso-trust-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/viso-trust-mcp.yml
- group: agent
  href: https://artifacts.apis.io/viso-trust/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/viso-trust/llms/viso-trust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viso-trust-llms.txt
- group: commercial
  href: https://artifacts.apis.io/viso-trust/terms/viso-trust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viso-trust-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viso-trust/privacy/viso-trust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viso-trust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viso-trust/compliance/viso-trust-compliance.yml
  title: ''
  type: Attestations
  url: compliance/viso-trust-compliance.yml
- group: other
  href: https://artifacts.apis.io/viso-trust/eligibility/viso-trust-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viso-trust-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/viso-trust/data-license/viso-trust-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viso-trust-data-license.yml
created: '2026-07-17'
description: VISO TRUST is an AI-powered third-party risk management (TPRM) platform that helps security teams assess and continuously monitor vendor risk across third, fourth, and nth parties. Its Artifact Intelligence AI engine reads vendor security documentation to automate assessments, and the platform covers vendor onboarding, questionnaires, external intelligence reports (SecurityScorecard, Recorded Future, BitSight), risk scoring, audit logging, and a VISO Chat agent. The public Client API (v1) exposes relationships, assessments, vendor risk summaries, questionnaires, users, and webhooks over HTTPS with bearer-token auth.
image: https://visotrust.com/wp-content/uploads/2026/03/Viso-trust.png
layout: provider
modified: '2026-10-06'
name: VISO Trust
nav: Providers
network: true
overview: 'VISO Trust publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Client API Assessment Rest Resource API, Client API Audit Log Rest Resource API, Client API Chat Rest Resource API, and 9 more. Tagged areas include Company, Security, Third-Party Risk Management, Vendor Risk, and Risk Management.


  The VISO Trust catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VISO Trust''s developer surface includes documentation, API reference, quickstart, support, engineering blog, changelog, authentication, and 28 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: VISO Trust API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 7
  slug: viso-trust-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 53.6
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 52.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/viso-trust/viso-trust-2026-08-17T082801.png
security:
- kind: authentication
  name: VISO Trust Authentication
  slug: viso-trust-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VISO Trust Domain Security
  slug: viso-trust-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VISO Trust Vulnerability Disclosure
  slug: viso-trust-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Monitor vendor risk with external intelligence
  slug: viso-trust-monitor-vendor-risk
  url: https://artifacts.apis.io/viso-trust/skills/viso-trust-monitor-vendor-risk.md
- name: Onboard a vendor and run a risk assessment
  slug: viso-trust-onboard-vendor-and-assess
  url: https://artifacts.apis.io/viso-trust/skills/viso-trust-onboard-vendor-and-assess.md
- name: Register a webhook for assessment and relationship events
  slug: viso-trust-register-webhook-for-events
  url: https://artifacts.apis.io/viso-trust/skills/viso-trust-register-webhook-for-events.md
slug: viso-trust
tags:
- Company
- Security
- Third-Party Risk Management
- Vendor Risk
- Risk Management
- Compliance
- Cybersecurity
- Artificial Intelligence
website: https://visotrust.com/
---
