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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sully.ai
  baseurl_source: declared
  description: 'Clinical AI REST API at https://api.sully.ai: Sully M1 chat completions (OpenAI-compatible, under /openai/v1), synchronous note generation (POST /v3/notes; asynchronous /v2/notes for legacy customers)'
  name: Sully AI API
  slug: scribe
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/sully-ai/mcp/sully-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sully-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sully-ai/mcp/sully-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sully-ai-mcp.yml
- group: design
  href: https://artifacts.apis.io/sully-ai/rules/sully-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sully-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sully-ai/json-ld/sully-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sully-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sully-ai/vocabulary/sully-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sully-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sully-ai/data-model/sully-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sully-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sully-ai/conventions/sully-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sully-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sully-ai/authentication/sully-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sully-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sully-ai/errors/sully-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sully-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sully-ai/conformance/sully-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sully-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sully-ai/plans/sully-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sully-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sully.ai/
- group: agent
  href: https://artifacts.apis.io/sully-ai/llms/sully-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sully-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sully-ai/a2a/sully-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sully-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sully-ai/well-known/sully-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sully-ai-status-security.txt
- group: agent
  href: https://artifacts.apis.io/sully-ai/well-known/sully-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sully-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sully-ai/hosts/sully-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sully-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sully-ai/integrations/sully-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sully-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sully-ai/vendors/sully-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sully-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/sully-ai/packages/sully-ai-packages.yml
  title: ''
  type: Packages
  url: packages/sully-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sully.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sully.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.sully.ai/help-center/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sully.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.sully.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.sully.ai/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sully.ai/help-center/get-started
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.sully.ai/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sully.ai/release-notes
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sully.ai/api
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.api.sully.ai/
- group: auth
  href: https://artifacts.apis.io/sully-ai/security/sully-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sully-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sully-ai/security/sully-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sully-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sully.ai
- group: company
  title: ''
  type: AboutUs
  url: https://www.sully.ai/about-us
- group: other
  title: ''
  type: Products
  url: https://www.sully.ai/products
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sully.ai
- group: company
  title: ''
  type: Blog
  url: https://www.sully.ai/blog
- group: other
  title: ''
  type: Labs
  url: https://www.sully.ai/labs
- group: operate
  title: ''
  type: Contact
  url: https://www.sully.ai/demo-em
- group: operate
  title: ''
  type: Support
  url: mailto:support@sully.ai
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sullyai
- group: commercial
  href: https://artifacts.apis.io/sully-ai/terms/sully-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sully-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sully-ai/privacy/sully-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sully-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sully-ai/eligibility/sully-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sully-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sully-ai/ai-preferences/sully-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sully-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sully-ai/data-license/sully-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sully-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.sully.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.sully.ai/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://legacy.docs.sully.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://legacy.docs.sully.ai/.well-known/skills/index.json
created: '2026-05-24'
description: 'Sully.ai is a US healthcare AI company that sells a team of "AI employees" for clinical and administrative work, including an AI Scribe, AI Receptionist, AI Triage Nurse, AI Medical Coder, AI Pharmacist and AI Consultant, integrated with EHRs such as Epic, Cerner, MEDITECH and Athenahealth. Its developer program (www.sully.ai/api, docs.sully.ai) exposes the same clinical intelligence as public APIs at https://api.sully.ai: Sully M1, a general-purpose clinical LLM behind an OpenAI-compatible Chat Completions endpoint; synchronous clinical note generation from a transcript and a caller-supplied template (v3, with v2 kept for legacy customers); Text to JSON extraction against a caller-supplied JSON Schema; prerecorded audio transcription; and streaming transcription over WebSocket. REST requests authenticate with X-Account-Id and X-Api-Key headers, API keys are issued from the dashboard at dashboard.api.sully.ai, and official TypeScript and Python SDKs are published under the
  sullyai GitHub org. A medical coding (ICD-10-CM) API is listed as coming soon.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sully-ai.png
json_schemas:
- name: DeleteV1NotesNoteidResponse
  property_count: 4
  slug: sully-ai-delete-v1-notes-noteid-response
- name: GetV1NotesNoteidResponse
  property_count: 5
  slug: sully-ai-get-v1-notes-noteid-response
- name: GetV2NotesNoteidResponse
  property_count: 5
  slug: sully-ai-get-v2-notes-noteid-response
- name: PostV1NotesRequest
  property_count: 11
  slug: sully-ai-post-v1-notes-request
- name: PostV1UtilsTextToJsonRequest
  property_count: 2
  slug: sully-ai-post-v1-utils-text-to-json-request
- name: PostV2AudioTranscriptionsRequest
  property_count: 3
  slug: sully-ai-post-v2-audio-transcriptions-request
- name: PostV2NotesRequest
  property_count: 3
  slug: sully-ai-post-v2-notes-request
- name: PostV3NotesRequest
  property_count: 3
  slug: sully-ai-post-v3-notes-request
jsonld:
- class_count: 14
  name: Sully Ai Context
  property_count: 25
  slug: sully-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.sully.ai; 3 tools listed.
  name: Sully Developer Docs MCP
  slug: sully-developer-docs-mcp
modified: '2026-12-06'
name: Sully AI
nav: Providers
network: true
overview: 'Sully AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Health Tech, Medical AI, Clinical AI, and AI Scribe.


  The Sully AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sully AI''s developer surface includes authentication, pricing, getting-started guide, changelog, signup flow, documentation, engineering blog, and 44 more developer resources.'
plans:
- name: Sully AI Plans Pricing
  plan_count: 5
  slug: sully-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Sully AI Rate Limits
  slug: sully-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Sully AI API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: sully-ai-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 54.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 26.2
    developer_ergonomics: 64.4
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 56.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sully-ai/sully-ai-2026-06-20T194647.png
security:
- kind: authentication
  name: Sully AI Authentication
  slug: sully-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sully AI Domain Security
  slug: sully-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sully AI Trust Center
  slug: sully-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: sully-ai
tags:
- Healthcare
- Health Tech
- Medical AI
- Clinical AI
- AI Scribe
- Ambient Scribe
- Clinical Documentation
- SOAP Notes
- Medical Coding
- ICD-10
- CPT
- SNOMED
- Speech-to-Text
- Audio Transcription
- Real-Time Streaming
- WebSocket
- Webhook
- EHR Integration
- Epic
- Cerner
- HIPAA
- AI Agents
- Workflow Automation
- Healthcare Automation
website: https://www.sully.ai
---
