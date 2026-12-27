---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 33.2
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://api.eu.corti.app/v2
  baseurl_source: declared
  description: Real-time, bidirectional stateless dictation over WebSocket, returning live transcripts and detected commands.
  name: Corti Speech to Text API
  slug: corti-speech-to-text-api
- baseURL: https://api.eu.corti.app/v2
  baseurl_source: declared
  description: Real-time ambient documentation over WebSocket, returning live transcripts and extracted clinical facts.
  name: Corti Ambient Documentation API
  slug: corti-ambient-documentation-api
- description: Generate clinical documents and structured/guided documents from interactions and templates.
  name: Corti Text Generation API
  slug: corti-text-generation-api
- description: Stateless prediction of ICD-10-CM/PCS, ICD-10 (international/UK/FR/GM), OPCS-4, OPS, CCAM and CPT codes from clinical text.
  name: Corti Medical Coding API
  slug: corti-medical-coding-api
- description: Build and orchestrate healthcare agents over the A2A protocol with prebuilt medical experts and MCP tool integration.
  name: Corti Agentic Framework API
  slug: corti-agentic-framework-api
- description: OpenAI-compatible (Chat Completions, Responses, Completions, Embeddings) and Anthropic-compatible (Messages) frontier models hosted on EU infrastructure.
  name: Corti Models API
  slug: corti-models-api
- description: Programmatically manage customers, users, quotas and usage for a Corti Console project.
  name: Corti Administration API
  slug: corti-administration-api
- description: Embeddable ambient clinical scribe via Web Component, PostMessage (iframe/WebView) and Window APIs.
  name: Corti Assistant Embedded
  slug: corti-assistant-embedded
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/corti/security/corti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corti.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.corti.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corti.ai/get_started/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.corti.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corti.ai/get_started/welcome
- group: operate
  title: ''
  type: Support
  url: https://help.corti.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://corti.ai/stories
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corticph
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.corti.ai/about/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://corti.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.corti.app/signup
- group: start
  title: ''
  type: Login
  url: https://console.corti.app/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corti.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corti.ai/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.corti.ai
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.corti.ai/release-notes/change-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://corti.ai/safety
- group: agent
  href: https://artifacts.apis.io/corti/llms/corti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corti-llms.txt
- group: agent
  href: https://artifacts.apis.io/corti/well-known/corti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corti-well-known.yml
- group: auth
  href: https://artifacts.apis.io/corti/authentication/corti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corti-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corti/scopes/corti-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corti-scopes.yml
- group: build
  href: https://artifacts.apis.io/corti/packages/corti-packages.yml
  title: ''
  type: Packages
  url: packages/corti-packages.yml
- group: build
  href: https://artifacts.apis.io/corti/packages/corti-packages.yml
  title: ''
  type: SDKs
  url: packages/corti-packages.yml
- group: design
  href: https://artifacts.apis.io/corti/conformance/corti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corti-conformance.yml
- group: auth
  href: https://artifacts.apis.io/corti/security/corti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corti-trust-center.yml
- group: design
  href: https://artifacts.apis.io/corti/lifecycle/corti-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corti-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/corti/changelog/corti-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corti-changelog.yml
- group: design
  href: https://artifacts.apis.io/corti/conventions/corti-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corti-conventions.yml
- group: design
  href: https://artifacts.apis.io/corti/components/corti-components.yml
  title: ''
  type: Components
  url: components/corti-components.yml
- group: start
  href: https://artifacts.apis.io/corti/sandbox/corti-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/corti-sandbox.yml
- group: design
  href: https://artifacts.apis.io/corti/data-model/corti-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corti-data-model.yml
- group: design
  href: https://artifacts.apis.io/corti/errors/corti-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corti-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/corti/mcp/corti-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corti-mcp.yml
- group: docs
  href: https://artifacts.apis.io/corti/asyncapi/corti-transcribe-asyncapi.json
  title: ''
  type: AsyncAPI
  url: asyncapi/corti-transcribe-asyncapi.json
