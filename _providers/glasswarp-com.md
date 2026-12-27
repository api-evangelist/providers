---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: glasswarp-com Agentic Access
  operation_count: 21
  slug: glasswarp-com-agentic-access
  summary_line: 21 operations · 9 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Agent API from glasswarp-com — 1 operation(s) for agent.
  name: glasswarp-com Agent API
  phrasing_intents:
  - id: getAgentLatest
    intent: Get the latest host agent release
    question: What is the newest host agent release for auto-update?
  phrasing_ops: 1
  slug: glasswarp-com-agent-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The API Keys API from glasswarp-com — 2 operation(s) for api keys.
  name: glasswarp-com API Keys API
  phrasing_intents:
  - id: listKeys
    intent: List my API keys
    question: Which API keys have I created for the Glasswarp API?
  - id: createKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: revokeKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer trust?
  phrasing_ops: 3
  slug: glasswarp-com-api-keys-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Apps API from glasswarp-com — 2 operation(s) for apps.
  name: glasswarp-com Apps API
  phrasing_intents:
  - id: launchApp
    intent: Launch an application on the rig
    question: How do I open notepad on a remote rig?
  - id: killApp
    intent: Kill apps launched on the rig
    question: How do I close an app I started on a rig?
  phrasing_ops: 2
  slug: glasswarp-com-apps-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Grounding API from glasswarp-com — 2 operation(s) for grounding.
  name: glasswarp-com Grounding API
  phrasing_intents:
  - id: observeSession
    intent: Observe a session's screen and click targets
    question: How do I capture the current screen and click targets of a session in one round trip?
  - id: listTargets
    intent: List click targets in a session
    question: What click targets are available in the focused window of a session?
  phrasing_ops: 2
  slug: glasswarp-com-grounding-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Input API from glasswarp-com — 1 operation(s) for input.
  name: glasswarp-com Input API
  phrasing_intents:
  - id: sendInput
    intent: Send mouse and keyboard events to a remote session
    question: How do I move the mouse and type on a remote computer over the API?
  phrasing_ops: 1
  slug: glasswarp-com-input-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Rigs API from glasswarp-com — 2 operation(s) for rigs.
  name: glasswarp-com Rigs API
  phrasing_intents:
  - id: listRigs
    intent: List my rigs with online status
    question: Which rigs on my account are online right now?
  - id: getRig
    intent: Get a rig's details and capabilities
    question: What capabilities does a specific rig have?
  phrasing_ops: 2
  slug: glasswarp-com-rigs-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Screenshots API from glasswarp-com — 3 operation(s) for screenshots.
  name: glasswarp-com Screenshots API
  phrasing_intents:
  - id: takeScreenshot
    intent: Take a screenshot of a remote session
    question: How do I capture the desktop of a remote rig?
  - id: getDirtyRects
    intent: Get dirty rectangles for a session
    question: Which screen regions changed since my last poll?
  - id: observeSession
    intent: Observe a session in one round trip
    question: Can I get the frame, changes and click targets in a single round trip?
  phrasing_ops: 3
  slug: glasswarp-com-screenshots-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Sessions API from glasswarp-com — 2 operation(s) for sessions.
  name: glasswarp-com Sessions API
  phrasing_intents:
  - id: createSession
    intent: Start a desktop session on a rig
    question: How do I start a remote desktop session on a rig?
  - id: listSessions
    intent: List active desktop sessions
    question: Which desktop sessions are active right now?
  - id: getSession
    intent: Get a session's status and duration
    question: How long has a session been running and how many actions has it had?
  - id: endSession
    intent: End a desktop session
    question: How do I end a remote desktop session?
  phrasing_ops: 4
  slug: glasswarp-com-sessions-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Streaming API from glasswarp-com — 1 operation(s) for streaming.
  name: glasswarp-com Streaming API
  phrasing_intents:
  - id: getStreamConnection
    intent: Get a live desktop stream connection
    question: How do I get a WebRTC connect URL for a live 60fps remote desktop stream?
  phrasing_ops: 1
  slug: glasswarp-com-streaming-api
