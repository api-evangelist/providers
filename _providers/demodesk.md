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
    agent_skills: documented
    agentic_access: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL_template: https://{defaultHost}
  baseurl_source: spec_template
  description: The Externally recorded demos API from Demodesk — 3 operation(s) for externally recorded demos.
  name: Demodesk Externally recorded demos API
  phrasing_intents:
  - id: postApiV1ExternallyRecordedDemos
    intent: Create an externally recorded demo
    question: How do I create a demo from a recording uploaded from a mobile device?
  - id: postApiV1ExternallyRecordedDemosCreateFromMobileRecordingUpload
    intent: Upload a mobile recording to a demo
    question: How do I upload a recording from a mobile device and attach it to a meeting?
  - id: postApiV1ExternallyRecordedDemosCreateFromRecordingUpload
    intent: Upload a recording to a demo
    question: How do I upload a recording and attach it to an existing demo?
  phrasing_ops: 3
  slug: demodesk-externally-recorded-demos-api
- baseURL: https://demodesk.com/api/v2
  baseurl_source: declared
  description: Endpoints to discover recordings and fetch related artifacts.
  name: Demodesk Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings visible to my API key
    question: Which recordings can my API key see?
  - id: getRecording
    intent: Get a recording's details
    question: What metadata and stats does a recording have?
  - id: getRecordingTranscript
    intent: Get a recording's transcript
    question: Can I get the full transcript of a recording?
  - id: batchGetRecordingsTranscripts
    intent: Get transcripts for many recordings at once
    question: Can I fetch transcripts for up to 100 recordings in one request?
  - id: listRecordingSummaries
    intent: List summaries of a recording
    question: What generated summaries exist for a recording?
  - id: listRecordingScorecards
    intent: List scorecards for a recording
    question: Which scorecards have been created for a recording?
  phrasing_ops: 6
  slug: demodesk-recordings-api
- baseURL: https://demodesk.com/api/v2
  baseurl_source: declared
  description: Endpoints regarding user management.
  name: Demodesk Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the user behind the API key
    question: Which user does my API key belong to?
  - id: listUsers
    intent: List active users
    question: Which active users can I see?
  phrasing_ops: 2
  slug: demodesk-users-api
- baseURL: https://demodesk.com/api/v2
  baseurl_source: spec
  description: The Demodesk Public API API from Demodesk — 0 operation(s) for demodesk public api.
  name: Demodesk Public API
  slug: demodesk-demodesk-public-api-api
artifact_total: 20
asyncapis:
- description: Event notifications Demodesk POSTs to a subscriber endpoint.
  name: Demodesk Webhooks
  slug: demodesk-webhooks-asyncapi
collections:
- collection_type: open
  name: API V1 Externally recorded demos API
  slug: open-demodesk-externally-recorded-demos-api
- collection_type: open
  name: API V1 Externally recorded demos Recordings API
  slug: open-demodesk-recordings-api
- collection_type: open
  name: API V1 Externally recorded demos Users API
  slug: open-demodesk-users-api
common:
- group: other
  href: https://artifacts.apis.io/demodesk/overlays/demodesk-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demodesk-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demodesk/overlays/demodesk-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demodesk-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://demodesk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://demodesk.com/api/docs/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.demodesk.com/en/collections/3177803-api-integrations
- group: docs
  title: ''
  type: APIReference
  url: https://help.demodesk.com/en/articles/8518816-api-reference
- group: operate
  title: ''
  type: Support
  url: https://help.demodesk.com
- group: company
  title: ''
  type: Blog
  url: https://demodesk.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://demodesk.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://demodesk.com/manage/auth/register?seatType=ci
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://demodesk.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://demodesk.com/legal/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/demodesk
- group: operate
  title: ''
  type: StatusPage
  url: https://status.demodesk.com
- group: operate
  title: ''
  type: Roadmap
  url: https://demodesk.com/blog
- group: auth
  href: https://artifacts.apis.io/demodesk/authentication/demodesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demodesk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/demodesk/scopes/demodesk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/demodesk-scopes.yml
- group: agent
  href: https://artifacts.apis.io/demodesk/mcp/demodesk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/demodesk-mcp.yml
- group: build
  href: https://artifacts.apis.io/demodesk/mcp/demodesk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/demodesk-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/demodesk/plans/demodesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demodesk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/demodesk/rate-limits/demodesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/demodesk-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/demodesk/llms/demodesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demodesk-llms.txt
- group: agent
  href: https://artifacts.apis.io/demodesk/llms/demodesk-mcp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demodesk-mcp-llms.txt
