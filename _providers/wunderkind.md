---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Wunderkind Agentic Access
  operation_count: 21
  slug: wunderkind-agentic-access
  summary_line: 21 operations · 17 acting
api_count: 5
apis:
- description: 'RESTful endpoints for delivering text messages from platforms external to the Wunderkind ecosystem (ESP, CDP, etc.): single and bulk sends of up to 50,000 messages per request, message status lookup, '
  name: Wunderkind Text Message API
  slug: wunderkind-text-message-api
- baseURL: https://api.wunderkind.co
  baseurl_source: declared
  description: Email sending operations
  name: Wunderkind Email API
  phrasing_intents:
  - id: sendEmail
    intent: Send an email to subscribers
    question: How do I send a welcome email to new subscribers?
  phrasing_ops: 1
  slug: wunderkind-email-api
- baseURL: https://api.wunderkind.co
  baseurl_source: declared
  description: The Id Resolution API from Wunderkind — 3 operation(s) for id resolution.
  name: Wunderkind Id Resolution API
  phrasing_intents:
  - id: post_id-resolutionv1identitylookupbatch
    intent: Look up identities for device IDs
    question: How do I resolve a batch of device IDs to identities?
  - id: post_id-resolutionv1identityenckey
    intent: Request a new identity encryption key
    question: Can I request a fresh identity encryption key?
  - id: get_id-resolutionv1identityenckey
    intent: Get the identity encryption key
    question: Where do I get the key used to encrypt identities?
  - id: getIdResolutionV1IdentityEnckey
    intent: Get the identity encryption key (legacy)
    question: Is there an older endpoint that still returns the identity encryption key?
  phrasing_ops: 4
  slug: wunderkind-id-resolution-api
- baseURL: https://api.wunderkind.co
  baseurl_source: declared
  description: The Identity API from Wunderkind — 2 operation(s) for identity.
  name: Wunderkind Identity API
  phrasing_intents:
  - id: get_v1identitylookup
    intent: Look up identities with the legacy lookup endpoint
    question: Is there an older v1 endpoint that still resolves identities?
  - id: post_v1identitylookup
    intent: Resolve identities with the v1 lookup endpoint
    question: How do I resolve identities using the v1 identity lookup endpoint?
  phrasing_ops: 2
  slug: wunderkind-identity-api
- baseURL: https://api.wunderkind.co
  baseurl_source: declared
  description: The Send Event API from Wunderkind — 11 operation(s) for send event.
  name: Wunderkind Send Event API
  phrasing_intents:
  - id: Service_AddToCart
    intent: Record an add-to-cart event
    question: How do I record that a user added an item to their cart?
  - id: Service_AppPushAction
    intent: Record a push notification delivery
    question: How do I record that a push notification was delivered to a user's device?
  - id: Service_AppPushToggle
    intent: Record a push notification toggle
    question: How do I record that a user turned app push notifications on or off?
  - id: Service_AppPushTokenSet
    intent: Record a new push token
    question: How do I record a new app push token for a device?
  - id: Service_Custom
    intent: Record a custom event
    question: How do I send a custom event with my own title?
  - id: Service_EmptyCart
    intent: Record an empty-cart event
    question: How do I record that a user emptied their cart?
  - id: Service_OrderTransaction
    intent: Record an order transaction
    question: How do I record a completed order transaction?
  - id: Service_Pageview
    intent: Record a page view
    question: How do I record that a user viewed a page?
  phrasing_ops: 11
  slug: wunderkind-send-event-api
- baseURL: https://api.wunderkind.co
  baseurl_source: declared
  description: The Ucrm API from Wunderkind — 2 operation(s) for ucrm.
  name: Wunderkind Ucrm API
  phrasing_intents:
  - id: external_unsubscribe
    intent: Unsubscribe users from UCRM
    question: How do I remove a list of email addresses from UCRM?
  - id: external_subscribe
    intent: Subscribe users to UCRM
    question: How do I add a list of email addresses to UCRM?
  phrasing_ops: 2
  slug: wunderkind-ucrm-api
