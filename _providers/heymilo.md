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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: HeyMilo Agentic Access
  operation_count: 56
  slug: heymilo-agentic-access
  summary_line: 56 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: The ATS API from HeyMilo — 4 operation(s) for ats.
  name: HeyMilo ATS API
  phrasing_intents:
  - id: resolveAtsCandidate
    intent: Find a candidate in the ATS by email
    question: Is a candidate already in the ATS for this email?
  - id: pushAtsCandidate
    intent: Push a candidate to the ATS
    question: How do I send a new candidate to the ATS?
  - id: getAtsPushStatus
    intent: Check a queued candidate push
    question: Did my candidate push to the ATS go through?
  - id: listAtsConnections
    intent: List ATS integrations for the workspace
    question: Which ATS integrations are set up for my workspace?
  phrasing_ops: 4
  slug: heymilo-ats-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Ingest candidates into an interviewer's workflow (sync or async, single or bulk) and list candidates with their progress.
  name: HeyMilo Candidates API
  phrasing_intents:
  - id: ingestCandidate
    intent: Submit one candidate to an interviewer
    question: How do I submit a single candidate to an interviewer?
  - id: listCandidates
    intent: List candidates for an interviewer
    question: Which candidates have been invited to a specific interviewer?
  - id: ingestCandidatesBulk
    intent: Submit many candidates to an interviewer at once
    question: Can I bulk submit a list of candidates to an interviewer in one request?
  - id: ingestCandidateAsync
    intent: Queue one candidate for async interview processing
    question: How do I queue a single candidate for interview processing without waiting for the result?
  - id: ingestCandidatesBulkAsync
    intent: Queue many candidates for async processing
    question: Can I queue a batch of candidates for interview processing in the background?
  phrasing_ops: 5
  slug: heymilo-candidates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View grouped design template configurations.
  name: HeyMilo Design Template Groups API
  phrasing_intents:
  - id: listDesignTemplateGroups
    intent: List design template groups
    question: What design template groups exist in my workspace?
  - id: getDesignTemplateGroup
    intent: Get a design template group
    question: How do I look up one design template group by ID?
  phrasing_ops: 2
  slug: heymilo-design-template-groups-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View design templates that control the candidate interview UI.
  name: HeyMilo Design Templates API
  phrasing_intents:
  - id: listDesignTemplates
    intent: List design templates
    question: What design templates are available in my workspace?
  - id: getDesignTemplate
    intent: Get a design template
    question: How do I view the details of one design template?
  phrasing_ops: 2
  slug: heymilo-design-templates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Manage custom domains for white-labelled interview URLs.
  name: HeyMilo Domains API
  phrasing_intents:
  - id: listDomains
    intent: List custom domains
    question: Which custom domains are configured for my workspace?
  - id: getDomain
    intent: Get a custom domain
    question: How do I look up one custom domain by ID?
  phrasing_ops: 2
  slug: heymilo-domains-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View grouped email template configurations.
  name: HeyMilo Email Template Groups API
  phrasing_intents:
  - id: listEmailTemplateGroups
    intent: List email template groups
    question: Which email template groups exist in my workspace?
  - id: getEmailTemplateGroup
    intent: Get an email template group
    question: How do I look up one email template group by ID?
  phrasing_ops: 2
  slug: heymilo-email-template-groups-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View email templates configured for candidate outreach.
  name: HeyMilo Email Templates API
  phrasing_intents:
  - id: listEmailTemplates
    intent: List email templates
    question: Which email templates are configured for my workspace?
  - id: getEmailTemplate
    intent: Get an email template
    question: How do I view the subject and body of one email template?
  phrasing_ops: 2
  slug: heymilo-email-templates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from HeyMilo — 1 operation(s) for health.
  name: HeyMilo Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the HeyMilo health endpoint
    question: Is the HeyMilo health check up?
  phrasing_ops: 1
  slug: heymilo-health-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View interview templates, reusable agent configurations cloned from a blueprint posting (workflow, questions, criteria, agent settings).
  name: HeyMilo Interview Templates API
  phrasing_intents:
  - id: listInterviewTemplates
    intent: List interview templates
    question: Which interview templates are configured in my workspace?
  - id: getInterviewTemplate
    intent: Get an interview template
    question: How do I view one interview template's configuration?
  phrasing_ops: 2
  slug: heymilo-interview-templates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Create, read, update, and manage interviewers. An interviewer (posting) combines job details with an AI agent configuration and agentic workflow.
  name: HeyMilo Interviewers API
  phrasing_intents:
  - id: createPosting
    intent: Create an interviewer with an agentic workflow
    question: How do I create an AI interviewer that asks candidates questions?
  - id: listPostings
    intent: List interviewers
    question: Which interviewers are set up in my workspace?
  - id: listPostingSummaries
    intent: List interviewer summaries
    question: Can I get just the titles and names of my interviewers?
  - id: getPosting
    intent: Get an interviewer's full details
    question: What workflow and questions does a specific interviewer have?
  - id: updatePosting
    intent: Update an interviewer
    question: Can I change the deadline or scheduling URL on an existing interviewer?
  - id: getPostingStats
    intent: Get an interviewer's stats
    question: How many candidates have completed each interviewer?
  - id: updateInterviewerWorkflowStep
    intent: Update one workflow step
    question: Can I change the config of just one step in an interviewer's workflow?
  - id: archivePosting
    intent: Archive an interviewer
    question: How do I stop an interviewer from accepting new candidates?
  phrasing_ops: 10
  slug: heymilo-interviewers-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Retrieve full interview results (scorecard, transcript, resume evaluation) and manage per-interview metadata.
  name: HeyMilo Interviews API
  phrasing_intents:
  - id: getInterviewData
    intent: Get full interview results
    question: How do I see the full interview results across all workflow steps?
  - id: getInterviewMetadata
    intent: Get interview metadata
    question: How do I read the metadata attached to an interview?
  - id: setInterviewMetadata
    intent: Set interview metadata
    question: How do I attach custom metadata to an interview?
  - id: deleteInterviewMetadata
    intent: Remove all interview metadata
    question: How do I clear all metadata from an interview?
  phrasing_ops: 4
  slug: heymilo-interviews-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: List provisioned phone numbers for SMS and voice agents.
  name: HeyMilo Phone Numbers API
  phrasing_intents:
  - id: listPhoneNumbers
    intent: List provisioned phone numbers
    question: Which phone numbers have been provisioned for my workspace?
  - id: getPhoneNumber
    intent: Get a provisioned phone number
    question: How do I look up one provisioned phone number by ID?
  phrasing_ops: 2
  slug: heymilo-phone-numbers-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: 'Create, read, update, delete, and reorder questions and criteria for an interviewer''s workflow. Covers all modalities: voice, sms, form, resume_eligibility, resume_scoring, and voice_tags.'
  name: HeyMilo Questions API
  phrasing_intents:
  - id: listQuestions
    intent: List interview questions for a posting
    question: What questions are set up for a job posting?
  - id: createQuestion
    intent: Add a question to a posting
    question: How do I add a voice or SMS question to a job posting?
  - id: getQuestion
    intent: Get one question from a posting
    question: What text and scoring does a specific posting question have?
  - id: updateQuestion
    intent: Update a posting question
    question: Can I change the text or scoring of an existing posting question?
  - id: deleteQuestion
    intent: Delete a question from a posting
    question: How do I remove a question from a job posting?
  - id: reorderQuestions
    intent: Reorder questions of one modality
    question: How do I change the order questions appear in for a posting?
  phrasing_ops: 6
  slug: heymilo-questions-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Schema Discovery API from HeyMilo — 2 operation(s) for schema discovery.
  name: HeyMilo Schema Discovery API
  phrasing_intents:
  - id: list_agent_types_api_v2_schemas_agents_get
    intent: List supported agent types
    question: Which agent types can I use to build interviewers?
  - id: list_question_types_api_v2_schemas_question_types_get
    intent: List supported question types
    question: What question and criteria types can I use in interviews?
  phrasing_ops: 2
  slug: heymilo-schema-discovery-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Manage sender email addresses used for candidate communications.
  name: HeyMilo Sender Emails API
  phrasing_intents:
  - id: listSenderEmails
    intent: List sender email addresses
    question: Which sender email addresses are configured for my workspace?
  - id: getSenderEmail
    intent: Get a sender email address
    question: What are the details of one sender email address?
  phrasing_ops: 2
  slug: heymilo-sender-emails-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Browse the workspace voice registry for AI interviewer voices.
  name: HeyMilo Voices API
  phrasing_intents:
  - id: listVoices
    intent: List voices in the workspace registry
    question: Which voices are registered in my workspace?
  - id: getVoicePreview
    intent: Preview a voice's audio
    question: Can I hear a sample of a voice before using it?
  - id: getVoice
    intent: Get a voice by ID
    question: How do I look up one voice in the registry by its ID?
  phrasing_ops: 3
  slug: heymilo-voices-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Register, list, and manage webhook endpoints that receive real-time event notifications.
  name: HeyMilo Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook URL
    question: How do I get event notifications sent to my own endpoint?
  - id: listWebhooks
    intent: List active webhooks
    question: Which webhooks are currently active on my workspace?
  - id: getWebhook
    intent: Get a webhook's details
    question: What URL and event type does a specific webhook use?
  - id: deleteWebhook
    intent: Deactivate a webhook
    question: How do I stop event notifications going to a webhook?
  phrasing_ops: 4
  slug: heymilo-webhooks-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: List the workspaces accessible to the authenticated caller. API-key callers receive a single entry; OAuth callers receive every workspace they are a member of.
  name: HeyMilo Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces I can access
    question: Which HeyMilo workspaces can I operate on?
  phrasing_ops: 1
  slug: heymilo-workspaces-api
