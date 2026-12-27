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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Allegion Agentic Access
  operation_count: 20
  slug: allegion-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.allegion.com/schlage-home
  baseurl_source: declared
  description: Create, schedule, update, and delete numeric access codes per device
  name: Allegion Access Codes API
  phrasing_intents:
  - id: listAccessCodes
    intent: List access codes on a lock
    question: Which numeric access codes are stored on a Schlage lock?
  - id: createAccessCode
    intent: Create a numeric access code on a lock
    question: How do I give a guest a temporary code to a Schlage lock?
  - id: getAccessCode
    intent: Get one access code on a lock
    question: What schedule is a specific code on a lock set to?
  - id: updateAccessCode
    intent: Change an access code's name or schedule
    question: Can I rename a guest code without changing its number?
  - id: deleteAccessCode
    intent: Delete an access code from a lock
    question: How do I revoke a guest's code from a Schlage lock?
  phrasing_ops: 5
  slug: allegion-access-codes-api
- baseURL: https://api.allegion.com/schlage-home
  baseurl_source: declared
  description: Track the asynchronous status of lock / unlock and configuration commands
  name: Allegion Commands API
  phrasing_intents:
  - id: getCommand
    intent: Check a command issued to a lock
    question: Has the command I sent to a Schlage lock finished?
  phrasing_ops: 1
  slug: allegion-commands-api
- baseURL: https://api.allegion.com/engage
  baseurl_source: contract
  description: Upload, delete, and list BLE Mobile Credentials for end users
  name: Allegion Mobile Credentials API
  phrasing_intents:
  - id: listCredentials
    intent: List active mobile credentials
    question: Which mobile credentials are currently active in my tenant?
  - id: uploadCredential
    intent: Issue a mobile credential to a user
    question: How do I issue a new mobile credential to a user?
  - id: getCredential
    intent: Get a mobile credential
    question: What access profile and validity does a specific mobile credential have?
  - id: deleteCredential
    intent: Revoke a mobile credential
    question: How do I revoke a mobile credential so it can no longer unlock doors?
  phrasing_ops: 4
  slug: allegion-mobile-credentials-api
- baseURL: https://api.allegion.com/schlage-home
  baseurl_source: declared
  description: Subscribe partner endpoints to device, command, access code, and account events
  name: Allegion Webhook Subscriptions API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which callback URLs am I currently subscribed to for lock events?
  - id: createWebhookSubscription
    intent: Subscribe a URL to lock events
    question: How do I get lock events pushed to my server when a door is locked or unlocked?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: What event types does a specific webhook subscription cover?
  - id: deleteWebhookSubscription
    intent: Unsubscribe a callback URL
    question: How do I stop lock events from being sent to a callback URL?
  phrasing_ops: 4
  slug: allegion-webhook-subscriptions-api
- baseURL: https://api.allegion.com/engage
  baseurl_source: declared
  description: ENGAGE hardware discovery and commissioning (Allegion Device Communication SDK)
  name: Allegion Devices API
  phrasing_intents:
  - id: listEngageDevices
    intent: List enrolled ENGAGE devices
    question: Which Schlage Home and Von Duprin RU/RM devices are enrolled in my tenant?
  - id: getDevice
    intent: Get an ENGAGE device's state
    question: What is the battery level and WiFi signal strength of a Schlage Home device?
  - id: updateDevice
    intent: Rename or reconfigure an ENGAGE device
    question: How do I rename a Schlage Home device?
  - id: lockDevice
    intent: Lock an ENGAGE device
    question: How do I lock a Schlage Home device remotely?
  - id: unlockDevice
    intent: Unlock an ENGAGE device
    question: How do I unlock a Von Duprin RU/RM exit device?
  phrasing_ops: 5
  slug: allegion-devices-api
artifact_total: 63
collections:
- collection_type: postman
  name: ENGAGE Cloud Credentialing Access Codes API
  slug: postman-allegion-access-codes-api
- collection_type: postman
  name: ENGAGE Cloud Credentialing Access Codes Commands API
  slug: postman-allegion-commands-api
- collection_type: postman
  name: ENGAGE Cloud Credentialing Access Codes Devices API
  slug: postman-allegion-devices-api
