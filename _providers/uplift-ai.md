---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Uplift AI Agentic Access
  operation_count: 68
  slug: uplift-ai-agentic-access
  summary_line: 68 operations · 38 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Assistants API from Uplift AI, for assistants.
  name: Uplift AI Assistants API
  slug: uplift-ai-assistants-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Authoring an assistant API from Uplift AI, for authoring an assistant.
  name: Uplift AI Authoring an assistant API
  slug: uplift-ai-authoring-an-assistant-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Campaign outcomes API from Uplift AI, for campaign outcomes.
  name: Uplift AI Campaign outcomes API
  slug: uplift-ai-campaign-outcomes-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Campaigns API from Uplift AI, for campaigns.
  name: Uplift AI Campaigns API
  slug: uplift-ai-campaigns-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Contacts API from Uplift AI, for contacts.
  name: Uplift AI Contacts API
  slug: uplift-ai-contacts-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Google Sheet sources API from Uplift AI, for google sheet sources.
  name: Uplift AI Google Sheet sources API
  slug: uplift-ai-google-sheet-sources-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Integrations & delivery health API from Uplift AI, for integrations & delivery health.
  name: Uplift AI Integrations & delivery health API
  slug: uplift-ai-integrations-delivery-health-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Sessions & call records API from Uplift AI, for sessions & call records.
  name: Uplift AI Sessions & call records API
  slug: uplift-ai-sessions-call-records-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Starting a conversation API from Uplift AI, for starting a conversation.
  name: Uplift AI Starting a conversation API
  slug: uplift-ai-starting-a-conversation-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Synthesis API from Uplift AI, for synthesis.
  name: Uplift AI Synthesis API
  slug: uplift-ai-synthesis-api
- baseURL: https://api.upliftai.org/v1
  baseurl_source: declared
  description: The Transcribe API from Uplift AI, for transcribe.
  name: Uplift AI Transcribe API
  slug: uplift-ai-transcribe-api
artifact_total: 36
asyncapis:
- description: ''
  name: Uplift Ai Webhooks
  slug: uplift-ai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/uplift-ai/mcp/uplift-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/uplift-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/uplift-ai/mcp/uplift-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uplift-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uplift-ai/agentic-access/uplift-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uplift-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/uplift-ai/rate-limits/uplift-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uplift-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uplift-ai/plans/uplift-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uplift-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/rules/uplift-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/uplift-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/json-ld/uplift-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uplift-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/uplift-ai/vocabulary/uplift-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uplift-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uplift-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/asyncapi/uplift-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uplift-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/data-model/uplift-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uplift-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/components/uplift-ai-components.yml
  title: ''
  type: Components
  url: components/uplift-ai-components.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/conventions/uplift-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uplift-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/conventions/uplift-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uplift-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/uplift-ai/sandbox/uplift-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uplift-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/lifecycle/uplift-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uplift-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/errors/uplift-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uplift-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uplift-ai/conformance/uplift-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uplift-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uplift-ai/llms/uplift-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uplift-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/uplift-ai/a2a/uplift-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/uplift-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/uplift-ai/well-known/uplift-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uplift-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/uplift-ai/hosts/uplift-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uplift-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/uplift-ai/integrations/uplift-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uplift-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uplift-ai/vendors/uplift-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uplift-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/uplift-ai/packages/uplift-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/uplift-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/uplift-ai/packages/uplift-ai-packages.yml
  title: ''
  type: Packages
  url: packages/uplift-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://upliftai.org/app/calling/webhooks
- group: auth
  href: https://artifacts.apis.io/uplift-ai/authentication/uplift-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uplift-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uplift-ai/security/uplift-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uplift-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upliftai.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://upliftai.org/app/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upliftai.org
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.upliftai.org/voice-agents/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.upliftai.org/voice-agents/concepts/pricing
- group: start
  title: ''
  type: SignUp
  url: https://upliftai.org