artifact_total: 47
asyncapis:
- description: HeyMilo delivers real-time HTTP notifications across the candidate interview lifecycle. Register a webhook via the Public REST API (POST /api/v2/webhooks) with a destination URL, an event_type, and th
  name: HeyMilo Webhooks
  slug: heymilo-webhooks
collections:
- collection_type: open
  name: HeyMilo Public ATS API
  slug: open-heymilo-ats-api
- collection_type: open
  name: HeyMilo Public ATS Candidates API
  slug: open-heymilo-candidates-api
- collection_type: open
  name: HeyMilo Public ATS Design Template Groups API
  slug: open-heymilo-design-template-groups-api
- collection_type: open
  name: HeyMilo Public ATS Design Templates API
  slug: open-heymilo-design-templates-api
- collection_type: open
  name: HeyMilo Public ATS Domains API
  slug: open-heymilo-domains-api
- collection_type: open
  name: HeyMilo Public ATS Email Template Groups API
  slug: open-heymilo-email-template-groups-api
- collection_type: open
  name: HeyMilo Public ATS Email Templates API
  slug: open-heymilo-email-templates-api
- collection_type: open
  name: HeyMilo Public ATS Health API
  slug: open-heymilo-health-api
- collection_type: open
  name: HeyMilo Public ATS Interview Templates API
  slug: open-heymilo-interview-templates-api
