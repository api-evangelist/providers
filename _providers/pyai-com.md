---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 4
  name: PyAI Agentic Access
  operation_count: 220
  slug: pyai-com-agentic-access
  summary_line: 220 operations · 115 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Agent profiles used by the live Agents Beta console and available directly through the API. Store Omni session config (persona, greeting, voice, conversation knobs) and reference it by id instead of s
  name: PyAI Agents API
  slug: pyai-com-agents-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'Answering-machine detection: know who or what answered a call (human, voicemail, IVR, iPhone/Google screening, dead number), with the reason it decided. Twilio Media Streams drop-in over `wss …/v1/amd'
  name: PyAI AMD API
  slug: pyai-com-amd-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Signed provider webhooks that import completed calls into Hear, Recap, and offline Trace.
  name: PyAI Call Integrations API
  slug: pyai-com-call-integrations-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Auto-directed, expressive multi-line voiceover projects and asynchronous renders.
  name: PyAI Cast API
  slug: pyai-com-cast-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Enroll, list, and delete custom voices from a short reference clip
  name: PyAI Clone API
  slug: pyai-com-clone-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: The Console creations API from PyAI — 4 operation(s) for console creations.
  name: PyAI Console creations API
  slug: pyai-com-console-creations-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'Asynchronous dubbing: submit a recording, choose the languages, poll the job and download the output.'
  name: PyAI Dub API
  slug: pyai-com-dub-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'Introspect the calling key: org/project, env, granted scopes, and limits/credit posture. Use it to self-diagnose a 401/403/402.'
  name: PyAI Identity API
  slug: pyai-com-identity-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: The Integrations API from PyAI — 11 operation(s) for integrations.
  name: PyAI Integrations API
  slug: pyai-com-integrations-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Live speech translation between two human call participants.
  name: PyAI Interpretation API
  slug: pyai-com-interpretation-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'Hosted knowledge bases for Omni grounding: create a base, add documents (file upload, URL fetch, or pasted text), then bind it to agent profiles or set org-wide defaults. Bound bases are retrieved per'
  name: PyAI Knowledge Bases API
  slug: pyai-com-knowledge-bases-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: The MCP API from PyAI — 10 operation(s) for mcp.
  name: PyAI MCP API
  slug: pyai-com-mcp-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Model catalog
  name: PyAI Models API
  slug: pyai-com-models-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'The flagship: build an AI voice agent with one WebSocket (`GET /v1/omni`) and one `configure` frame, nothing to pre-create. This group also holds the optional browser-token mint and the post-call reco'
  name: PyAI Omni API
  slug: pyai-com-omni-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: The Recap API from PyAI — 5 operation(s) for recap.
  name: PyAI Recap API
  slug: pyai-com-recap-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'Zero-friction onboarding for coding agents: mint a free, instant, no-card sandbox key with no human steps.'
  name: PyAI Sandbox API
  slug: pyai-com-sandbox-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Speech-to-text (streaming + batch)
  name: PyAI Speech To Text (Hear) API
  slug: pyai-com-speech-to-text-hear-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'PyAI for Startups: $5k to $100k in non-cash promotional PyAI credit for early-stage teams building with speech, agents, translation, and compliance products. Public application endpoint; review and ac'
  name: PyAI Startup Program API
  slug: pyai-com-startup-program-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'Managed phone numbers: search, provision, route to an agent, and release. Call minutes bill on telephony.minutes ($0.01/min).'
  name: PyAI Telephony API
  slug: pyai-com-telephony-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Text-to-speech, stock voices, and prompt-to-voice design
  name: PyAI Text To Speech (Speak) API
  slug: pyai-com-text-to-speech-speak-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'Compliance & guardrails: per-agent config, rule packs, and the exposure / violations / interaction-evidence read views'
  name: PyAI Trace API
  slug: pyai-com-trace-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: Async batch transcription
  name: PyAI Transcription Jobs API
  slug: pyai-com-transcription-jobs-api
- baseURL: https://api.pyai.com
  baseurl_source: declared
  description: 'WhatsApp Business Calling: register a WhatsApp Business number, enable calling, and let an Omni agent answer (and, with the user''s permission, place) WhatsApp voice calls. Requires the `telephony:mana'
  name: PyAI Whats App API
  slug: pyai-com-whats-app-api
