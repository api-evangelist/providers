---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Signal Agentic Access
  operation_count: 18
  slug: signal-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- description: 'The Signal Protocol Specifications define the core cryptographic protocols that underpin Signal''s end-to-end encrypted messaging. These include the X3DH (Extended Triple Diffie-Hellman) key agreement '
  name: Signal Protocol Specifications
  slug: signal-protocol-specifications
- description: The libsignal SDK provides platform-agnostic APIs used by the official Signal clients and server. It implements the Signal Protocol including the Double Ratchet algorithm, as well as other cryptograph
  name: Signal libsignal SDK
  slug: signal-libsignal-sdk
- description: Signal-Android is the open-source Android client for the Signal encrypted messaging platform. It provides the full messaging experience including end-to-end encrypted text messages, voice calls, video
  name: Signal Android SDK
  slug: signal-android-sdk
- description: 'Signal-iOS is the open-source iOS client for the Signal encrypted messaging platform. It delivers end-to-end encrypted messaging, voice calls, video calls, and group communications on iPhone and iPad '
  name: Signal iOS SDK
  slug: signal-ios-sdk
- description: 'Signal-Desktop is the open-source desktop client for the Signal encrypted messaging platform, built with Electron and TypeScript. It provides end-to-end encrypted messaging, voice calls, video calls, '
  name: Signal Desktop SDK
  slug: signal-desktop-sdk
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Account management endpoints for configuring account settings, managing capabilities, and account lifecycle operations.
  name: Signal Accounts API
  phrasing_intents:
  - id: getAccountIdentity
    intent: Get my own account identity
    question: Which phone number and account UUID belong to the user I'm signed in as?
  - id: setAccountAttributes
    intent: Update my account attributes
    question: How do I turn on fetches-messages so my device pulls messages over WebSocket?
  - id: confirmUsernameHash
    intent: Confirm a username hash
    question: How do I claim a username hash for my account?
  - id: lookupUsernameHash
    intent: Look up an account by username hash
    question: How do I find the account UUID behind a username hash?
  - id: changeNumber
    intent: Change my phone number
    question: How do I change the phone number on my Signal account?
  phrasing_ops: 5
  slug: signal-accounts-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Attachment handling endpoints for uploading and downloading media files associated with messages.
  name: Signal Attachments API
  phrasing_intents:
  - id: getAttachmentUploadForm
    intent: Get a form for uploading an attachment
    question: How do I upload a photo or file to Signal from my own server?
  phrasing_ops: 1
  slug: signal-attachments-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Certificate endpoints for retrieving delivery certificates used in sealed sender message delivery.
  name: Signal Certificates API
  phrasing_intents:
  - id: getDeliveryCertificate
    intent: Get the sealed sender delivery certificate
    question: Where do I get the delivery certificate for sealed sender message delivery?
  phrasing_ops: 1
  slug: signal-certificates-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Device management endpoints for linking, unlinking, and managing devices associated with a Signal account.
  name: Signal Devices API
  phrasing_intents:
  - id: listDevices
    intent: List devices linked to my account
    question: Which devices are currently linked to my Signal account?
  - id: linkDevice
    intent: Link a new device to my account
    question: How do I link a new phone or tablet to my Signal account?
  - id: removeDevice
    intent: Unlink a device from my account
    question: How do I unlink a phone or tablet from my Signal account?
  phrasing_ops: 3
  slug: signal-devices-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Pre-key bundle management endpoints for uploading and retrieving public key material used in the Signal Protocol key exchange.
  name: Signal Keys API
  phrasing_intents:
  - id: getPreKeyCount
    intent: Count pre-keys on the server
    question: How many pre-keys does my device have stored on the server?
  - id: setKeys
    intent: Upload pre-keys and signed pre-keys
    question: How do I upload fresh pre-keys so others can message me?
  - id: getDeviceKeys
    intent: Get a pre-key bundle for a device
    question: How do I get the pre-key bundle for another device on my account?
  phrasing_ops: 3
  slug: signal-keys-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Message sending and receiving endpoints for delivering encrypted messages between Signal users.
  name: Signal Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send an encrypted message to a user
    question: How do I send an encrypted message to someone's Signal account?
  phrasing_ops: 1
  slug: signal-messages-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Profile management endpoints for setting and retrieving user profile information including names, avatars, and capabilities.
  name: Signal Profiles API
  phrasing_intents:
  - id: getProfile
    intent: Get a user's profile
    question: What profile name and avatar does a contact have?
  - id: setProfile
    intent: Set my profile name, about text and avatar
    question: How do I change my profile name and about text?
  phrasing_ops: 2
  slug: signal-profiles-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Account registration endpoints for creating new Signal accounts via phone number verification.
  name: Signal Registration API
  phrasing_intents:
  - id: registerAccount
    intent: Register a new Signal account
    question: How do I register a new Signal account with a phone number?
  phrasing_ops: 1
  slug: signal-registration-api
- baseURL: https://chat.signal.org
  baseurl_source: declared
  description: Sticker pack management endpoints for uploading and retrieving sticker packs.
  name: Signal Stickers API
  phrasing_intents:
  - id: getStickerPackUploadForm
    intent: Get a sticker pack upload form
    question: How do I get a pre-signed upload form for a sticker pack?
  phrasing_ops: 1
  slug: signal-stickers-api
artifact_total: 40
asyncapis:
- description: 'The Signal Server real-time messaging interface provides WebSocket connections for persistent, bidirectional communication between Signal clients and the server. When a client has an active WebSocket '
  name: Signal Server Real-Time Events
  slug: signal-server-asyncapi