- collection_type: postman
  name: ENGAGE Cloud Credentialing Access Codes Mobile Credentials API
  slug: postman-allegion-mobile-credentials-api
- collection_type: postman
  name: ENGAGE Cloud Credentialing Access Codes Webhook Subscriptions API
  slug: postman-allegion-webhook-subscriptions-api
- collection_type: open
  name: ENGAGE Cloud Credentialing Access Codes API
  slug: open-allegion-access-codes-api
- collection_type: open
  name: ENGAGE Cloud Credentialing Access Codes Commands API
  slug: open-allegion-commands-api
- collection_type: open
  name: ENGAGE Cloud Credentialing Access Codes Devices API
  slug: open-allegion-devices-api
- collection_type: open
  name: ENGAGE Cloud Credentialing Access Codes Mobile Credentials API
  slug: open-allegion-mobile-credentials-api
- collection_type: open
  name: ENGAGE Cloud Credentialing Access Codes Webhook Subscriptions API
  slug: open-allegion-webhook-subscriptions-api
- collection_type: open
  name: ENGAGE Cloud Credentialing API
  slug: open-engage-credentialing
- collection_type: open
  name: Schlage Home API
  slug: open-schlage-home
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.allegion.com/en/privacy-policy.html
- group: docs
  title: ''
  type: Documentation
  url: https://developer.allegion.com/
- group: design
  href: https://artifacts.apis.io/allegion/rules/schlage-home-rules.yml
  title: ''
  type: Spectral
  url: rules/schlage-home-rules.yml
- group: design
  href: https://artifacts.apis.io/allegion/rules/engage-credentialing-rules.yml
  title: ''
  type: Spectral
  url: rules/engage-credentialing-rules.yml
- group: design
  href: https://artifacts.apis.io/allegion/rules/allegion-rules.yml
  title: ''
  type: Spectral
  url: rules/allegion-rules.yml
- group: design
  href: https://artifacts.apis.io/allegion/rules/allegion-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/allegion-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/allegion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/allegion/data-model/allegion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allegion-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.allegion.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.allegion.com/
- group: design
  href: https://artifacts.apis.io/allegion/errors/allegion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allegion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allegion/conformance/allegion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allegion-conformance.yml
- group: auth
  href: https://artifacts.apis.io/allegion/well-known/allegion-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allegion-www-security.txt
- group: auth
  href: https://artifacts.apis.io/allegion/well-known/allegion-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allegion-security.txt
- group: agent
  href: https://artifacts.apis.io/allegion/well-known/allegion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allegion-well-known.yml
- group: other
  href: https://artifacts.apis.io/allegion/hosts/allegion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allegion-hosts.yml
- group: build
  href: https://artifacts.apis.io/allegion/integrations/allegion-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/allegion-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/allegion/vendors/allegion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allegion-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.allegion.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.allegion.com/corp/en/news/blog.html
- group: other
  title: ''
  type: Leadership
  url: https://investor.allegion.com/corporate-governance/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.allegion.com/en/getting-started.html
- group: other
  href: https://artifacts.apis.io/allegion/capabilities/allegion-capability-edges.yml
  title: Allegion Business Capability Map
  type: CapabilityMap
  url: capabilities/allegion-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.allegion.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/allegion/overview
- group: agent
  href: https://artifacts.apis.io/allegion/agentic-access/allegion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allegion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/allegion/security/allegion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/allegion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/allegion/security/allegion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allegion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/allegion/security/allegion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allegion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/allegion/authentication/allegion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allegion-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allegion/scopes/allegion-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allegion-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.allegion.com
- group: start
  title: ''
  type: Portal
  url: https://developerapi.allegion.com
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.allegion.com/en/release-notes.html
- group: operate
  title: ''
  type: Support
  url: https://developersupport.allegion.com/hc/en-us
- group: auth
  title: ''
  type: Authentication
  url: https://developer.allegion.com/en/products/schlage-home/getting-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Allegion
- group: build
  title: Allegion BLE Mobile Access SDK (iOS, Android) - private GitHub
  type: SDKs
  url: https://developer.allegion.com/en/products/schlage-mobile-credentials/mobile-sdk.html