- collection_type: open
  name: HeyMilo Public ATS Interviewers API
  slug: open-heymilo-interviewers-api
- collection_type: open
  name: HeyMilo Public ATS Interviews API
  slug: open-heymilo-interviews-api
- collection_type: open
  name: HeyMilo Public ATS Phone Numbers API
  slug: open-heymilo-phone-numbers-api
- collection_type: open
  name: HeyMilo Public ATS Questions API
  slug: open-heymilo-questions-api
- collection_type: open
  name: HeyMilo Public ATS Schema Discovery API
  slug: open-heymilo-schema-discovery-api
- collection_type: open
  name: HeyMilo Public ATS Sender Emails API
  slug: open-heymilo-sender-emails-api
- collection_type: open
  name: HeyMilo Public ATS Voices API
  slug: open-heymilo-voices-api
- collection_type: open
  name: HeyMilo Public ATS Webhooks API
  slug: open-heymilo-webhooks-api
- collection_type: open
  name: HeyMilo Public ATS Workspaces API
  slug: open-heymilo-workspaces-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/heymilo/overview
- group: other
  href: https://artifacts.apis.io/heymilo/capabilities/heymilo-capability-edges.yml
  title: HeyMilo Business Capability Map
  type: CapabilityMap
  url: capabilities/heymilo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heymilo/agentic-access/heymilo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heymilo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/heymilo/security/heymilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heymilo-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.heymilo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.heymilo.ai/documentation/get-started/landing
- group: docs
  title: ''
  type: APIReference
  url: https://docs.heymilo.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.heymilo.ai/documentation/get-started/what-is-heymilo
- group: company
  title: ''
  type: Website
  url: https://www.heymilo.ai
- group: start
  title: ''
  type: SignUp
  url: https://www.heymilo.ai/book-a-demo
- group: company
  title: ''
  type: Blog
  url: https://www.heymilo.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.heymilo.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heymilo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heymilo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heymilo.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heymilo.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.heymilo.ai
- group: auth
  title: ''
  type: Compliance
  url: https://trust.warden-ai.com/heymilo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heymilo/
- group: build
  title: ''
  type: Integrations
  url: https://www.heymilo.ai/integrations
- group: agent
  href: https://artifacts.apis.io/heymilo/mcp/heymilo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heymilo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heymilo/llms/heymilo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heymilo-llms.txt
