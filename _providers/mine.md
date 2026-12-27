---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 1
  name: MINE Agentic Access
  operation_count: 77
  slug: mine-agentic-access
  summary_line: 77 operations · 40 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The Aispm API from MINE — 1 operation(s) for aispm.
  name: MINE Aispm API
  phrasing_intents:
  - id: getApiAispmV1Ping
    intent: Ping the AISPM API
    question: Is the AISPM API up and responding?
  phrasing_ops: 1
  slug: mine-aispm-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AispmDeviceFlags API from MINE — 1 operation(s) for aispmdeviceflags.
  name: MINE AispmDeviceFlags API
  phrasing_intents:
  - id: getDeviceFlags
    intent: Get device flags
    question: What flags are set on my devices?
  phrasing_ops: 1
  slug: mine-aispmdeviceflags-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AispmEnroll API from MINE — 2 operation(s) for aispmenroll.
  name: MINE AispmEnroll API
  phrasing_intents:
  - id: postEnroll
    intent: Enroll a device with a CSR
    question: How do I enroll a new device using a certificate signing request?
  - id: postEnrollRenew
    intent: Renew an existing device enrollment
    question: How do I renew an existing device enrollment?
  phrasing_ops: 2
  slug: mine-aispmenroll-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AispmEnrollmentTokens API from MINE — 3 operation(s) for aispmenrollmenttokens.
  name: MINE AispmEnrollmentTokens API
  phrasing_intents:
  - id: postApiAispmV1EnrollmentTokens
    intent: Create an enrollment token
    question: How do I generate a token for a new enrollment?
  - id: postApiAispmV1EnrollmentTokensRotate
    intent: Rotate enrollment tokens
    question: Can I rotate enrollment tokens to replace old ones?
  - id: deleteApiAispmV1EnrollmentTokensByTokenId
    intent: Delete an enrollment token
    question: How do I revoke an enrollment token?
  phrasing_ops: 3
  slug: mine-aispmenrollmenttokens-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AispmIngest API from MINE — 1 operation(s) for aispmingest.
  name: MINE AispmIngest API
  phrasing_intents:
  - id: postIngest
    intent: Ingest a report
    question: How do I send a report to the ingest endpoint?
  phrasing_ops: 1
  slug: mine-aispmingest-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AispmInsights API from MINE — 1 operation(s) for aispminsights.
  name: MINE AispmInsights API
  phrasing_intents:
  - id: getApiAispmV1Insights
    intent: Get AISPM insights
    question: What does AISPM say about a payment's risk or fraud signals?
  phrasing_ops: 1
  slug: mine-aispminsights-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AispmPublicAgents API from MINE — 4 operation(s) for aispmpublicagents.
  name: MINE AispmPublicAgents API
  phrasing_intents:
  - id: getApiAispmV1PublicAgents
    intent: List discovered AI agents
    question: Which AI agents has my tenant discovered?
  - id: getApiAispmV1PublicAgentsById
    intent: Get one discovered agent
    question: What tools and skills does a discovered agent have?
  - id: getApiAispmV1PublicAgentsByIdVulnerabilities
    intent: List an agent's vulnerabilities
    question: What vulnerabilities were found on an agent?
  - id: getApiAispmV1PublicAgentsByIdSignals
    intent: List an agent's governance signals
    question: What governance signals does an agent have?
  phrasing_ops: 4
  slug: mine-aispmpublicagents-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AispmPublicDevices API from MINE — 2 operation(s) for aispmpublicdevices.
  name: MINE AispmPublicDevices API
  phrasing_intents:
  - id: getApiAispmV1PublicDevices
    intent: List devices discovered for my tenant
    question: Which devices has AISPM discovered for my tenant?
  - id: getApiAispmV1PublicDevicesById
    intent: Get a discovered device's full details
    question: What are the full details of one device?
  phrasing_ops: 2
  slug: mine-aispmpublicdevices-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The Assessment API from MINE — 8 operation(s) for assessment.
  name: MINE Assessment API
  phrasing_intents:
  - id: getApiPublicV1AssessmentList
    intent: List assessments
    question: What assessments of a given type have been created?
  - id: getApiPublicV1AssessmentById
    intent: Get an assessment
    question: What are the details of one assessment?
  - id: postApiPublicV1AssessmentByIdCollaborators
    intent: Invite collaborators to an assessment
    question: How do I invite colleagues to an assessment?
  - id: postApiPublicV1AssessmentFormSubmission
    intent: Submit form content for a system
    question: How do I submit completed form content for a system?
  - id: getApiPublicV1AssessmentByIdFormSubmission
    intent: Get form submissions for an assessment
    question: What form submissions have been made for an assessment?
  - id: postApiPublicV1AssessmentFromTemplate
    intent: Create an assessment from a template
    question: How do I create an assessment from a template?
  - id: postApiPublicV1TprmTrigger
    intent: Trigger a third-party risk assessment
    question: How do I start a third-party risk management assessment?
  - id: postApiPublicV1AssessmentFormSubmissionByIdAttachment
    intent: Upload an attachment to an assessment submission
    question: Can I attach a file to a specific form submission?
  phrasing_ops: 8
  slug: mine-assessment-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The AssessmentTemplate API from MINE — 1 operation(s) for assessmenttemplate.
  name: MINE AssessmentTemplate API
  phrasing_intents:
  - id: getApiPublicV1TemplateList
    intent: List assessment templates
    question: Which assessment templates can I use for my company?
  phrasing_ops: 1
  slug: mine-assessmenttemplate-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The Employee API from MINE — 1 operation(s) for employee.
  name: MINE Employee API
  phrasing_intents:
  - id: getApiPublicV1EmployeeList
    intent: List active employees
    question: Which employees are still active in the company?
  phrasing_ops: 1
  slug: mine-employee-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The EvidenceSearch API from MINE — 1 operation(s) for evidencesearch.
  name: MINE EvidenceSearch API
  phrasing_intents:
  - id: getApiEvidenceSearchRequestByRequestId
    intent: Get an evidence search request
    question: How do I look up an evidence search request by its ID?
  phrasing_ops: 1
  slug: mine-evidencesearch-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The Partners API from MINE — 2 operation(s) for partners.
  name: MINE Partners API
  phrasing_intents:
  - id: postApiPartnersActivateAccount
    intent: Create a partner account
    question: How do I create a new account for a customer?
  - id: getApiPartnersAccountInfo
    intent: Get partner account information
    question: What is the status of a partner account I created?
  phrasing_ops: 2
  slug: mine-partners-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The PrivacyRightsPublic API from MINE — 1 operation(s) for privacyrightspublic.
  name: MINE PrivacyRightsPublic API
  phrasing_intents:
  - id: getApiPublicV1PrivacyRights
    intent: List privacy rights
    question: Which privacy rights are available to users?
  - id: postApiPublicV1PrivacyRights
    intent: Create a privacy right
    question: How do I add a new privacy right for users?
  phrasing_ops: 2
  slug: mine-privacyrightspublic-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The System API from MINE — 6 operation(s) for system.
  name: MINE System API
  phrasing_intents:
  - id: getApiPublicV1SystemList
    intent: List data sources by state
    question: Which data sources in my company are still in draft or need review?
  - id: getApiPublicV1SystemById
    intent: Get a data source
    question: What are the properties of a specific data source?
  - id: patchApiPublicV1SystemById
    intent: Update a data source's properties
    question: Can I change the owner or business units of a data source?
  - id: postApiPublicV1SystemAddCatalogSystem
    intent: Add a data source from the catalog
    question: How do I add a data source that already exists in the catalog?
  - id: postApiPublicV1SystemAddCustomSystem
    intent: Add a custom data source
    question: Can I add a custom data source that isn't in the catalog?
  - id: getApiPublicV1SystemBusinessUnitList
    intent: List business units
    question: Which business units or departments exist in my company?
  - id: postApiPublicV1SystemByIdAiAutofill
    intent: Trigger AI autofill on a data source
    question: Can AI suggest missing properties on a data source?
  phrasing_ops: 7
  slug: mine-system-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The Test API from MINE — 1 operation(s) for test.
  name: MINE Test API
  phrasing_intents:
  - id: getApiTestMe
    intent: Test the API endpoint
    question: How do I test the API's Test endpoint?
  phrasing_ops: 1
  slug: mine-test-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The Tickets API from MINE — 16 operation(s) for tickets.
  name: MINE Tickets API
  phrasing_intents:
  - id: getApiTicketList
    intent: List privacy requests
    question: Which privacy requests have been opened in the last month?
  - id: getApiTicketByTicketId
    intent: Get a privacy request
    question: What are the details of a specific privacy request?
  - id: getApiTicketByTicketIdLog
    intent: Get the log of a privacy request
    question: What has happened to a privacy request over time?
  - id: postApiTicketByTicketIdDueDate
    intent: Set a due date on a request
    question: Can I set a due date on a privacy request?
  - id: postApiTicketCreateV2
    intent: Create a privacy request
    question: How do I submit a new privacy request for a user?
  - id: postApiTicketCreateMany
    intent: Create several privacy requests at once
    question: Can I bulk-create privacy requests for many users?
  - id: getApiTicketGetMetadata
    intent: Read metadata on a privacy request
    question: Can I read custom metadata stored on a privacy request?
  - id: postApiTicketUpdateMetadata
    intent: Store metadata on a privacy request
    question: How do I attach custom metadata to a privacy request?
  phrasing_ops: 17
  slug: mine-tickets-api
