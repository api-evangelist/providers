---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Gridspace Agentic Access
  operation_count: 3
  slug: gridspace-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.goguava.ai/v1
  baseurl_source: declared
  description: Retrieve, inspect, and delete conversation data for completed calls.
  name: Gridspace Conversations API
  phrasing_intents:
  - id: api_delete_conversation_v1_conversations__call_id__delete
    intent: Delete a conversation and its recordings
    question: Can I delete a conversation along with its transcript and recordings?
  phrasing_ops: 1
  slug: gridspace-conversations-api
- baseURL: https://api.goguava.ai/v1
  baseurl_source: declared
  description: The Check Deprecation API from Gridspace — 1 operation(s) for check deprecation.
  name: Gridspace Check Deprecation API
  phrasing_intents:
  - id: check_component_deprecation_v1_check_deprecation_post
    intent: Check whether a component version is deprecated
    question: Is this version of a component still supported?
  phrasing_ops: 1
  slug: gridspace-check-deprecation-api
- baseURL: https://api.goguava.ai/v1
  baseurl_source: declared
  description: The SMS API from Gridspace — 1 operation(s) for sms.
  name: Gridspace SMS API
  phrasing_intents:
  - id: send_sms_v1_send_sms_post
    intent: Send an SMS from an organization number
    question: How do I send an SMS from one of my organization's phone numbers?
  phrasing_ops: 1
  slug: gridspace-sms-api
arazzos:
- description: List recent conversations, then fetch one call's details, transcript, and recording.
  name: Pull a call's full record
  slug: gridspace-pull-call-record
- description: Send an SMS from a Guava number, then poll the inbox for the recipient's reply.
  name: Send an SMS and poll for the reply
  slug: gridspace-send-and-poll-sms
artifact_total: 20
collections:
- collection_type: postman
  name: Guava Voice Agent REST Conversations API
  slug: postman-gridspace-conversations-api
- collection_type: postman
  name: Guava Voice Agent REST Conversations Messages API
  slug: postman-gridspace-messages-api
- collection_type: postman
  name: Guava Voice Agent REST Conversations SDK API
  slug: postman-gridspace-sdk-api
- collection_type: open
  name: Guava Voice Agent REST Conversations API
  slug: open-gridspace-conversations-api
- collection_type: open
  name: Guava Voice Agent REST Conversations Messages API
  slug: open-gridspace-messages-api
- collection_type: open
  name: Guava Voice Agent REST Conversations SDK API
  slug: open-gridspace-sdk-api
common:
- group: other
  href: https://artifacts.apis.io/gridspace/capabilities/gridspace-capability-edges.yml
  title: Gridspace Business Capability Map
  type: CapabilityMap
  url: capabilities/gridspace-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gridspace/overview
- group: company
  title: ''
  type: Website
  url: https://goguava.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://goguava.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://goguava.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://goguava.ai/docs/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://goguava.ai/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.goguava.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://goguava.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goguava.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goguava.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://goguava.ai/blog
- group: operate
  title: ''
  type: Support
  url: mailto:hi@goguava.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goguava-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goguava.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://goguava.ai/docs/release-notes
- group: auth
  href: https://artifacts.apis.io/gridspace/authentication/gridspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gridspace-authentication.yml
- group: build
  href: https://artifacts.apis.io/gridspace/packages/gridspace-packages.yml
  title: ''
  type: Packages
  url: packages/gridspace-packages.yml
- group: build
  href: https://artifacts.apis.io/gridspace/packages/gridspace-packages.yml
  title: ''
  type: SDKs
  url: packages/gridspace-packages.yml
- group: build
  href: https://artifacts.apis.io/gridspace/cli/gridspace-cli.yml
  title: ''
  type: CLI
  url: cli/gridspace-cli.yml
- group: design
  href: https://artifacts.apis.io/gridspace/conventions/gridspace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gridspace-conventions.yml