- group: build
  title: Allegion Device Communication SDK (iOS, Android) - private GitHub
  type: SDKs
  url: https://developer.allegion.com/en/products/schlage-mobile-credentials/how-to-integrate-schlage-ble-mobile-credentials-with-an-access-control-system.html
- group: company
  title: ''
  type: Blog
  url: https://developer.allegion.com/en/products/schlage-home/schlage-home-api-blog.html
- group: other
  title: ''
  type: CorporateSite
  url: https://www.allegion.com
- group: company
  title: ''
  type: About
  url: https://www.allegion.com/corp/en/about.html
- group: other
  title: Schlage (residential)
  type: ConsumerBrand
  url: https://www.schlage.com
- group: other
  title: Schlage Commercial
  type: ConsumerBrand
  url: https://commercial.schlage.com
- group: other
  title: Von Duprin
  type: ConsumerBrand
  url: https://www.vonduprin.com
- group: other
  title: LCN
  type: ConsumerBrand
  url: https://www.lcnclosers.com
- group: other
  title: Yonomi
  type: ConsumerBrand
  url: https://www.yonomi.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/allegion
- group: other
  title: ''
  type: X
  url: https://x.com/AllegionPlc
- group: company
  title: ''
  type: Investors
  url: https://investor.allegion.com
- group: commercial
  title: Allegion Security Token Agreement (required for ENGAGE / Mobile Credentials access)
  type: TermsOfService
  url: https://developer.allegion.com/en/products/schlage-mobile-credentials/how-to-integrate-schlage-ble-mobile-credentials-with-an-access-control-system.html
- group: other
  title: ''
  type: Scale
  url: ''
- group: operate
  title: ''
  type: SupportedHardware
  url: ''
- group: design
  href: https://artifacts.apis.io/allegion/json-ld/allegion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allegion-context.jsonld
- group: design
  href: https://artifacts.apis.io/allegion/vocabulary/allegion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allegion-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/allegion/plans/allegion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allegion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/allegion/rate-limits/allegion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allegion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/allegion/finops/allegion-finops.yml
  title: ''
  type: FinOps
  url: finops/allegion-finops.yml
coverage:
  checked: '2026-12-07'
  detail: Developer documentation is served as a JavaScript‑rendered site, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://developer.allegion.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Allegion plc is a global security products company with $3.8B in 2024 revenue, 13,000+ employees, and 30+ brands across 120 countries (Schlage, Von Duprin, LCN, CISA, Steelcraft, Interflex, SimonsVoss, Yonomi). The Allegion Developer Portal exposes two documented integration surfaces - the Schlage Home API V2 (residential WiFi smart locks) and the ENGAGE Cloud Credentialing API (commercial BLE mobile credentials), plus iOS and Android Device Communication and BLE Mobile Access SDKs gated behind an Allegion Security Token Agreement.
examples:
- key_count: 2
  name: Engage List Credentials Example
  slug: engage-list-credentials-example
- key_count: 2
  name: Engage Upload Credential Example
  slug: engage-upload-credential-example
- key_count: 2
  name: Schlage Home Create Access Code Example
  slug: schlage-home-create-access-code-example
- key_count: 2
  name: Schlage Home List Devices Example
  slug: schlage-home-list-devices-example
- key_count: 2
  name: Schlage Home Webhook Subscription Example
  slug: schlage-home-webhook-subscription-example