- baseURL: https://api.portal.saymine.com/
  baseurl_source: declared
  description: The Webhooks API from MINE — 6 operation(s) for webhooks.
  name: MINE Webhooks API
  phrasing_intents:
  - id: getApiWebhooksConfigurations
    intent: List all webhook configurations
    question: Which webhook endpoints are currently configured?
  - id: getApiWebhooksConfigurationsById
    intent: Get one webhook configuration
    question: How do I look up a single webhook configuration by id?
  - id: postApiWebhooksSubscribe
    intent: Add a new webhook endpoint
    question: How do I start receiving ticket events at my own URL?
  - id: patchApiWebhooksSubscribeById
    intent: Update an existing webhook configuration
    question: How do I change the URL or event types of a webhook I already have?
  - id: postApiWebhooksEndpoint
    intent: Set the default webhook endpoint
    question: How do I replace the current default webhook endpoint?
  - id: deleteApiWebhooksEndpoint
    intent: Disable the default webhook endpoint
    question: How do I stop the default webhook endpoint from receiving events?
  - id: deleteApiWebhooksUnsubscribeById
    intent: Delete a webhook endpoint
    question: How do I remove a webhook endpoint I no longer need?
  phrasing_ops: 7
  slug: mine-webhooks-api
artifact_total: 50
asyncapis:
- description: ''
  name: Mine Webhooks
  slug: mine-webhooks