- group: docs
  href: https://artifacts.apis.io/corti/asyncapi/corti-stream-asyncapi.json
  title: ''
  type: AsyncAPI
  url: asyncapi/corti-stream-asyncapi.json
- group: design
  title: ''
  type: Webhooks
  url: https://docs.corti.ai/assistant/events
- group: agent
  href: https://artifacts.apis.io/corti/skills/corti-realtime-transcription.md
  title: Corti real-time speech-to-text
  type: AgentSkill
  url: skills/corti-realtime-transcription.md
- group: agent
  href: https://artifacts.apis.io/corti/skills/corti-ambient-documentation.md
  title: Corti ambient documentation
  type: AgentSkill
  url: skills/corti-ambient-documentation.md
- group: commercial
  href: https://artifacts.apis.io/corti/terms/corti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corti/privacy/corti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corti-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/corti/deprecation/corti-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/corti-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/corti/eligibility/corti-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corti-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corti/ai-preferences/corti-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corti-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corti/data-license/corti-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corti-data-license.yml
created: '2026-07-17'
description: 'Corti is a healthcare AI platform for developers, offering a full stack of clinical AI building blocks over a single OAuth 2.0-secured API: real-time speech-to-text (dictation and ambient documentation over WebSocket), clinical text generation and structured/guided documents, AI-assisted medical coding (ICD-10, CPT, OPCS-4, CCAM, OPS and more), fact extraction, an Agentic Framework (A2A protocol with prebuilt medical experts and MCP integration), OpenAI/Anthropic-compatible EU-hosted Corti Models, and an embeddable Corti Assistant clinical scribe. The platform is EU/US data-resident and carries extensive healthcare compliance (SOC 2, ISO 27001/13485/42001, HIPAA, GDPR, EU AI Act, FedRAMP, NHS DTAC/DCB0129). Backed by Atomico and Prosus Ventures.'
image: https://mintlify.s3.us-west-1.amazonaws.com/corti/logo/embedded-assistant.svg
layout: provider
mcp_servers:
- description: Corti does not publish a hosted/remote MCP server for its own API; instead the Corti Agentic Framework acts as an MCP *client*, registering and calling external MCP servers (streamable_http transport,
  name: Corti MCP Server
  slug: corti
modified: '2026-07-18'
name: Corti
nav: Providers
network: true
overview: 'Corti is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Speech to Text API, Ambient Documentation API, and 6 more. Tagged areas include Company, Health, Healthcare, Artificial Intelligence, and Speech-to-Text.


  Corti''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
random_paper: 25
scopes:
- name: Corti Scopes
  scope_count: 44
  slug: corti-scopes
  summary_line: 44 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 12.1
      score: 25.6
      weight: 0.15
    base: 56.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.38
  coverage:
    artifact_dirs: 30
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 44.8
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 61.9
  previous_composite: 58.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corti/corti-2026-07-25T210446.png
security:
- kind: authentication
  name: Corti Authentication
  slug: corti-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Corti Domain Security
  slug: corti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Corti Trust Center
  slug: corti-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, ISO 13485, ISO 42001, ISO 14971, ISO 62366, HIPAA, GDPR, EU AI Act, DORA, NIS2, NHS DSPT, NHS DTAC, NHS DCB0129, FedRAMP, Cyber Essentials Plus, ISAE 3000, BSI C5, CE Mark
skill_count: 2
skills:
- name: Corti ambient documentation (stream)
  slug: corti-ambient-documentation
  url: https://artifacts.apis.io/corti/skills/corti-ambient-documentation.md
- name: Corti real-time speech-to-text (transcribe)
  slug: corti-realtime-transcription
  url: https://artifacts.apis.io/corti/skills/corti-realtime-transcription.md
slug: corti
tags:
- Company
- Health
- Healthcare
- Artificial Intelligence
- Speech-to-Text
- Medical Coding
- Clinical Documentation
- Agents
- Machine Learning
- Real-Time
website: https://www.corti.ai
---