- baseURL: https://signal.glasswarp.com
  baseurl_source: declared
  description: The Webhooks API from glasswarp-com — 2 operation(s) for webhooks.
  name: glasswarp-com Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List session webhooks
    question: Which HTTPS endpoints receive session started and ended events?
  - id: createWebhook
    intent: Register a session webhook endpoint
    question: How do I get session started and ended events pushed to my server?
  - id: deleteWebhook
    intent: Delete a session webhook
    question: How do I stop session events being delivered to a webhook?
  phrasing_ops: 3
  slug: glasswarp-com-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Glasswarp Com Webhooks
  slug: glasswarp-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/glasswarp-com/capabilities/glasswarp-com-capability-edges.yml
  title: glasswarp-com Business Capability Map
  type: CapabilityMap
  url: capabilities/glasswarp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/glasswarp-com/agentic-access/glasswarp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glasswarp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/glasswarp-com/plans/glasswarp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glasswarp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/glasswarp-com/rules/glasswarp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/glasswarp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/glasswarp-com/json-ld/glasswarp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glasswarp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/glasswarp-com/vocabulary/glasswarp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glasswarp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/glasswarp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/glasswarp-com/asyncapi/glasswarp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/glasswarp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/glasswarp-com/data-model/glasswarp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glasswarp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/glasswarp-com/authentication/glasswarp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glasswarp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/glasswarp-com/errors/glasswarp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glasswarp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glasswarp-com/conformance/glasswarp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glasswarp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glasswarp-com/llms/glasswarp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glasswarp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/glasswarp-com/a2a/glasswarp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/glasswarp-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/glasswarp-com/well-known/glasswarp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glasswarp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/glasswarp-com/hosts/glasswarp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glasswarp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/glasswarp-com/vendors/glasswarp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glasswarp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/glasswarp-com/packages/glasswarp-com-packages.yml
  title: ''
  type: SDKs
  url: packages/glasswarp-com-packages.yml
- group: build
  href: https://artifacts.apis.io/glasswarp-com/packages/glasswarp-com-packages.yml
  title: ''
  type: Packages
  url: packages/glasswarp-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glasswarp.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.glasswarp.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glasswarp.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glasswarp
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.glasswarp.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.glasswarp.com/api-reference/overview
- group: auth
  href: https://artifacts.apis.io/glasswarp-com/security/glasswarp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glasswarp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glasswarp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.glasswarp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glasswarp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.glasswarp.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.glasswarp.com/faq
- group: commercial
  href: https://artifacts.apis.io/glasswarp-com/terms/glasswarp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glasswarp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glasswarp-com/privacy/glasswarp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glasswarp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glasswarp-com/eligibility/glasswarp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glasswarp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glasswarp-com/ai-preferences/glasswarp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glasswarp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glasswarp-com/data-license/glasswarp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glasswarp-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.glasswarp.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.glasswarp.com/.well-known/skills/index.json
created: '2026-10-30'
description: Glasswarp provides a Computer Use API that enables developers to programmatically control a real Windows PC. It supports pairing a physical machine, then driving it via Python, MCP, or other tools, allowing AI models or automation workflows to interact with desktop applications that cannot be run in a sandbox. The service offers free, tiered paid plans, targeting RPA freelancers, n8n canvas users, small shops, and vertical AI solutions that need access to licensed Windows software. Users can install the glasswarp Python package, create sessions, observe UI elements, and perform actions like clicks, enabling end‑to‑end automation of Windows‑only workloads.
finops:
- has_sources: true
  method: derived
  name: glasswarp-com Finops
  primary_unit: subscription
  service_category: ''
  slug: glasswarp-com-finops
  template: false
image: https://www.glasswarp.com/glasswarp-icon-512.png
json_schemas:
- name: ApiKey
  property_count: 7
  slug: glasswarp-com-api-key
- name: ApiWebhook
  property_count: 8
  slug: glasswarp-com-api-webhook
- name: GroundingTarget
  property_count: 11
  slug: glasswarp-com-grounding-target
- name: InputEvent
  property_count: 9
  slug: glasswarp-com-input-event
- name: ObserveResult
  property_count: 13
  slug: glasswarp-com-observe-result
- name: Rig
  property_count: 6
  slug: glasswarp-com-rig
- name: Session
  property_count: 8
  slug: glasswarp-com-session
jsonld:
- class_count: 9
  name: Glasswarp Com Context
  property_count: 56
  slug: glasswarp-com-context
layout: provider
modified: '2026-10-30'
name: glasswarp-com
nav: Providers
network: true
overview: 'glasswarp-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agent API, API Keys API, Apps API, and 7 more. Tagged areas include Company, Automation, Windows, and RPA.


  The glasswarp-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  glasswarp-com''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, signup flow, support, and 31 more developer resources.'
plans:
- name: glasswarp-com Plans Pricing
  plan_count: 4
  slug: glasswarp-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: glasswarp-com API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 9
  slug: glasswarp-com-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.31
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 52.9
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/glasswarp-com/glasswarp-com-2026-11-03T132841.png
security:
- kind: authentication
  name: glasswarp-com Authentication
  slug: glasswarp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: glasswarp-com Domain Security
  slug: glasswarp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: glasswarp-com-manage-session
  slug: glasswarp-com-manage-session
  url: https://artifacts.apis.io/glasswarp-com/skills/glasswarp-com-manage-session.md
- name: glasswarp-com-manage-webhooks
  slug: glasswarp-com-manage-webhooks
  url: https://artifacts.apis.io/glasswarp-com/skills/glasswarp-com-manage-webhooks.md
- name: glasswarp-com-rotate-api-key
  slug: glasswarp-com-rotate-api-key
  url: https://artifacts.apis.io/glasswarp-com/skills/glasswarp-com-rotate-api-key.md
slug: glasswarp-com
tags:
- Company
- Automation
- Windows
- RPA
website: https://glasswarp.com/
---