- group: agent
  href: https://artifacts.apis.io/heymilo/well-known/heymilo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heymilo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/heymilo/authentication/heymilo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heymilo-authentication.yml
- group: design
  href: https://artifacts.apis.io/heymilo/conventions/heymilo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heymilo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/heymilo/rate-limits/heymilo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heymilo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/heymilo/errors/heymilo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heymilo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heymilo/lifecycle/heymilo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heymilo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/heymilo/conformance/heymilo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heymilo-conformance.yml
- group: design
  href: https://artifacts.apis.io/heymilo/asyncapi/heymilo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/heymilo-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/heymilo/asyncapi/heymilo-webhooks.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/heymilo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/heymilo/data-model/heymilo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heymilo-data-model.yml
- group: design
  href: https://artifacts.apis.io/heymilo/components/heymilo-components.yml
  title: ''
  type: Components
  url: components/heymilo-components.yml
- group: agent
  href: https://artifacts.apis.io/heymilo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/heymilo/overlays/heymilo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/heymilo-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/heymilo/terms/heymilo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heymilo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heymilo/privacy/heymilo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heymilo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heymilo/compliance/heymilo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/heymilo-compliance.yml
- group: other
  href: https://artifacts.apis.io/heymilo/eligibility/heymilo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heymilo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heymilo/ai-preferences/heymilo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heymilo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heymilo/data-license/heymilo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heymilo-data-license.yml
created: '2026-07-17'
description: HeyMilo AI is an agentic recruiting platform for high-volume hiring teams — staffing agencies, corporate recruiters, BPOs, franchises, and data-annotation operations. It combines candidate sourcing from your ATS, conversational SMS and smart-form pre-screening, resume analysis, and live AI voice and video interviews (with built-in cheat detection), then scores and ranks candidates with analytics, reporting, and fully white-labeled workflows. The HeyMilo Public API (v2.0.0, base https://api.heymilo.ai) exposes programmatic control over interviewers (postings), candidate ingestion, interview data and transcripts, questions, webhooks, templates, voices, phone numbers, domains, and ATS push/resolve — authenticated with an X-API-KEY header and rate limited to 300 requests per minute. A read-only hosted MCP server at https://mcp.heymilo.ai/mcp lets any MCP client query candidates, jobs, and interviews in natural language. HeyMilo raised $6M to scale agentic recruiting and is backed
  by Canaan Partners.
image: https://www.heymilo.ai/images/og-default.png
layout: provider
mcp_servers:
- description: HeyMilo hosts a read-only Model Context Protocol server that exposes the same data surfaces an authenticated user sees in app.heymilo.ai, scoped to the workspaces the identity can access. Every tool i
  name: HeyMilo MCP Server
  slug: heymilo
modified: '2026-07-19'
name: HeyMilo
nav: Providers
network: true
overview: 'HeyMilo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including ATS API, Candidates API, Design Template Groups API, and 15 more. Tagged areas include Company, Recruiting, Hiring, Human Resources, and Artificial Intelligence.


  The HeyMilo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HeyMilo''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, support, authentication, and 34 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 1
  name: HeyMilo Rate Limits
  slug: heymilo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: HeyMilo API Rules
  rule_count: 64
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 14
  slug: heymilo-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.8
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.71
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.4
    contract_governance: 31.8
    contract_quality: 67.6
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heymilo/heymilo-2026-07-25T221122.png
security:
- kind: authentication
  name: HeyMilo Authentication
  slug: heymilo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: HeyMilo Domain Security
  slug: heymilo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HeyMilo Trust Center
  slug: heymilo-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Create an interviewer and ingest candidates
  slug: heymilo-create-interviewer-and-ingest
  url: https://artifacts.apis.io/heymilo/skills/heymilo-create-interviewer-and-ingest.md
- name: Review a candidate pipeline and pull interview results
  slug: heymilo-review-pipeline
  url: https://artifacts.apis.io/heymilo/skills/heymilo-review-pipeline.md
- name: Subscribe to interview events and sync candidates to the ATS
  slug: heymilo-webhooks-and-ats-sync
  url: https://artifacts.apis.io/heymilo/skills/heymilo-webhooks-and-ats-sync.md
slug: heymilo
tags:
- Company
- Recruiting
- Hiring
- Human Resources
- Artificial Intelligence
- AI Agents
- Interviewing
- Candidate Screening
- Voice AI
- Webhook
- ATS Integration
website: https://www.heymilo.ai
---
