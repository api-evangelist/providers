---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Plivo Agentic Access
  operation_count: 6
  slug: plivo-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: The Plivo Subaccount API supports creating, updating, listing, activating, and deleting subaccounts under a parent Plivo account, enabling multi-tenant isolation of usage and billing.
  name: Plivo Subaccount API
  slug: plivo-subaccount-api
- description: The Plivo Application API manages voice applications — bundles of XML/answer/hangup/fallback URLs (and message URL bindings) used to control inbound and outbound call behavior.
  name: Plivo Application API
  slug: plivo-application-api
- description: The Plivo SIP Authentication API issues per-account credentials used by SIP endpoints to register against Plivo's SIP infrastructure.
  name: Plivo SIP Authentication API
  slug: plivo-sip-authentication-api
- description: The Plivo Voice Call API initiates outbound calls, retrieves details for live and historical calls, and supports active-call control (transfer, record, play, speak, hangup, DTMF send) on in-progress c
  name: Plivo Voice Call API
  slug: plivo-call-api
- description: The Plivo Conference API manages live conference rooms — listing, retrieving members, kicking, muting, deafening, recording, and playing media into a conference.
  name: Plivo Conference API
  slug: plivo-conference-api
- description: The Plivo Multiparty Call API supports building multi-participant calls programmatically — adding/removing participants, managing roles, recording, and barge/whisper supervisory actions.
  name: Plivo Multiparty Call API
  slug: plivo-multiparty-call-api
- description: The Plivo Recording API exposes call and conference recordings — listing, retrieving, downloading, and deleting recorded media.
  name: Plivo Recording API
  slug: plivo-recording-api
- description: The Plivo Endpoint API manages SIP/WebRTC endpoints (username/password/alias) used by softphones, browser SDKs, and devices to register and place/receive calls.
  name: Plivo Endpoint API
  slug: plivo-endpoint-api
- description: The Plivo Audio Stream API attaches a real-time WebSocket audio stream to a live call, enabling AI voice agents, real-time transcription, and analytics. Plivo opens a WSS connection to a customer-oper
  name: Plivo Audio Stream API
  slug: plivo-audio-stream-api
- description: The Plivo Verified Caller ID API allows trial accounts to verify outbound caller IDs for use as the From number in outbound calls.
  name: Plivo Verified Caller ID API
  slug: plivo-verified-caller-id-api
- description: The Plivo Media API uploads, lists, retrieves, and deletes media files used as MMS or WhatsApp attachments.
  name: Plivo Media API
  slug: plivo-media-api
- description: The Plivo Powerpack API creates and manages Powerpacks — pools of numbers that distribute outbound messaging traffic for higher throughput, sticky-sender behavior, and improved deliverability.
  name: Plivo Powerpack API
  slug: plivo-powerpack-api
- description: The Plivo 10DLC API registers brands and campaigns with The Campaign Registry for US application-to-person (A2P) SMS compliance.
  name: Plivo 10DLC Brand and Campaign API
  slug: plivo-10dlc-api
- description: The Plivo Toll-Free Verification API submits and tracks toll-free messaging verification cases required for sustained throughput on TFNs.
  name: Plivo Toll-Free Verification API
  slug: plivo-toll-free-verification-api
- description: The Plivo Numbers API searches the global number inventory, rents and releases phone numbers (long codes, toll-free, short codes, mobile numbers), and manages number application bindings.
  name: Plivo Numbers API
  slug: plivo-numbers-api
- description: The Plivo Pricing API retrieves current voice and messaging rates per ISO country code, supporting cost estimation and rate-card synchronization for downstream billing.
  name: Plivo Pricing API
  slug: plivo-pricing-api
- description: The Plivo Verify API delivers OTPs over SMS, voice, WhatsApp, or email and verifies user-supplied codes, supporting 2FA and identity-confirmation flows.
  name: Plivo Verify API
  slug: plivo-verify-api
- description: The Plivo Lookup API validates phone numbers and returns formatting, country, line type, carrier, and reachability metadata to feed cleansing, fraud-prevention, and routing decisions.
  name: Plivo Lookup API
  slug: plivo-lookup-api
- description: The Plivo Zentrunk SIP Trunking API manages termination and origination SIP trunks — outbound trunks (credentials, IP ACLs, dial prefixes) and origination/inbound trunks (URI, source IPs, recording).
  name: Plivo Zentrunk SIP Trunking API
  slug: plivo-zentrunk-sip-trunking-api
- description: The Plivo CNAM and Branded Calling API manages caller-name lookup and branded outbound caller-display configurations on outbound voice calls.
  name: Plivo CNAM Lookup and Branded Calling API
  slug: plivo-cnam-api
- baseURL: https://api.plivo.com/v1
  baseurl_source: spec
  description: The Plivo Account API exposes account-level details (auth ID, auth token, billing balance, address, account type, max-call configuration) and supports updating account properties.
  name: Plivo Account API
  phrasing_intents:
  - id: getAccount
    intent: Get a Plivo account's details
    question: What is the name, address and timezone of my Plivo account?
  - id: updateAccount
    intent: Update a Plivo account's details
    question: How do I change the name or address on my Plivo account?
  phrasing_ops: 2
  slug: plivo-account-api