- group: design
  href: https://artifacts.apis.io/gridspace/errors/gridspace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gridspace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gridspace/data-model/gridspace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gridspace-data-model.yml
- group: design
  href: https://artifacts.apis.io/gridspace/lifecycle/gridspace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gridspace-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gridspace/lifecycle/gridspace-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gridspace-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gridspace/changelog/gridspace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gridspace-changelog.yml
- group: design
  href: https://artifacts.apis.io/gridspace/conformance/gridspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridspace-conformance.yml
- group: auth
  href: https://artifacts.apis.io/gridspace/conformance/gridspace-conformance.yml
  title: ''
  type: Compliance
  url: conformance/gridspace-conformance.yml
- group: design
  href: https://artifacts.apis.io/gridspace/components/gridspace-components.yml
  title: ''
  type: Components
  url: components/gridspace-components.yml
- group: start
  href: https://artifacts.apis.io/gridspace/sandbox/gridspace-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gridspace-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/gridspace/mcp/gridspace-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gridspace-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gridspace/llms/gridspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridspace-llms.txt
- group: other
  href: https://artifacts.apis.io/gridspace/overlays/gridspace-guava-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gridspace-guava-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gridspace/agentic-access/gridspace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gridspace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gridspace/security/gridspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridspace-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gridspace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/gridspace/plans/gridspace-plans.yml
  title: ''
  type: Plans
  url: plans/gridspace-plans.yml
created: '2026-07-17'
description: Gridspace is a voice AI company (founded 2013) that now operates as Guava (goguava.ai) — a voice agent platform built for regulated industries such as healthcare, banking, insurance, BPOs, and government. Guava provides an end-to-end conversational voice stack (ASR, LLM, TTS, plus compliance guardrails) exposed through Python, TypeScript, and Elixir SDKs, a "guava" CLI, a managed cloud deployment platform, and a REST API for managing conversations, transcripts, recordings, and SMS. It supports inbound and outbound calling over WebRTC and SIP, with SOC 2 Type II, HITRUST i1, and PCI DSS posture and built-in TCPA / A2P 10DLC / SHAKEN-STIR telephony compliance workflows. The legacy gridspace.com domain now redirects to goguava.ai.
finops:
- has_sources: true
  method: derived
  name: Gridspace Finops
  primary_unit: minutes
  service_category: ''
  slug: gridspace-finops
  template: false
image: https://goguava.ai/favicon.ico
layout: provider
modified: '2026-07-19'
name: Gridspace
nav: Providers
network: true
overview: 'Gridspace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Conversations API, Check Deprecation API, and SMS API. Tagged areas include Company, Voice AI, Conversational AI, Voice Agents, and Speech Recognition.


  The Gridspace catalog on APIs.io includes 1 Spectral governance ruleset.


  Gridspace''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 30 more developer resources.'
plans:
- name: Gridspace Plans
  plan_count: 5
  slug: gridspace-plans
- name: Gridspace Price Estimates
  plan_count: 0
  slug: gridspace-price-estimates
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Gridspace API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: gridspace-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.02
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 63.5
    developer_ergonomics: 82.0
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gridspace/gridspace-2026-07-25T220327.png
security:
- kind: authentication
  name: Gridspace Authentication
  slug: gridspace-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Gridspace Domain Security
  slug: gridspace-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: Pull a Guava call record
  slug: gridspace-pull-call-record
  url: https://artifacts.apis.io/gridspace/skills/gridspace-pull-call-record.md
- name: Send an SMS and read replies with Guava
  slug: gridspace-send-and-poll-sms
  url: https://artifacts.apis.io/gridspace/skills/gridspace-send-and-poll-sms.md
slug: gridspace
tags:
- Company
- Voice AI
- Conversational AI
- Voice Agents
- Speech Recognition
- Telephony
- SMS
- Contact Center
- Regulated Industries
- Healthcare
website: https://goguava.ai
---
