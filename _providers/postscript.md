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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Postscript Agentic Access
  operation_count: 20
  slug: postscript-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.postscript.io
  baseurl_source: declared
  description: Read, filter, page and update a shop's SMS subscribers. Filters use suffixed operators (__eq, __gt, __contains, __in) across created_at, updated_at, email, phone_number, shopify_customer_id and ps_id.
  name: Postscript Subscribers API
  phrasing_intents:
  - id: get-subscriber
    intent: Get one SMS subscriber
    question: How do I look up a single subscriber's details by ID?
  - id: update-subscriber-by-id
    intent: Update a subscriber's email, tags or properties
    question: How do I change a subscriber's email address?
  - id: get-subscribers
    intent: List SMS subscribers
    question: How do I list all SMS subscribers for a shop?
  phrasing_ops: 3
  slug: postscript-subscribers-api
- baseURL: https://api.postscript.io
  baseurl_source: declared
  description: Send custom events for use in Postscript Flows and triggers.
  name: Postscript Events API
  phrasing_intents:
  - id: create-custom-event
    intent: Send a custom event into Flows
    question: How do I fire a custom event from my system into a Postscript Flow?
  phrasing_ops: 1
  slug: postscript-events-api
- baseURL: https://api.postscript.io
  baseurl_source: declared
  description: Read the opt-in keywords a shop has configured for subscriber acquisition and attribution.
  name: Postscript Keywords API
  phrasing_intents:
  - id: get-keyword
    intent: Look up one opt-in keyword
    question: What does a specific opt-in keyword do for my shop?
  - id: get-keywords
    intent: List all active opt-in keywords
    question: Which keywords are currently active for opt-ins?
  phrasing_ops: 2
  slug: postscript-keywords-api
- baseURL: https://api.postscript.io
  baseurl_source: declared
  description: Send promotional, transactional or conversational SMS and MMS to an existing subscriber, and read the resulting message request and sent message.
  name: Postscript Messages API
  phrasing_intents:
  - id: create-message
    intent: Send a text message to a subscriber
    question: How do I text a customer from my Shopify store?
  - id: get-message-request
    intent: Look up a message request
    question: Has my text request been processed yet?
  - id: get-sent-message
    intent: Look up a sent text message
    question: Did a customer actually receive the text I sent?
  phrasing_ops: 3
  slug: postscript-messages-api
- baseURL: https://api.postscript.io
  baseurl_source: declared
  description: Create, read, update and delete webhook subscriptions, fetch the Postscript-Signature signing token, retrieve example event payloads and trigger test deliveries.
  name: Postscript Webhooks API
  phrasing_intents:
  - id: create-webhook-subscription
    intent: Subscribe a URL to a webhook event
    question: How do I send a webhook to my own server when a customer opts in?
  - id: list-webhook-subscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my shop?
  - id: delete-webhook-subscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook from being sent to my server?
  - id: get-webhook-subscription
    intent: Get a webhook subscription
    question: What URL and event does a specific webhook subscription use?
  - id: update-webhook-subscription
    intent: Change a webhook subscription's URL
    question: Can I point an existing webhook subscription at a new URL?
  - id: example-event
    intent: See a sample webhook payload
    question: What does a sample webhook payload look like for a given event type?
  - id: get-webhook-signing-token
    intent: Get the webhook signing token
    question: Where do I get the secret used to verify webhook signatures?
  - id: test-shop-webhook
    intent: Send a test webhook to my server
    question: Can I send a test webhook to my callback URL to check it works?
  phrasing_ops: 8
  slug: postscript-webhooks-api
- baseURL: https://api.postscript.io
  baseurl_source: declared
  description: TCPA opt-out and data redaction for a subscriber, addressable by subscriber id, phone, email or Shopify customer id.
  name: Postscript Compliance API
  phrasing_intents:
  - id: redact
    intent: Redact a subscriber's data
    question: How do I erase a subscriber's phone number, email or customer ID from Postscript?
  - id: unsubscribe
    intent: Opt a subscriber out of messaging
    question: How do I opt a subscriber out of Postscript messages?
  phrasing_ops: 2
  slug: postscript-compliance-api
- baseURL: https://api.postscript.io
  baseurl_source: declared
  description: Verify which partner or shop the calling API token resolves to.
  name: Postscript Identity API
  phrasing_intents:
  - id: verify-identity
    intent: Verify my partner identity
    question: How do I confirm my partner identity token works?
  phrasing_ops: 1
  slug: postscript-identity-api
artifact_total: 23
asyncapis:
- description: ''
  name: Postscript Webhooks
  slug: postscript-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/postscript/finops/postscript-finops.yml
  title: ''
  type: FinOps
  url: finops/postscript-finops.yml
- group: other
  href: https://artifacts.apis.io/postscript/capabilities/postscript-capability-edges.yml
  title: Postscript Business Capability Map
  type: CapabilityMap
  url: capabilities/postscript-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postscript/agentic-access/postscript-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postscript-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/postscript/security/postscript-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/postscript-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/postscript/security/postscript-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postscript-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://postscript.io/security
- group: auth
  href: https://artifacts.apis.io/postscript/security/postscript-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postscript-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/postscript/authentication/postscript-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postscript-authentication.yml
- group: design
  href: https://artifacts.apis.io/postscript/conventions/postscript-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postscript-conventions.yml
- group: design
  href: https://artifacts.apis.io/postscript/conformance/postscript-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postscript-conformance.yml
- group: design
  href: https://artifacts.apis.io/postscript/errors/postscript-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/postscript-error-codes.yml
- group: design
  href: https://artifacts.apis.io/postscript/lifecycle/postscript-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postscript-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postscript.io