collections:
- collection_type: open
  name: MineOS Aispm API
  slug: open-mine-aispm-api
- collection_type: open
  name: MineOS Aispm AispmDeviceFlags API
  slug: open-mine-aispmdeviceflags-api
- collection_type: open
  name: MineOS Aispm AispmEnroll API
  slug: open-mine-aispmenroll-api
- collection_type: open
  name: MineOS Aispm AispmEnrollmentTokens API
  slug: open-mine-aispmenrollmenttokens-api
- collection_type: open
  name: MineOS Aispm AispmIngest API
  slug: open-mine-aispmingest-api
- collection_type: open
  name: MineOS Aispm AispmInsights API
  slug: open-mine-aispminsights-api
- collection_type: open
  name: MineOS Aispm AispmPublicAgents API
  slug: open-mine-aispmpublicagents-api
- collection_type: open
  name: MineOS Aispm AispmPublicDevices API
  slug: open-mine-aispmpublicdevices-api
- collection_type: open
  name: MineOS Aispm Assessment API
  slug: open-mine-assessment-api
- collection_type: open
  name: MineOS Aispm AssessmentTemplate API
  slug: open-mine-assessmenttemplate-api
- collection_type: open
  name: MineOS Aispm Employee API
  slug: open-mine-employee-api
- collection_type: open
  name: MineOS Aispm EvidenceSearch API
  slug: open-mine-evidencesearch-api
- collection_type: open
  name: MineOS Aispm Partners API
  slug: open-mine-partners-api
- collection_type: open
  name: MineOS Aispm PrivacyRightsPublic API
  slug: open-mine-privacyrightspublic-api
- collection_type: open
  name: MineOS Aispm System API
  slug: open-mine-system-api
- collection_type: open
  name: MineOS Aispm Test API
  slug: open-mine-test-api
- collection_type: open
  name: MineOS Aispm Tickets API
  slug: open-mine-tickets-api
- collection_type: open
  name: MineOS Aispm Webhooks API
  slug: open-mine-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/mine/capabilities/mine-capability-edges.yml
  title: MINE Business Capability Map
  type: CapabilityMap
  url: capabilities/mine-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mine/overlays/mine-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mine-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mine/agentic-access/mine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mine-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/mine/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mineos.ai/docs/authentication
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mineos.ai/knowledge
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mineos.ai/reference/get_api-public-v1-system-list.md
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.mineos.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/mine/authentication/mine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mine-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mine/llms/mine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mine-llms.txt
- group: agent
  href: https://artifacts.apis.io/mine/mcp/mine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mine-mcp.yml