- baseURL: https://api.plivo.com/v1
  baseurl_source: spec
  description: The Plivo Message API sends and receives SMS, MMS, and WhatsApp messages, retrieves delivery status reports, and lists historical messages.
  name: Plivo Message API
  phrasing_intents:
  - id: listMessages
    intent: List sent and received messages
    question: Which SMS and MMS messages have I sent or received?
  - id: sendMessage
    intent: Send an SMS, MMS or WhatsApp message
    question: How do I send an SMS to a phone number?
  - id: getMessage
    intent: Get a single message's details
    question: What is the status of a specific message I sent?
  - id: listMessageMedia
    intent: List media attachments on an MMS
    question: Which pictures or files came with an MMS message?
  phrasing_ops: 4
  slug: plivo-message-api
artifact_total: 37
asyncapis:
- description: The Plivo Audio Streaming API delivers near real-time raw audio from active Plivo voice calls to a customer-operated WebSocket server, and (when bidirectional streaming is enabled) accepts audio and c
  name: Plivo Audio Streaming WebSocket API
  slug: plivo-asyncapi
collections:
- collection_type: postman
  name: Plivo Account API
  slug: postman-plivo-account-api
- collection_type: postman
  name: Plivo Account Message API
  slug: postman-plivo-message-api
- collection_type: open
  name: Plivo Account API
  slug: open-plivo-account-api
- collection_type: open
  name: Plivo Account Message API
  slug: open-plivo-message-api
- collection_type: open
  name: Plivo API
  slug: open-plivo
common:
- group: other
  href: https://artifacts.apis.io/plivo/capabilities/plivo-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/plivo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/plivo/overview
- group: agent
  href: https://artifacts.apis.io/plivo/agentic-access/plivo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plivo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/plivo/security/plivo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plivo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plivo/security/plivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plivo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/plivo/authentication/plivo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plivo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plivo-inc
- group: company
  title: ''
  type: Website
  url: https://www.plivo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.plivo.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.plivo.com/docs/sms/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.plivo.com/docs/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://www.plivo.com/docs/account/api/account/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plivo.com/pricing/
- group: build
  title: ''
  type: SDKs
  url: https://www.plivo.com/docs/sdks/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plivo.com/
- group: start
  title: ''
  type: Signup
  url: https://console.plivo.com/accounts/register/
- group: start
  title: ''
  type: Login
  url: https://console.plivo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plivo
- group: build
  title: ''
  type: Node.js SDK
  url: https://github.com/plivo/plivo-node
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/plivo/plivo-python
- group: build
  title: ''
  type: PHP SDK
  url: https://github.com/plivo/plivo-php
- group: build
  title: ''
  type: Ruby SDK
  url: https://github.com/plivo/plivo-ruby
- group: build
  title: ''
  type: Java SDK
  url: https://github.com/plivo/plivo-java
- group: build
  title: ''
  type: Go SDK
  url: https://github.com/plivo/plivo-go
- group: build
  title: ''
  type: .NET SDK
  url: https://github.com/plivo/plivo-dotnet
- group: build
  title: ''
  type: Browser SDK
  url: https://www.plivo.com/docs/sdk/web/
- group: build
  title: ''
  type: iOS SDK
  url: https://www.plivo.com/docs/sdk/ios/
- group: build
  title: ''
  type: Android SDK
  url: https://www.plivo.com/docs/sdk/android/
- group: company
  title: ''
  type: Blog
  url: https://www.plivo.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.plivo.com/changelog/
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/plivo
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Plivo
- group: commercial
  href: https://artifacts.apis.io/plivo/plans/plivo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plivo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/plivo/rate-limits/plivo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plivo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plivo/finops/plivo-finops.yml
  title: ''
  type: FinOps
  url: finops/plivo-finops.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/plivo/mcp
- group: other
  href: https://artifacts.apis.io/plivo/compliance/plivo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plivo-compliance.yml
created: '2026-05-08'
description: Plivo is a global communications platform offering programmable Voice, Messaging (SMS/MMS/WhatsApp), SIP Trunking, Verify, and Lookup APIs, plus an AI Voice Agent platform. The HTTP API is available at https://api.plivo.com/v1/ with HTTP Basic Auth using Auth ID and Auth Token credentials.
finops:
- has_sources: true
  method: generated
  name: Plivo Finops
  primary_unit: ''
  service_category: Communications
  slug: plivo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plivo.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-29'
name: Plivo
nav: Providers
network: true
overview: 'Plivo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Audio Stream API, Account API, Message API, and 19 more. Tagged areas include Communications, CPaaS, Voice, SMS, and Messaging.


  The Plivo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Plivo''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 30 more developer resources.'
plans:
- name: Plivo Plans Pricing
  plan_count: 3
  slug: plivo-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Plivo Rate Limits
  slug: plivo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Plivo — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: plivo-asyncapi-spectral-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 41.7
    discoverability: 55.0
    operational_transparency: 40.5
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plivo/plivo-2026-06-20T191841.png
security:
- kind: authentication
  name: Plivo Authentication
  slug: plivo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Plivo Domain Security
  slug: plivo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Plivo Trust Center
  slug: plivo-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR, CSA STAR
slug: plivo
tags:
- Communications
- CPaaS
- Voice
- SMS
- Messaging
- WhatsApp
- SIP Trunking
- Verify
- Telecommunications
- Real-Time
website: https://www.plivo.com/
---
