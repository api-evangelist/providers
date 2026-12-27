---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Mailgun Agentic Access
  operation_count: 17
  slug: mailgun-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- description: REST API for verifying email addresses in real time, bulk list validation, and deliverability scoring to reduce bounces and improve sender reputation.
  name: Mailgun Email Validation API
  slug: validate-api
- baseURL: https://api.mailgun.net
  baseurl_source: declared
  description: The Domains API from Mailgun — 2 operation(s) for domains.
  name: Mailgun Domains API
  phrasing_intents:
  - id: listDomains
    intent: List sending domains
    question: Which domains am I sending mail from?
  - id: createDomain
    intent: Add a sending domain
    question: How do I add a new domain for sending mail?
  - id: getDomain
    intent: Get a sending domain
    question: What settings does a particular domain have?
  - id: deleteDomain
    intent: Delete a sending domain
    question: How do I stop sending mail from a domain?
  phrasing_ops: 4
  slug: mailgun-domains-api
- baseURL: https://api.mailgun.net
  baseurl_source: declared
  description: The Events API from Mailgun — 1 operation(s) for events.
  name: Mailgun Events API
  phrasing_intents:
  - id: listEvents
    intent: Query the Mailgun events log
    question: How do I see the delivery events for a domain?
  phrasing_ops: 1
  slug: mailgun-events-api
- baseURL: https://api.mailgun.net
  baseurl_source: declared
  description: The Mailing Lists API from Mailgun — 1 operation(s) for mailing lists.
  name: Mailgun Mailing Lists API
  phrasing_intents:
  - id: listMailingLists
    intent: List mailing lists
    question: Which mailing lists exist on my Mailgun domain?
  - id: createMailingList
    intent: Create a mailing list
    question: How do I create a new email list for subscribers?
  phrasing_ops: 2
  slug: mailgun-mailing-lists-api
- baseURL: https://api.mailgun.net
  baseurl_source: declared
  description: The Messages API from Mailgun — 2 operation(s) for messages.
  name: Mailgun Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send an email via the HTTP API
    question: How do I send a plain-text email through Mailgun?
  - id: sendMimeMessage
    intent: Send a pre-built MIME message
    question: How do I send an email I already built as MIME?
  phrasing_ops: 2
  slug: mailgun-messages-api
- baseURL: https://api.mailgun.net
  baseurl_source: declared
  description: The Routes API from Mailgun — 1 operation(s) for routes.
  name: Mailgun Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List inbound routes
    question: What inbound routes are set up for my Mailgun domain?
  - id: createRoute
    intent: Create an inbound route
    question: How do I route inbound mail to a webhook or address?
  phrasing_ops: 2
  slug: mailgun-routes-api
- baseURL: https://api.mailgun.net
  baseurl_source: declared
  description: The Suppressions API from Mailgun — 3 operation(s) for suppressions.
  name: Mailgun Suppressions API
  phrasing_intents:
  - id: listBounces
    intent: List addresses that bounced
    question: Which email addresses on my domain bounced?
  - id: listUnsubscribes
    intent: List unsubscribed addresses
    question: Who unsubscribed from my emails?
  - id: listComplaints
    intent: List spam complaints
    question: Which addresses complained about my emails?
  phrasing_ops: 3
  slug: mailgun-suppressions-api
- baseURL: https://api.mailgun.net
  baseurl_source: declared
  description: The Webhooks API from Mailgun — 2 operation(s) for webhooks.
  name: Mailgun Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List a domain's webhooks
    question: Which webhooks are set up on my Mailgun domain?
  - id: createWebhook
    intent: Create a webhook for a domain
    question: How do I get Mailgun to send delivery events to my server?
  - id: deleteWebhook
    intent: Delete a domain webhook
    question: How do I stop Mailgun from sending a particular event to my server?
  phrasing_ops: 3
  slug: mailgun-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: Mailgun Domains API
  slug: open-mailgun-domains-api
- collection_type: open
  name: Mailgun Domains Events API
  slug: open-mailgun-events-api
- collection_type: open
  name: Mailgun Domains Mailing Lists API
  slug: open-mailgun-mailing-lists-api
- collection_type: open
  name: Mailgun Domains Messages API
  slug: open-mailgun-messages-api
- collection_type: open
  name: Mailgun Domains Routes API
  slug: open-mailgun-routes-api
- collection_type: open
  name: Mailgun Domains Suppressions API
  slug: open-mailgun-suppressions-api
- collection_type: open
  name: Mailgun Domains Webhooks API
  slug: open-mailgun-webhooks-api
- collection_type: open
  name: Mailgun Webhooks
  slug: open-mailgun-webhooks-asyncapi
- collection_type: open
  name: Mailgun API
  slug: open-mailgun
common:
- group: other
  href: https://artifacts.apis.io/mailgun/capabilities/mailgun-capability-edges.yml
  title: Mailgun Business Capability Map
  type: CapabilityMap
  url: capabilities/mailgun-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailgun/agentic-access/mailgun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailgun-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailgun/security/mailgun-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailgun-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailgun/security/mailgun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailgun-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailgun/authentication/mailgun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailgun-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailgun
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailgun
- group: company
  title: ''
  type: Website
  url: https://www.mailgun.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.mailgun.com/
- group: start
  title: ''
  type: Signup
  url: https://signup.mailgun.com/new/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailgun.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.mailgun.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mailgun.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/mailgun/compliance/mailgun-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mailgun-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailgun/mailgun-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailgun/mailgun-mcp-server
created: '2026-05-11'
description: Mailgun (by Sinch) is a transactional email API service for developers to send, receive, validate, and track emails at scale. The platform provides SMTP and HTTP APIs for sending email, inbound message routing, deliverability analytics, suppression management, and email validation with regional endpoints for US and EU data residency.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailgun.png
layout: provider
modified: '2026-05-30'
name: Mailgun
nav: Providers
network: true
overview: 'Mailgun publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Domains API, Events API, Mailing Lists API, and 5 more. Tagged areas include Email, Transactional Email, SMTP, Email Verification, and Email Delivery.


  The Mailgun catalog on APIs.io includes 1 Spectral governance ruleset.


  Mailgun''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, and 11 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Mailgun API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: mailgun-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 47.7
    developer_ergonomics: 38.8
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailgun/mailgun-2026-06-20T184856.png
security:
- kind: authentication
  name: Mailgun Authentication
  slug: mailgun-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mailgun Domain Security
  slug: mailgun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mailgun Trust Center
  slug: mailgun-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: mailgun
tags:
- Email
- Transactional Email
- SMTP
- Email Verification
- Email Delivery
- Messaging
website: https://www.mailgun.com
---
