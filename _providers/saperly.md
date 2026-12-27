---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 3
  name: Saperly Agentic Access
  operation_count: 48
  slug: saperly-agentic-access
  summary_line: 48 operations · 24 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Manage the scoped `sk_` API keys agents use to call Saperly. Each key carries a set of scopes, an optional number allow-list, and an optional spend cap; revoke a key when it is no longer needed.
  name: Saperly API Token Registry API
  phrasing_intents:
  - id: api-token-registry.create
    intent: Create a scoped API token
    question: How do I create an API token scoped to certain numbers?
  - id: api-token-registry.revoke
    intent: Revoke an API token
    question: How do I revoke an API token I issued?
  phrasing_ops: 2
  slug: saperly-api-token-registry-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Ask the built-in workspace assistant a natural-language question and get a text answer back. Backed by an in-network model; availability depends on the operator configuration.
  name: Saperly Assistant API
  phrasing_intents:
  - id: assistant.answer
    intent: Ask the workspace assistant a question
    question: Can my agent answer a question about our workspace?
  phrasing_ops: 1
  slug: saperly-assistant-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Connections — the handler bound to a phone number that answers and talks. Hosted lines run an in-network voice assistant (pick the model, voice, language, and MCP tools); manual lines forward turns to
  name: Saperly Connections API
  phrasing_intents:
  - id: connections.list
    intent: List connections in the workspace
    question: Which connections are set up in my Saperly workspace?
  - id: connections.create
    intent: Create a connection
    question: How do I provision a new connection with a backend and instructions?
  - id: connections.get
    intent: Get a connection
    question: What backend and language is a specific connection configured with?
  - id: connections.update
    intent: Update a connection
    question: How do I change the language or instructions on an existing connection?
  - id: connections.delete
    intent: Delete a connection
    question: How do I remove a connection I no longer need?
  phrasing_ops: 5
  slug: saperly-connections-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Track opt-in consent for contacts on your numbers. Record, revoke, list, and check the consent that backs your outbound messaging compliance. (Inbound STOP/START opt-out is handled automatically by th
  name: Saperly Consent API
  phrasing_intents:
  - id: consent.list
    intent: List consent records
    question: Which data consent records exist in my workspace?
  - id: consent.record
    intent: Record contact consent
    question: How do I record that a contact consented to messages?
  - id: consent.revoke
    intent: Revoke a contact's consent
    question: How do I revoke a contact's consent to be messaged?
  - id: consent.check
    intent: Check whether a contact has consent
    question: Does a contact still have active consent?
  phrasing_ops: 4
  slug: saperly-consent-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: The customVoices API from Saperly — 2 operation(s) for customvoices.
  name: Saperly Custom Voices API
  phrasing_intents:
  - id: customVoices.list
    intent: List my custom voices
    question: Which custom voices have I uploaded?
  - id: customVoices.create
    intent: Upload a custom voice sample
    question: How do I upload a custom voice for my agent?
  - id: customVoices.get
    intent: Get a custom voice
    question: Is my custom voice ready to use yet?
  - id: customVoices.delete
    intent: Delete a custom voice
    question: How do I delete a custom voice I no longer need?
  phrasing_ops: 4
  slug: saperly-customvoices-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Service liveness. A lightweight, unauthenticated probe for uptime checks and load balancers.
  name: Saperly Health API
  phrasing_intents:
  - id: health.check
    intent: Check the service is alive
    question: Is the Saperly service up and running?
  phrasing_ops: 1
  slug: saperly-health-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: 'Provision and manage scoped `sk_` API keys for the workspace. The workspace is always read from the calling key, never from client input. A key holding the `keys:admin` scope can mint child keys (and '
  name: Saperly Keys API
  phrasing_intents:
  - id: keys.list
    intent: List the workspace's API keys
    question: Which API keys does my workspace currently have?
  - id: keys.mint
    intent: Mint a scoped API key
    question: How do I create a scoped API key with limited access?
  - id: keys.revoke
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  phrasing_ops: 3
  slug: saperly-keys-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: 'Discover the spoken languages a connection can use (its `language` field). The list is derived from the voice catalogue — every language here has at least one voice that speaks it (see `GET /voices`) '
  name: Saperly Languages API
  phrasing_intents:
  - id: languages.list
    intent: List supported spoken languages
    question: Which spoken languages does Saperly support?
  phrasing_ops: 1
  slug: saperly-languages-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Send and list SMS messages on your numbers. Outbound sends are billed per segment and pass through opt-out (STOP) and spend-limit enforcement before reaching the carrier; inbound messages are recorded
  name: Saperly Messaging API
  phrasing_intents:
  - id: messaging.send
    intent: Send an SMS
    question: How do I send a text message from my Saperly number?
  - id: messaging.list
    intent: List SMS messages
    question: How do I see the text messages sent to or from a number?
  phrasing_ops: 2
  slug: saperly-messaging-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: 'Phone numbers — provision, list, release, and configure the lines in your workspace. Bind a connection to a number to make it answer calls and messages, set a per-number webhook, and override the SMS '
  name: Saperly Numbers API
  phrasing_intents:
  - id: numbers.list
    intent: List phone numbers in the workspace
    question: Which phone numbers are provisioned in my workspace?
  - id: numbers.provision
    intent: Provision a phone number
    question: How do I get a new phone number in a specific area code?
  - id: numbers.get
    intent: Get a phone number
    question: What are the details of one phone number?
  - id: numbers.release
    intent: Release a phone number
    question: How do I free up a phone number I no longer need?
  - id: numbers.assignConnection
    intent: Bind a connection to a number
    question: How do I route calls and messages on a number to a connection?
  - id: numbers.setWebhook
    intent: Set a number's manual-mode brain URL
    question: How do I set a per-number fallback brain URL for manual-mode conversations?
  - id: numbers.setSmsSenderId
    intent: Set a number's SMS sender ID
    question: How do I make a number send SMS from an alphanumeric sender ID?
  - id: numbers.setCallerIdName
    intent: Set a number's outbound caller ID name
    question: How do I show a name instead of the number on outgoing calls?
  phrasing_ops: 8
  slug: saperly-numbers-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Pricing — get a live quote for what a phone number will cost before you provision it. Returns the customer-facing monthly and upfront prices for a given country and number type, so you can confirm the
  name: Saperly Pricing API
  phrasing_intents:
  - id: pricing.quote
    intent: Quote the price of a phone number
    question: How much would a local phone number cost in a given country?
  phrasing_ops: 1
  slug: saperly-pricing-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Read metered usage for the workspace — call and message counts, total call cost and duration, and the current prepaid balance. Aggregated over an optional time window; the balance is point-in-time.
  name: Saperly Usage API
  phrasing_intents:
  - id: usage.summary
    intent: Get a usage summary
    question: How much has my workspace used of each Saperly product?
  phrasing_ops: 1
  slug: saperly-usage-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Place and control outbound calls and fetch call records. Audio always stays in-network — there is no live media-control surface here by design. Funds are reserved on start and settled from the carrier
  name: Saperly Voice API
  phrasing_intents:
  - id: voice.place
    intent: Place an outbound call
    question: How do I dial a number from my Saperly number?
  - id: voice.list
    intent: List outbound calls
    question: Which outbound calls have I placed?
  - id: voice.end
    intent: End a live call
    question: How do I hang up a call that's still ringing or in progress?
  - id: voice.transfer
    intent: Blind transfer a live call
    question: How do I transfer a live call to another number without speaking to the recipient?
  - id: voice.get
    intent: Get a call
    question: What are the details of a specific call?
  - id: voice.recording
    intent: Get a call recording
    question: Where do I download the audio recording of a call?
  - id: voice.transcript
    intent: Get a call transcript
    question: What did the caller and recipient say during a call?
  phrasing_ops: 7
  slug: saperly-voice-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Discover the in-network text-to-speech voices a hosted connection can speak with. Each voice carries its language, so this endpoint also doubles as the catalogue of supported spoken languages (use a v
  name: Saperly Voices API
  phrasing_intents:
  - id: voices.list
    intent: List available voices
    question: Which text-to-speech voices are available?
  phrasing_ops: 1
  slug: saperly-voices-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Workspace administration — read the members, API tokens, webhook endpoints, and audit log for a workspace. Dashboard/management routes keyed by the workspace slug in the path.
  name: Saperly Workspace API
  phrasing_intents:
  - id: workspace.members
    intent: List the members of a workspace
    question: Who are the members of my workspace?
  - id: workspace.api-tokens
    intent: List the API tokens of a workspace
    question: Which API tokens exist in my workspace?
  - id: workspace.webhooks
    intent: List the webhook endpoints of a workspace
    question: What webhook endpoints are registered in my workspace?
  - id: workspace.create-webhook
    intent: Create a webhook endpoint
    question: How do I register a new webhook endpoint that posts to my URL?
  - id: workspace.webhook-deliveries
    intent: List a webhook's delivery attempts
    question: Did my webhook endpoint receive recent deliveries?
  - id: workspace.audit-events
    intent: List the audit events of a workspace
    question: Who changed what in my workspace recently?
  phrasing_ops: 6
  slug: saperly-workspace-api
- baseURL: https://api.saperly.com
  baseurl_source: declared
  description: Invite teammates to a workspace by email address.
  name: Saperly Workspace Invitations API
  phrasing_intents:
  - id: workspace-invitations.send
    intent: Invite a member to a workspace
    question: How do I invite a teammate to my workspace by email?
  phrasing_ops: 1
  slug: saperly-workspace-invitations-api
artifact_total: 32
asyncapis:
- description: ''
  name: Saperly Webhooks
  slug: saperly-webhooks
common:
- group: other
  href: https://artifacts.apis.io/saperly/capabilities/saperly-capability-edges.yml
  title: Saperly Business Capability Map
  type: CapabilityMap
  url: capabilities/saperly-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/saperly/rate-limits/saperly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saperly-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.saperly.com</code
- group: agent
  href: https://artifacts.apis.io/saperly/agentic-access/saperly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saperly-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/saperly/plans/saperly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saperly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saperly/rules/saperly-rules.yml
  title: ''
  type: Spectral
  url: rules/saperly-rules.yml
- group: design
  href: https://artifacts.apis.io/saperly/json-ld/saperly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saperly-context.jsonld
- group: design
  href: https://artifacts.apis.io/saperly/vocabulary/saperly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saperly-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saperly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saperly/asyncapi/saperly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/saperly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/saperly/data-model/saperly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saperly-data-model.yml
- group: design
  href: https://artifacts.apis.io/saperly/conventions/saperly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/saperly-conventions.yml
- group: design
  href: https://artifacts.apis.io/saperly/conventions/saperly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saperly-conventions.yml
- group: auth
  href: https://artifacts.apis.io/saperly/authentication/saperly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saperly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/saperly/scopes/saperly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/saperly-scopes.yml
- group: design
  href: https://artifacts.apis.io/saperly/lifecycle/saperly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/saperly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/saperly/errors/saperly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saperly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saperly/conformance/saperly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saperly-conformance.yml
- group: other
  href: https://artifacts.apis.io/saperly/overlays/saperly-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/saperly-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/saperly/llms/saperly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saperly-llms.txt
- group: build
  href: https://artifacts.apis.io/saperly/mcp/saperly-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/saperly-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/saperly/mcp/saperly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saperly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/saperly/well-known/saperly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saperly-well-known.yml
- group: other
  href: https://artifacts.apis.io/saperly/hosts/saperly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saperly-hosts.yml
- group: other
  href: https://artifacts.apis.io/saperly/vendors/saperly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saperly-vendors.yml
- group: build
  href: https://artifacts.apis.io/saperly/packages/saperly-packages.yml
  title: ''
  type: SDKs
  url: packages/saperly-packages.yml
- group: build
  href: https://artifacts.apis.io/saperly/packages/saperly-packages.yml
  title: ''
  type: Packages
  url: packages/saperly-packages.yml
- group: company
  title: ''
  type: Website
  url: https://saperly.com
- group: docs
  title: ''
  type: Documentation
  url: https://saperly.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://saperly.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://saperly.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://saperly.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Saperly
- group: start
  title: ''
  type: SignUp
  url: https://saperly.com/sign-in
- group: start
  title: ''
  type: Login
  url: https://saperly.com/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://saperly.com/#pricing
- group: auth
  title: ''
  type: Security
  url: https://saperly.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saperly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saperly.com/privacy
- group: auth
  href: https://artifacts.apis.io/saperly/security/saperly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saperly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saperly/security/saperly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saperly-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/saperly/terms/saperly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saperly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/saperly/privacy/saperly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/saperly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/saperly/eligibility/saperly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saperly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/saperly/ai-preferences/saperly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/saperly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/saperly/data-license/saperly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/saperly-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/saperly/saperly-mcp
created: '2026-10-07'
description: 'Saperly is the phone carrier for AI agents: one API call gives an agent a real phone number with inbound and outbound voice and SMS, routing to a hosted in-network voice agent or to your own runtime (manual mode), and TCPA compliance enforced in the carrier layer — AI disclosure, consent records, 10DLC brand/campaign registration and an append-only audit trail. The v2 REST API at api.saperly.com (48 operations, OpenAPI 3.2) covers numbers, connections, messaging, voice, voices, consent, pricing quotes, usage and ceiling-bounded scoped API keys; a remote MCP server at api.saperly.com/mcp (Streamable HTTP, OAuth 2.1 or sap_sk_ bearer) exposes the same surface as tools, with official Node and Python SDKs, signed webhooks and prepaid usage-based pricing.'
finops:
- has_sources: true
  method: derived
  name: Saperly Finops
  primary_unit: ''
  service_category: ''
  slug: saperly-finops
  template: true
image: https://saperly.com/saperly-flower-hero.jpg
jsonld:
- class_count: 32
  name: Saperly Context
  property_count: 30
  slug: saperly-context
layout: provider
mcp_servers:
- description: Saperly operates a remote MCP server at https://api.saperly.com/mcp (Streamable HTTP, JSON-RPC 2.0) authenticated with a scoped sap_sk_ bearer key or an MCP OAuth 2.1 access token issued by https://sa
  name: Saperly MCP Server
  slug: saperly-mcp-yml
modified: '2026-10-07'
name: Saperly
nav: Providers
network: true
overview: 'Saperly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including API Token Registry API, Assistant API, Connections API, and 13 more. Tagged areas include Telephony, Voice, SMS, Phone Numbers, and AI Agents.


  The Saperly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Saperly''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, and 40 more developer resources.'
plans:
- name: Saperly Plans Pricing
  plan_count: 2
  slug: saperly-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Saperly Rate Limits
  slug: saperly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Saperly API Rules
  rule_count: 15
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 4
  slug: saperly-rules
scopes:
- name: Saperly Scopes
  scope_count: 7
  slug: saperly-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 20.4
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.76
  coverage:
    artifact_dirs: 42
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 64.6
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saperly/saperly-2026-10-11T125628.png
security:
- kind: authentication
  name: Saperly Authentication
  slug: saperly-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Saperly Domain Security
  slug: saperly-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Saperly Vulnerability Disclosure
  slug: saperly-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: mint-scoped-child-keys
  slug: saperly-mint-scoped-child-keys
  url: https://artifacts.apis.io/saperly/skills/saperly-mint-scoped-child-keys.md
- name: place-and-control-a-call
  slug: saperly-place-and-control-a-call
  url: https://artifacts.apis.io/saperly/skills/saperly-place-and-control-a-call.md
- name: provision-number-and-attach-connection
  slug: saperly-provision-number-and-attach-connection
  url: https://artifacts.apis.io/saperly/skills/saperly-provision-number-and-attach-connection.md
- name: send-sms-with-consent
  slug: saperly-send-sms-with-consent
  url: https://artifacts.apis.io/saperly/skills/saperly-send-sms-with-consent.md
slug: saperly
tags:
- Telephony
- Voice
- SMS
- Phone Numbers
- AI Agents
- Consent
- Compliance
- MCP
- Messaging
- Communications
website: https://saperly.com
---