- group: design
  href: https://artifacts.apis.io/mine/asyncapi/mine-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mine-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/mine/rate-limits/mine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mine-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mine/errors/mine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mine/conventions/mine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mine-conventions.yml
- group: design
  href: https://artifacts.apis.io/mine/lifecycle/mine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mine-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mineos.ai/
- group: design
  href: https://artifacts.apis.io/mine/conformance/mine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mine-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mineos.ai/about-security
- group: auth
  href: https://artifacts.apis.io/mine/security/mine-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mine-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mineos.ai/about-security
- group: auth
  href: https://artifacts.apis.io/mine/security/mine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mine/security/mine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mine-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mine/well-known/mine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mine-well-known.yml
- group: build
  title: ''
  type: Postman
  url: https://developers.mineos.ai/docs/postman-collection
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saymine
- group: company
  title: ''
  type: Blog
  url: https://www.mineos.ai/hub/articles
- group: operate
  title: ''
  type: Support
  url: https://mineos.ai/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mineos.ai/legal/portal-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mineos.ai/legal/portal-privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.mineos.ai
- group: commercial
  href: https://artifacts.apis.io/mine/terms/mine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mine/privacy/mine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mine/compliance/mine-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mine-compliance.yml
- group: other
  href: https://artifacts.apis.io/mine/eligibility/mine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mine/ai-preferences/mine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mine/data-license/mine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mine-data-license.yml
created: '2026-07-17'
description: Mine (MineOS) is a data privacy, governance, and AI security posture management platform backed by Battery Ventures. Its MineOS product automates data mapping and inventory, data subject / privacy rights requests (DSR), consent management, vendor and third-party risk (TPRM) assessments, and AI governance (AISPM) for enterprises, while the MineApp helps individuals reclaim their personal data. The MineOS public API (OpenAPI 3.0.1, API-key Bearer auth, EU + US datacenter endpoints) exposes tickets / privacy requests, data-source systems, assessments and templates, employees and business units, AI agent and device discovery, and webhook subscriptions, plus a hosted remote MCP server for agent access.
image: https://cdn.prod.website-files.com/699ac7647b64bcef08a8aeaa/69c298d5668a7bb9c1d54c47_Open%20Graph%20image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developers.mineos.ai over HTTP.
  name: MINE MCP Server
  slug: mineos
modified: '2026-07-20'
name: MINE
nav: Providers
network: true
overview: 'MINE publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Aispm API, AispmDeviceFlags API, AispmEnroll API, and 15 more. Tagged areas include Company, Privacy, Data Governance, Privacy Operations, and Consent Management.


  The MINE catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MINE''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, and 31 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 2
  name: MINE Rate Limits
  slug: mine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: MINE API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 3
  slug: mine-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.05
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 52.1
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mine/mine-2026-08-07T172945.png
security:
- kind: authentication
  name: MINE Authentication
  slug: mine-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MINE Domain Security
  slug: mine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MINE Vulnerability Disclosure
  slug: mine-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: MINE Trust Center
  slug: mine-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, GDPR, CCPA, HIPAA
skill_count: 5
skills:
- name: Discover AI agents and their posture (AISPM)
  slug: mine-discover-ai-agents
  url: https://artifacts.apis.io/mine/skills/mine-discover-ai-agents.md
- name: Handle a data subject privacy request (DSR)
  slug: mine-handle-privacy-request
  url: https://artifacts.apis.io/mine/skills/mine-handle-privacy-request.md
- name: Manage the data-source inventory
  slug: mine-manage-data-source-inventory
  url: https://artifacts.apis.io/mine/skills/mine-manage-data-source-inventory.md
- name: Run an assessment and trigger third-party risk (TPRM)
  slug: mine-run-assessment
  url: https://artifacts.apis.io/mine/skills/mine-run-assessment.md
- name: Subscribe to MineOS webhooks
  slug: mine-subscribe-webhooks
  url: https://artifacts.apis.io/mine/skills/mine-subscribe-webhooks.md
slug: mine
tags:
- Company
- Privacy
- Data Governance
- Privacy Operations
- Consent Management
- AI Governance
- Third-Party Risk Management
- Compliance
- Security
website: https://www.mineos.ai
---
