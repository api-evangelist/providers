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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-12'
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
  slug: heymilo-ats-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Ingest candidates into an interviewer's workflow (sync or async, single or bulk) and list candidates with their progress.
  name: HeyMilo Candidates API
  slug: heymilo-candidates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View grouped design template configurations.
  name: HeyMilo Design Template Groups API
  slug: heymilo-design-template-groups-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View design templates that control the candidate interview UI.
  name: HeyMilo Design Templates API
  slug: heymilo-design-templates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Manage custom domains for white-labelled interview URLs.
  name: HeyMilo Domains API
  slug: heymilo-domains-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View grouped email template configurations.
  name: HeyMilo Email Template Groups API
  slug: heymilo-email-template-groups-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View email templates configured for candidate outreach.
  name: HeyMilo Email Templates API
  slug: heymilo-email-templates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from HeyMilo — 1 operation(s) for health.
  name: HeyMilo Health API
  slug: heymilo-health-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: View interview templates, reusable agent configurations cloned from a blueprint posting (workflow, questions, criteria, agent settings).
  name: HeyMilo Interview Templates API
  slug: heymilo-interview-templates-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Create, read, update, and manage interviewers. An interviewer (posting) combines job details with an AI agent configuration and agentic workflow.
  name: HeyMilo Interviewers API
  slug: heymilo-interviewers-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Retrieve full interview results (scorecard, transcript, resume evaluation) and manage per-interview metadata.
  name: HeyMilo Interviews API
  slug: heymilo-interviews-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: List provisioned phone numbers for SMS and voice agents.
  name: HeyMilo Phone Numbers API
  slug: heymilo-phone-numbers-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: 'Create, read, update, delete, and reorder questions and criteria for an interviewer''s workflow. Covers all modalities: voice, sms, form, resume_eligibility, resume_scoring, and voice_tags.'
  name: HeyMilo Questions API
  slug: heymilo-questions-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Schema Discovery API from HeyMilo — 2 operation(s) for schema discovery.
  name: HeyMilo Schema Discovery API
  slug: heymilo-schema-discovery-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Manage sender email addresses used for candidate communications.
  name: HeyMilo Sender Emails API
  slug: heymilo-sender-emails-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Browse the workspace voice registry for AI interviewer voices.
  name: HeyMilo Voices API
  slug: heymilo-voices-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: Register, list, and manage webhook endpoints that receive real-time event notifications.
  name: HeyMilo Webhooks API
  slug: heymilo-webhooks-api
- baseURL: https://api.heymilo.ai
  baseurl_source: declared
  description: List the workspaces accessible to the authenticated caller. API-key callers receive a single entry; OAuth callers receive every workspace they are a member of.
  name: HeyMilo Workspaces API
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
  title: ''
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


  HeyMilo''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, support, authentication, and 33 more developer resources.'
random_paper: 3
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
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 18.8
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.01
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 56.4
    contract_governance: 31.8
    contract_quality: 65.4
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 56.3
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
    score: 21.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
- name: Review a candidate pipeline and pull interview results
  slug: heymilo-review-pipeline
- name: Subscribe to interview events and sync candidates to the ATS
  slug: heymilo-webhooks-and-ats-sync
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