features:
- Schlage Home API V2 OAuth 2.0 Authorization Code flow against https://account.schlage.com
- WebHooks subscription API for device state, access code, command, and account events (HTTPS only, 30s validation window)
- 202 ACCEPTED asynchronous command pattern for POST / PUT / DELETE device operations
- DST-offset-aware Access Code Webhooks (April 2026)
- Access Code Synchronization to reconcile lock-stored codes with cloud (July 2025)
- WiFi signal strength surfaced in GET Device endpoint (March 2025)
- ENGAGE Cloud Credentialing API for BLE Mobile Credential upload, delete, list using alle-subscription-key header + Basic Auth
- Allegion Device Communication SDK (iOS, Android) for ENGAGE device commissioning and door file distribution
- Allegion BLE Mobile Access SDK (iOS, Android) for credential download, BLE discovery, pre-connection unlock
- Supports Schlage Encode Deadbolt, Encode Plus, Encode Levers (WiFi residential)
- Supports Gen 2 ENGAGE hardware (Control BE467B / FE410B, NDEB, LEBMS / LEBMD, MTKB readers)
- Webhook signature verification via public key
- HTTPS-only callback URLs, 200-299 success range
- Onboarding requires Schlage Home Representative approval (residential) or Allegion Security Token Agreement (mobile credentials)
finops:
- has_sources: true
  method: generated
  name: Allegion Finops
  primary_unit: ''
  service_category: Identity, Security, and Access
  slug: allegion-finops
  template: false
image: https://www.allegion.com/content/dam/allegion-corporate/logos/allegion-logo.svg
json_schemas:
- name: Device
  property_count: 9
  slug: allegion-device
- name: DeviceUpdate
  property_count: 3
  slug: allegion-device-update
- name: EngageDevice
  property_count: 5
  slug: allegion-engage-device
- name: ENGAGE Mobile Credential
  property_count: 10
  slug: engage-credential
- name: Schlage Home Access Code
  property_count: 5
  slug: schlage-home-access-code
- name: Schlage Home Device
  property_count: 9
  slug: schlage-home-device
- name: Schlage Home Webhook Subscription
  property_count: 5
  slug: schlage-home-webhook-subscription
json_structures:
- name: Engage Credential Structure
  property_count: 0
  slug: engage-credential-structure
- name: Schlage Home Device Structure
  property_count: 0
  slug: schlage-home-device-structure
jsonld:
- class_count: 10
  name: Allegion Context
  property_count: 36
  slug: allegion-context
layout: provider
modified: '2026-05-23'
name: Allegion
nav: Providers
network: true
overview: 'Allegion publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Access Codes API, Commands API, Mobile Credentials API, and 2 more. Tagged areas include Access Control, Smart Lock, Smart Home, Mobile Credentials, and Bluetooth.


  The Allegion catalog on APIs.io includes 1 JSON-LD context and 4 Spectral governance rulesets.


  Allegion''s developer surface includes documentation, getting-started guide, authentication, developer portal, release notes, support, engineering blog, and 49 more developer resources.'
plans:
- name: Allegion Plans Pricing
  plan_count: 3
  slug: allegion-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 7
  name: Allegion Rate Limits
  slug: allegion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Allegion — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: allegion-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Allegion API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 2
  slug: allegion-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Allegion — engage credentialing rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: engage-credentialing-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Allegion — schlage home rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: schlage-home-rules
scopes:
- name: Allegion Scopes
  scope_count: 5
  slug: allegion-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.56
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 62.9
    developer_ergonomics: 63.3
    discoverability: 80.4
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allegion/allegion-2026-06-20T171528.png
security:
- kind: authentication
  name: Allegion Authentication
  slug: allegion-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Allegion Domain Security
  slug: allegion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Allegion Vulnerability Disclosure
  slug: allegion-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Allegion Trust Center
  slug: allegion-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: allegion-lock-device
  slug: allegion-lock-device
  url: https://artifacts.apis.io/allegion/skills/allegion-lock-device.md
- name: allegion-manage-access-codes
  slug: allegion-manage-access-codes
  url: https://artifacts.apis.io/allegion/skills/allegion-manage-access-codes.md
- name: allegion-manage-mobile-credentials
  slug: allegion-manage-mobile-credentials
  url: https://artifacts.apis.io/allegion/skills/allegion-manage-mobile-credentials.md
- name: allegion-manage-webhook-subscription
  slug: allegion-manage-webhook-subscription
  url: https://artifacts.apis.io/allegion/skills/allegion-manage-webhook-subscription.md
slug: allegion
tags:
- Access Control
- Smart Lock
- Smart Home
- Mobile Credentials
- Bluetooth
- BLE
- IoT
- Security
- Webhook
- OAuth
- Schlage
- Von Duprin
- ENGAGE
- Authentication
website: https://www.allegion.com/
---