collections:
- collection_type: open
  name: Signal Server Accounts API
  slug: open-signal-accounts-api
- collection_type: open
  name: Signal Server Accounts Attachments API
  slug: open-signal-attachments-api
- collection_type: open
  name: Signal Server Accounts Certificates API
  slug: open-signal-certificates-api
- collection_type: open
  name: Signal Server Accounts Devices API
  slug: open-signal-devices-api
- collection_type: open
  name: Signal Server Accounts Keys API
  slug: open-signal-keys-api
- collection_type: open
  name: Signal Server Accounts Messages API
  slug: open-signal-messages-api
- collection_type: open
  name: Signal Server Accounts Profiles API
  slug: open-signal-profiles-api
- collection_type: open
  name: Signal Server Accounts Registration API
  slug: open-signal-registration-api
- collection_type: open
  name: Signal Server API
  slug: open-signal-server
- collection_type: open
  name: Signal Server Accounts Stickers API
  slug: open-signal-stickers-api
common:
- group: design
  href: https://artifacts.apis.io/signal/rules/signal-rules.yml
  title: ''
  type: Spectral
  url: rules/signal-rules.yml
- group: design
  href: https://artifacts.apis.io/signal/rules/signal-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/signal-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/signal/rules/signal-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/signal-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/signal/data-model/signal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/signal/security/signal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/signal-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/signal/errors/signal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signal/conformance/signal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signal-conformance.yml
- group: other
  href: https://artifacts.apis.io/signal/overlays/signal-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signal-accounts-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/signal/well-known/signal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signal-security.txt
- group: agent
  href: https://artifacts.apis.io/signal/well-known/signal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signal-well-known.yml
- group: other
  href: https://artifacts.apis.io/signal/hosts/signal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signal-hosts.yml
- group: other
  href: https://artifacts.apis.io/signal/vendors/signal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signal-vendors.yml
- group: other
  href: https://artifacts.apis.io/signal/capabilities/signal-capability-edges.yml
  title: Signal Business Capability Map
  type: CapabilityMap
  url: capabilities/signal-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/signal/plans/signal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signal/rate-limits/signal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signal/finops/signal-finops.yml
  title: ''
  type: FinOps
  url: finops/signal-finops.yml
- group: agent
  href: https://artifacts.apis.io/signal/agentic-access/signal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signal/security/signal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signal/security/signal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signal/authentication/signal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signal-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signal-messenger
- group: company
  title: ''
  type: Website
  url: https://signal.org/
- group: docs
  title: ''
  type: Documentation
  url: https://signal.org/docs/
- group: company
  title: ''
  type: Blog
  url: https://signal.org/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.signal.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signal.org/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signal.org/legal/#privacy-policy
- group: build
  title: ''
  type: GitHub
  url: https://github.com/signalapp
- group: commercial
  href: https://artifacts.apis.io/signal/terms/signal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signal/privacy/signal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/signal/eligibility/signal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/signal/ai-preferences/signal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/signal/data-license/signal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signal-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Signal documentation pages are rendered via JavaScript and do not expose a machine‑readable OpenAPI specification.
  evidence:
  - status: 200
    url: https://signal.org/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-20'
description: Signal is a privacy-focused messaging platform that provides end-to-end encrypted communication through open-source applications on mobile and desktop. Their developer ecosystem centers around the open-source Signal Protocol, client SDKs, and server infrastructure, enabling developers to study, audit, and integrate secure messaging capabilities. The Signal Protocol is the most widely deployed end-to-end encryption protocol in the world, used by Signal, WhatsApp, Google Messages, and other platforms.
examples:
- key_count: 2
  name: Signal Get Account Identity Example
  slug: signal-get-account-identity-example
- key_count: 2
  name: Signal List Devices Example
  slug: signal-list-devices-example
finops:
- has_sources: true
  method: generated
  name: Signal Finops
  primary_unit: ''
  service_category: Messaging (Non-Commercial)
  slug: signal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signal.png
json_schemas:
- name: Signal Protocol Entities
  property_count: 0
  slug: signal-protocol-entities
json_structures:
- name: Signal Server Structure
  property_count: 0
  slug: signal-server-structure
jsonld:
- class_count: 0
  name: Signal Context
  property_count: 10
  slug: signal-context
layout: provider
modified: '2026-05-19'
name: Signal
nav: Providers
network: true
overview: 'Signal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Attachments API, Certificates API, and 11 more. Tagged areas include Encryption, Messaging, Security, Cryptography, and Open Source.


  The Signal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Signal''s developer surface includes authentication, documentation, engineering blog, support, GitHub presence, and 28 more developer resources.'
plans:
- name: Signal Plans Pricing
  plan_count: 1
  slug: signal-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Signal Rate Limits
  slug: signal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Signal — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: signal-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Signal — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: signal-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Signal API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 4
  slug: signal-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.25
  coverage:
    artifact_dirs: 41
    catalog_earned: 58.4
    catalog_earned_first_party: 0.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 70.4
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 19.0
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signal/signal-2026-06-20T193905.png
security:
- kind: authentication
  name: Signal Authentication
  slug: signal-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Signal Domain Security
  slug: signal-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Signal Vulnerability Disclosure
  slug: signal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: signal
tags:
- Encryption
- Messaging
- Security
- Cryptography
- Open Source
- Privacy
- Real-Time
website: https://signal.org/
---