- baseURL: https://{yourendpoint}
  baseurl_source: declared
  description: The Signals Wunderhook consumer contract — the single POST endpoint a client stands up to RECEIVE Wunderkind Signals webhook deliveries. The base URL is therefore templated and client-owned (https://{
  name: Wunderkind Wunderhook API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Send a cart abandonment signal
    question: How do I trigger a cart abandonment signal to a customer?
  phrasing_ops: 1
  slug: wunderkind-wunderhook-api
artifact_total: 32
asyncapis:
- description: ''
  name: Wunderkind Signals Webhooks
  slug: wunderkind-signals-webhooks
collections:
- collection_type: open
  name: Wunderkind Email API
  slug: open-wunderkind-email-api
- collection_type: open
  name: Wunderkind Email Id Resolution API
  slug: open-wunderkind-id-resolution-api
- collection_type: open
  name: Wunderkind Email Identity API
  slug: open-wunderkind-identity-api
- collection_type: open
  name: Wunderkind Email Send Event API
  slug: open-wunderkind-send-event-api
- collection_type: open
  name: Wunderkind Email Ucrm API
  slug: open-wunderkind-ucrm-api
- collection_type: open
  name: Wunderkind Email Wunderhook API
  slug: open-wunderkind-wunderhook-api
common:
- group: other
  href: https://artifacts.apis.io/wunderkind/capabilities/wunderkind-capability-edges.yml
  title: Wunderkind Business Capability Map
  type: CapabilityMap
  url: capabilities/wunderkind-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/wunderkind/overlays/wunderkind-email-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wunderkind-email-overlay.yaml
- group: other
  href: https://artifacts.apis.io/wunderkind/overlays/wunderkind-identity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wunderkind-identity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/wunderkind/overlays/wunderkind-ucrm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wunderkind-ucrm-overlay.yaml
- group: other
  href: https://artifacts.apis.io/wunderkind/overlays/wunderkind-event-ingestion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wunderkind-event-ingestion-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wunderkind/agentic-access/wunderkind-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wunderkind-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wunderkind/security/wunderkind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wunderkind-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wunderkind/authentication/wunderkind-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wunderkind-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.wunderkind.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wunderkind.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wunderkind.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.wunderkind.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wunderkind.co/docs/msdk-getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.wunderkind.co/hc
- group: company
  title: ''
  type: Blog
  url: https://www.wunderkind.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wunderkind-oss
- group: start
  title: ''
  type: Login
  url: https://platform.wunderkind.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wunderkind.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wunderkind.co/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wunderkind.co
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bewunderkind/
- group: operate
  href: https://artifacts.apis.io/wunderkind/changelog/wunderkind-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wunderkind-changelog.yml
- group: design
  href: https://artifacts.apis.io/wunderkind/lifecycle/wunderkind-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wunderkind-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wunderkind/asyncapi/wunderkind-signals-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wunderkind-signals-webhooks.yml
- group: build
  href: https://artifacts.apis.io/wunderkind/packages/wunderkind-packages.yml
  title: ''
  type: Packages
  url: packages/wunderkind-packages.yml
- group: build
  href: https://artifacts.apis.io/wunderkind/packages/wunderkind-packages.yml
  title: ''
  type: SDKs
  url: packages/wunderkind-packages.yml
- group: agent
  href: https://artifacts.apis.io/wunderkind/llms/wunderkind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wunderkind-llms.txt
- group: agent
  href: https://artifacts.apis.io/wunderkind/mcp/wunderkind-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wunderkind-mcp.yml
- group: design
  href: https://artifacts.apis.io/wunderkind/errors/wunderkind-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wunderkind-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wunderkind/conventions/wunderkind-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wunderkind-conventions.yml
- group: design
  href: https://artifacts.apis.io/wunderkind/conformance/wunderkind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wunderkind-conformance.yml
- group: design
  href: https://artifacts.apis.io/wunderkind/data-model/wunderkind-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wunderkind-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wunderkind/rate-limits/wunderkind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wunderkind-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/wunderkind/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/wunderkind/security/wunderkind-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wunderkind-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/wunderkind/plans/wunderkind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wunderkind-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.wunderkind.co/blog/article/wunderkinds-commitment-to-privacy-compliance/
- group: build
  href: https://artifacts.apis.io/wunderkind/examples/wunderkind-send-email-example.json
  title: ''
  type: Examples
  url: examples/wunderkind-send-email-example.json
- group: build
  href: https://artifacts.apis.io/wunderkind/examples/wunderkind-subscribe-users-example.json
  title: ''
  type: Examples
  url: examples/wunderkind-subscribe-users-example.json
- group: build
  href: https://artifacts.apis.io/wunderkind/examples/wunderkind-unsubscribe-users-example.json
  title: ''
  type: Examples
  url: examples/wunderkind-unsubscribe-users-example.json
- group: build
  href: https://artifacts.apis.io/wunderkind/examples/wunderkind-identity-lookup-example.json
  title: ''
  type: Examples
  url: examples/wunderkind-identity-lookup-example.json
- group: build
  href: https://artifacts.apis.io/wunderkind/examples/wunderkind-signals-webhook-delivery-example.json
  title: ''
  type: Examples
  url: examples/wunderkind-signals-webhook-delivery-example.json
- group: commercial
  href: https://artifacts.apis.io/wunderkind/terms/wunderkind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wunderkind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wunderkind/privacy/wunderkind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wunderkind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wunderkind/compliance/wunderkind-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wunderkind-compliance.yml
- group: other
  href: https://artifacts.apis.io/wunderkind/eligibility/wunderkind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wunderkind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wunderkind/ai-preferences/wunderkind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wunderkind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wunderkind/data-license/wunderkind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wunderkind-data-license.yml
created: '2026-07-17'
description: 'Wunderkind (formerly BounceX) is a performance marketing and identity resolution platform that turns anonymous website and mobile-app traffic into triggered, one-to-one email and text messages. Its Autonomous Marketing Platform pairs an identity graph with AI decisioning, and its Build with Wunderkind developer surface exposes that machinery as APIs: an Identity API for device-ID-to-email resolution, an Event Ingestion API for server-side behavioral events, Email and Text Message send APIs, a UCRM subscribe and unsubscribe API, Signals webhooks that deliver behavioral triggers into ESPs like Klaviyo, Salesforce Marketing Cloud, Braze, and Bloomreach, plus Web and Mobile SDKs for Android, iOS, Flutter, and React Native.'
examples:
- key_count: 4
  name: Wunderkind Identity Lookup Example
  slug: wunderkind-identity-lookup-example
- key_count: 4
  name: Wunderkind Send Email Example
  slug: wunderkind-send-email-example
- key_count: 5
  name: Wunderkind Signals Webhook Delivery Example
  slug: wunderkind-signals-webhook-delivery-example
- key_count: 4
  name: Wunderkind Subscribe Users Example
  slug: wunderkind-subscribe-users-example
- key_count: 4
  name: Wunderkind Unsubscribe Users Example
  slug: wunderkind-unsubscribe-users-example
finops:
- has_sources: true
  method: derived
  name: Wunderkind Finops
  primary_unit: ''
  service_category: ''
  slug: wunderkind-finops
  template: true
image: https://avatars.githubusercontent.com/u/197307309?v=4
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 16 tools listed. A candidate, not confirmed as published by the provider.
  name: Wunderkind MCP Server
  slug: wunderkind
modified: '2026-08-13'
name: Wunderkind
nav: Providers
network: true
overview: 'Wunderkind publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Email API, Id Resolution API, Identity API, and 4 more. Tagged areas include Company, Marketing, Personalization, Identity Resolution, and Email.


  The Wunderkind catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wunderkind''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 41 more developer resources.'
plans:
- name: Wunderkind Plans Pricing
  plan_count: 0
  slug: wunderkind-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Wunderkind Rate Limits
  slug: wunderkind-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Wunderkind API Rules
  rule_count: 43
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 6
  slug: wunderkind-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 20.4
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 57.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.73
  coverage:
    artifact_dirs: 41
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 59.5
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/wunderkind/wunderkind-2026-08-17T082958.png
security:
- kind: authentication
  name: Wunderkind Authentication
  slug: wunderkind-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Wunderkind Domain Security
  slug: wunderkind-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Wunderkind Trust Center
  slug: wunderkind-trust-center
  summary_line: SOC 2 Type 2, ISO 27001
skill_count: 4
skills:
- name: Ingest server-side behavioral events
  slug: wunderkind-ingest-events
  url: https://artifacts.apis.io/wunderkind/skills/wunderkind-ingest-events.md
- name: Subscribe and unsubscribe users
  slug: wunderkind-manage-subscriptions
  url: https://artifacts.apis.io/wunderkind/skills/wunderkind-manage-subscriptions.md
- name: Resolve WKND device IDs to emails
  slug: wunderkind-resolve-identities
  url: https://artifacts.apis.io/wunderkind/skills/wunderkind-resolve-identities.md
- name: Send an email through Wunderkind
  slug: wunderkind-send-email
  url: https://artifacts.apis.io/wunderkind/skills/wunderkind-send-email.md
slug: wunderkind
tags:
- Company
- Marketing
- Personalization
- Identity Resolution
- Email
- SMS
- Behavioral Data
- E-Commerce
- Webhook
- Artificial Intelligence
- Identity
website: https://www.wunderkind.co
---