- group: build
  href: https://artifacts.apis.io/demodesk/packages/demodesk-packages.yml
  title: ''
  type: Packages
  url: packages/demodesk-packages.yml
- group: design
  href: https://artifacts.apis.io/demodesk/components/demodesk-components.yml
  title: ''
  type: Components
  url: components/demodesk-components.yml
- group: agent
  href: https://artifacts.apis.io/demodesk/well-known/demodesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/demodesk-well-known.yml
- group: design
  href: https://artifacts.apis.io/demodesk/conventions/demodesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demodesk-conventions.yml
- group: design
  href: https://artifacts.apis.io/demodesk/conformance/demodesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demodesk-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.demodesk.com
- group: design
  href: https://artifacts.apis.io/demodesk/lifecycle/demodesk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demodesk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/demodesk/lifecycle/demodesk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/demodesk-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/demodesk/security/demodesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demodesk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/demodesk/security/demodesk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/demodesk-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/demodesk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/demodesk/terms/demodesk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/demodesk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/demodesk/privacy/demodesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/demodesk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/demodesk/compliance/demodesk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/demodesk-compliance.yml
- group: other
  href: https://artifacts.apis.io/demodesk/eligibility/demodesk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/demodesk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/demodesk/ai-preferences/demodesk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/demodesk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/demodesk/data-license/demodesk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/demodesk-data-license.yml
created: '2026-07-17'
description: Demodesk is an AI Sales Agent platform for B2B revenue teams, founded in 2018 in Munich, Germany. Four AI agents (Assistant, Coach, Analyst, CRM Concierge) plus a custom AI Agent Builder record and transcribe sales conversations, generate summaries and scorecards, update CRMs (Salesforce, HubSpot, Pipedrive), coach reps, and flag at-risk deals. The company exposes a public REST API (v2, OpenAPI 3.1) for recordings, transcripts, AI summaries, scorecards, and users, authenticated with Bearer API keys, plus a webhook event surface for meeting and recording lifecycle events and an official hosted MCP server (OAuth2) at demodesk.com/mcp. GDPR-native with EU-only data residency (Azure Frankfurt) and ISO 27001:2022 certification.
finops:
- has_sources: true
  method: derived
  name: Demodesk Finops
  primary_unit: user
  service_category: ''
  slug: demodesk-finops
  template: false
image: https://demodesk.com/favicon.ico
layout: provider
mcp_servers:
- description: 'Official hosted, read-only MCP server. Exposes Demodesk meeting recordings, transcripts, AI summaries and coaching scorecards to any MCP client. The company runs a dedicated microsite for it at https:'
  name: Demodesk MCP Server
  slug: demodesk
modified: '2026-09-16'
name: Demodesk
nav: Providers
network: true
overview: 'Demodesk publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Externally recorded demos API, Recordings API, Users API, and 1 more. Tagged areas include Company, Sales, Artificial Intelligence, Conversation Intelligence, and Video Conferencing.


  The Demodesk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Demodesk''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 33 more developer resources.'
plans:
- name: Demodesk Plans Pricing
  plan_count: 3
  slug: demodesk-plans-pricing
- name: Demodesk Price Estimates
  plan_count: 0
  slug: demodesk-price-estimates
random_paper: 4
rate_limits:
- limit_count: 2
  name: Demodesk Rate Limits
  slug: demodesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Demodesk API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 2
  slug: demodesk-rules
scopes:
- name: Demodesk Scopes
  scope_count: 1
  slug: demodesk-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.13
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 61.6
    developer_ergonomics: 41.3
    discoverability: 66.7
    operational_transparency: 50.0
  previous_composite: 59.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/demodesk/demodesk-2026-07-25T211714.png
security:
- kind: authentication
  name: Demodesk Authentication
  slug: demodesk-authentication
  summary_line: apiKey/http/oauth2 · 2 schemes
- kind: domain-security
  name: Demodesk Domain Security
  slug: demodesk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Demodesk Trust Center
  slug: demodesk-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 2
skills:
- name: Fetch Demodesk recording insights
  slug: demodesk-fetch-recording-insights
  url: https://artifacts.apis.io/demodesk/skills/demodesk-fetch-recording-insights.md
- name: React to Demodesk meeting events
  slug: demodesk-react-to-meeting-events
  url: https://artifacts.apis.io/demodesk/skills/demodesk-react-to-meeting-events.md
slug: demodesk
tags:
- Company
- Sales
- Artificial Intelligence
- Conversation Intelligence
- Video Conferencing
- CRM
- Transcription
- Webhook
- MCP
website: https://demodesk.com/
---