artifact_total: 38
asyncapis:
- description: ''
  name: Pyai Com Webhooks
  slug: pyai-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pyai-com/capabilities/pyai-com-capability-edges.yml
  title: PyAI Business Capability Map
  type: CapabilityMap
  url: capabilities/pyai-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pyai-com/vendors/pyai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pyai-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/pyai-com/agentic-access/pyai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pyai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pyai-com/plans/pyai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pyai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/rules/pyai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pyai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/json-ld/pyai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pyai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pyai-com/vocabulary/pyai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pyai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pyai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/asyncapi/pyai-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pyai-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/data-model/pyai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pyai-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/pyai-com/cli/pyai-com-cli.yml
  title: ''
  type: CLI
  url: cli/pyai-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/pyai-com/changelog/pyai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pyai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/conventions/pyai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pyai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/conventions/pyai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pyai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pyai-com/authentication/pyai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pyai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/errors/pyai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pyai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pyai-com/conformance/pyai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pyai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pyai-com/llms/pyai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pyai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pyai-com/a2a/pyai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pyai-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pyai-com/mcp/pyai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pyai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pyai-com/well-known/pyai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pyai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pyai-com/hosts/pyai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pyai-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pyai.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pyai.com
- group: start
  title: ''
  type: Sandbox
  url: https://pyai.com/playground
- group: build
  title: ''
  type: SDKs
  url: https://pyai.com/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pyai.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pyai.com/media/conversation/agents-tour-narrated.mp4
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pyai.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://pyai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pyai.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pyai.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pyai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pyai.com/api-reference/omni/read-the-machine-readable-omni-frame-contract
- group: auth
  href: https://artifacts.apis.io/pyai-com/security/pyai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pyai.com/
created: '2026-11-22'
description: PyAI provides telephony‑native voice AI, offering speech‑to‑text, text‑to‑speech, and real‑time conversational agents via an OpenAI‑compatible API. Built by a small team, it serves startups, agencies, and enterprises with customizable voices, language support, and compliance tools. The platform includes products like Agents, Trace compliance, AMD API, Cast TTS, and Dub audio dubbing, plus SDKs, CLI, and MCP for integration. PyAI emphasizes security, audit trails, and live support, aiming to enable remarkable conversations across voice channels.
image: https://pyai.com/opengraph-image/conversation-20261023-clear?03736746c14b8485
json_schemas:
- name: AgentConfig
  property_count: 25
  slug: pyai-com-agent-config
- name: Agent
  property_count: 31
  slug: pyai-com-agent
- name: Identity
  property_count: 19
  slug: pyai-com-identity
- name: NumberComplianceCase
  property_count: 27
  slug: pyai-com-number-compliance-case
- name: StockVoice
  property_count: 25
  slug: pyai-com-stock-voice
- name: TelephonyCall
  property_count: 39
  slug: pyai-com-telephony-call
jsonld:
- class_count: 120
  name: Pyai Com Context
  property_count: 468
  slug: pyai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pyai.com.
  name: PyAI MCP Server
  slug: pyai-com-mcp-yml
modified: '2026-11-22'
name: PyAI
nav: Providers
network: true
overview: 'PyAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Agents API, AMD API, Call Integrations API, and 20 more. Tagged areas include Voice AI, Telephony, Conversational Agents, Speech-to-Text, and Text-to-Speech.


  The PyAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PyAI''s developer surface includes CLI, changelog, authentication, sandbox, engineering blog, pricing, getting-started guide, and 29 more developer resources.'
plans:
- name: PyAI Plans Pricing
  plan_count: 3
  slug: pyai-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: PyAI API Rules
  rule_count: 61
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 15
  slug: pyai-com-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 17.9
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.1
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 74.7
    developer_ergonomics: 66.9
    discoverability: 76.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: PyAI Authentication
  slug: pyai-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PyAI Domain Security
  slug: pyai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: pyai-com-mcp-auth-flow
  slug: pyai-com-mcp-auth-flow
  url: https://artifacts.apis.io/pyai-com/skills/pyai-com-mcp-auth-flow.md
slug: pyai-com
tags:
- Voice AI
- Telephony
- Conversational Agents
- Speech-to-Text
- Text-to-Speech
- Company
website: https://pyai.com/
---