- group: start
  title: ''
  type: Login
  url: https://upliftai.org/app/studio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uplift-initiative
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upliftai.org/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upliftai.org/legal/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://upliftai.org/app/team
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://upliftai.org/legal/privacy-policy
created: '2026-12-24'
description: Uplift AI is a Pakistan-focused voice AI company offering natural Urdu text-to-speech and an AI calling platform. Developers use its Text to Speech API (synchronous, HTTP streaming, asynchronous and WebSocket synthesis, phrase replacement configs and beta speech-to-text) and its Voice Agents API to build, refine, simulate and publish realtime voice assistants, place outbound and receive inbound phone calls, run batch calling campaigns against contact lists and Google Sheets, read session transcripts and receive signed call webhooks.
image: https://upliftai.org/og.png
json_schemas:
- name: AssistantBuildRecord
  property_count: 13
  slug: uplift-ai-assistant-build-record
- name: Campaign
  property_count: 18
  slug: uplift-ai-campaign
- name: CampaignStats
  property_count: 25
  slug: uplift-ai-campaign-stats
- name: CreateConnectionRequest
  property_count: 0
  slug: uplift-ai-create-connection-request
- name: PhraseReplacementConfigResponse
  property_count: 2
  slug: uplift-ai-phrase-replacement-config-response
- name: SessionDetail
  property_count: 36
  slug: uplift-ai-session-detail
- name: SessionRecord
  property_count: 35
  slug: uplift-ai-session-record
- name: TextToSpeechAsyncRequest
  property_count: 4
  slug: uplift-ai-text-to-speech-async-request
- name: TextToSpeechAsyncResponse
  property_count: 2
  slug: uplift-ai-text-to-speech-async-response
- name: TextToSpeechRequest
  property_count: 4
  slug: uplift-ai-text-to-speech-request
- name: TextToSpeechStreamAsyncRequest
  property_count: 4
  slug: uplift-ai-text-to-speech-stream-async-request
- name: TextToSpeechStreamRequest
  property_count: 4
  slug: uplift-ai-text-to-speech-stream-request
jsonld:
- class_count: 112
  name: Uplift Ai Context
  property_count: 250
  slug: uplift-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server for the Uplift AI documentation (hosted by the Mintlify docs platform, advertised by a server card on docs.upliftai.org). It searches and reads the docs; it does not call the Text to
  name: Uplift AI API Docs Docs MCP
  slug: uplift-ai-api-docs-docs-mcp
modified: '2026-12-24'
name: Uplift AI
nav: Providers
network: true
overview: 'Uplift AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assistants API, Authoring an assistant API, Campaign outcomes API, and 8 more. Tagged areas include Company, Text-to-Speech, Voice AI, AI Calling, and Urdu.


  The Uplift AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Uplift AI''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Uplift AI Plans Pricing
  plan_count: 5
  slug: uplift-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: Uplift AI Rate Limits
  slug: uplift-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Uplift AI API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 8
    warn: 11
  slug: uplift-ai-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 17.9
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.25
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.8
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Uplift AI Authentication
  slug: uplift-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Uplift AI Domain Security
  slug: uplift-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: uplift-ai-campaign-outcomes-report
  slug: uplift-ai-campaign-outcomes-report
  url: https://artifacts.apis.io/uplift-ai/skills/uplift-ai-campaign-outcomes-report.md
- name: uplift-ai-check-connection-health
  slug: uplift-ai-check-connection-health
  url: https://artifacts.apis.io/uplift-ai/skills/uplift-ai-check-connection-health.md
- name: uplift-ai-create-and-launch-campaign
  slug: uplift-ai-create-and-launch-campaign
  url: https://artifacts.apis.io/uplift-ai/skills/uplift-ai-create-and-launch-campaign.md
- name: uplift-ai-retrieve-session-details
  slug: uplift-ai-retrieve-session-details
  url: https://artifacts.apis.io/uplift-ai/skills/uplift-ai-retrieve-session-details.md
slug: uplift-ai
tags:
- Company
- Text-to-Speech
- Voice AI
- AI Calling
- Urdu
- Speech-to-Text
- Voice Agents
- Pakistan
website: https://upliftai.org/
---