- group: design
  href: https://artifacts.apis.io/postscript/data-model/postscript-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postscript-data-model.yml
- group: build
  href: https://artifacts.apis.io/postscript/packages/postscript-packages.yml
  title: ''
  type: Packages
  url: packages/postscript-packages.yml
- group: design
  href: https://artifacts.apis.io/postscript/components/postscript-components.yml
  title: ''
  type: Components
  url: components/postscript-components.yml
- group: agent
  href: https://artifacts.apis.io/postscript/mcp/postscript-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/postscript-mcp.yml
- group: build
  href: https://artifacts.apis.io/postscript/mcp/postscript-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/postscript-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/postscript/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postscript/asyncapi/postscript-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postscript-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/postscript/llms/postscript-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postscript-llms.txt
- group: commercial
  href: https://artifacts.apis.io/postscript/plans/postscript-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postscript-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postscript/rate-limits/postscript-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postscript-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/postscript/changelog/postscript-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postscript-changelog.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/postscriptio
- group: company
  title: ''
  type: Website
  url: https://postscript.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.postscript.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.postscript.io
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.postscript.io/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.postscript.io/docs/api-authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.postscript.io/docs/rate-limits
- group: auth
  title: ''
  type: Compliance
  url: https://developers.postscript.io/docs/compliance
- group: docs
  title: ''
  type: APIReference
  url: https://developers.postscript.io/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.postscript.io/changelog
- group: build
  title: ''
  type: SDKs
  url: https://developers.postscript.io/docs/javascript-sdk-api-reference
- group: build
  title: ''
  type: Integrations
  url: https://developers.postscript.io/docs/how-to-use-zapier-with-our-api
- group: commercial
  title: ''
  type: Pricing
  url: https://postscript.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://postscript.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.postscript.io
- group: start
  title: ''
  type: SignUp
  url: https://postscript.io/partners-signup
- group: start
  title: ''
  type: Login
  url: https://app.postscript.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postscript.io/terms-of-service
- group: commercial
  title: ''
  type: APITermsOfService
  url: https://postscript.io/api-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postscript.io/privacy
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.postscript.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/postscript/terms/postscript-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postscript-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postscript/privacy/postscript-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postscript-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/postscript/compliance/postscript-compliance.yml
  title: ''
  type: Attestations
  url: compliance/postscript-compliance.yml
- group: other
  href: https://artifacts.apis.io/postscript/eligibility/postscript-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/postscript-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/postscript/ai-preferences/postscript-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postscript-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postscript/data-license/postscript-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postscript-data-license.yml
created: '2025-01-01'
description: Postscript is an SMS and RCS marketing platform built for Shopify brands, covering list growth, campaign and automation delivery, conversational messaging, AI shopping assistants and TCPA compliance. Its developer surface is the Partner API v2 at api.postscript.io, a twenty-operation REST API authenticated with private API keys, through which partners and enterprise shops read and update SMS subscribers, read opt-in keywords, push custom events into Flow Builder, send promotional, transactional and conversational messages, manage webhook subscriptions for shop and subscriber lifecycle events, and run compliance unsubscribe and redaction operations. A browser JavaScript SDK carries the onsite opt-in popups, the checkout consent checkbox and browse-behaviour event tracking.
finops:
- has_sources: true
  method: derived
  name: Postscript Finops
  primary_unit: short code
  service_category: ''
  slug: postscript-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postscript.png
layout: provider
modified: '2026-08-13'
name: Postscript
nav: Providers
network: true
overview: 'Postscript publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Subscribers API, Events API, Keywords API, and 4 more. Tagged areas include SMS, Marketing, Messaging, E-Commerce, and Shopify.


  The Postscript catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Postscript''s developer surface includes authentication, changelog, documentation, getting-started guide, API reference, pricing, engineering blog, and 44 more developer resources.'
plans:
- name: Postscript Plans Pricing
  plan_count: 6
  slug: postscript-plans-pricing
- name: Postscript Price Estimates
  plan_count: 0
  slug: postscript-price-estimates
random_paper: 35
rate_limits:
- limit_count: 1
  name: Postscript Rate Limits
  slug: postscript-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Postscript API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: postscript-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 20.4
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.66
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 64.0
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/postscript/postscript-2026-06-20T192017.png
security:
- kind: authentication
  name: Postscript Authentication
  slug: postscript-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Postscript Domain Security
  slug: postscript-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postscript Vulnerability Disclosure
  slug: postscript-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Postscript Trust Center
  slug: postscript-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: Subscribe to and verify Postscript webhooks
  slug: postscript-receive-webhooks
  url: https://artifacts.apis.io/postscript/skills/postscript-receive-webhooks.md
- name: Send a custom event into Postscript Flows
  slug: postscript-send-custom-event
  url: https://artifacts.apis.io/postscript/skills/postscript-send-custom-event.md
- name: Send a message to a Postscript subscriber
  slug: postscript-send-message
  url: https://artifacts.apis.io/postscript/skills/postscript-send-message.md
- name: Sync and segment Postscript subscribers
  slug: postscript-sync-subscribers
  url: https://artifacts.apis.io/postscript/skills/postscript-sync-subscribers.md
- name: Honour an opt-out or erasure request in Postscript
  slug: postscript-unsubscribe-and-redact
  url: https://artifacts.apis.io/postscript/skills/postscript-unsubscribe-and-redact.md
slug: postscript
tags:
- SMS
- Marketing
- Messaging
- E-Commerce
- Shopify
- RCS
- Subscribers
- Webhook
- Compliance
website: https://postscript.io
---
