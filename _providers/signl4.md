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
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 18.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SIGNL4 Agentic Access
  operation_count: 2
  slug: signl4-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Simple HTTPS webhook endpoint for triggering mobile alerts in SIGNL4 from any monitoring, ITSM, or IoT tool. Accepts JSON payloads with Title and Message fields plus optional X-S4 control parameters f
  name: SIGNL4 Inbound Webhook API
  slug: inbound-webhook
- description: RESTful API for programmatic alert lifecycle management including creating events, acknowledging or closing alerts, annotating alerts, and retrieving team data. Authentication is via X-S4-Api-Key head
  name: SIGNL4 REST API
  slug: rest-api
- baseURL: https://connect.signl4.com/webhook
  baseurl_source: declared
  description: The Events API from SIGNL4 — 1 operation(s) for events.
  name: SIGNL4 Events API
  phrasing_intents:
  - id: createEvent
    intent: Raise an event that triggers a mobile alert
    question: How do I send an alert to a team through its webhook?
  phrasing_ops: 1
  slug: signl4-events-api
- baseURL: https://connect.signl4.com/webhook
  baseurl_source: declared
  description: The Webhook API from SIGNL4 — 1 operation(s) for webhook.
  name: SIGNL4 Webhook API
  phrasing_intents:
  - id: triggerWebhookAlert
    intent: Send a mobile alert via webhook
    question: How do I send a mobile alert to a team using its webhook secret?
  phrasing_ops: 1
  slug: signl4-webhook-api
artifact_total: 12
collections:
- collection_type: open
  name: SIGNL4 Webhook and REST Events API
  slug: open-signl4-events-api
- collection_type: open
  name: SIGNL4 and REST Events Webhook API
  slug: open-signl4-webhook-api
- collection_type: open
  name: SIGNL4 Webhook and REST API
  slug: open-signl4
common:
- group: other
  href: https://artifacts.apis.io/signl4/capabilities/signl4-capability-edges.yml
  title: SIGNL4 Business Capability Map
  type: CapabilityMap
  url: capabilities/signl4-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signl4/agentic-access/signl4-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signl4-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signl4/security/signl4-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signl4-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signl4/security/signl4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signl4-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signl4/authentication/signl4-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signl4-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signl4
- group: company
  title: ''
  type: Website
  url: https://www.signl4.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signl4.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signl4.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://account.signl4.com/register
- group: operate
  title: ''
  type: Support
  url: https://support.signl4.com
- group: company
  title: ''
  type: Blog
  url: https://www.signl4.com/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/signl4
created: '2026-05-11'
description: SIGNL4 is a mobile alerting and on-call duty management service that transforms emails, webhooks, and IoT events into reliable push, SMS, and voice alerts with acknowledgement tracking, escalation, and team on-call scheduling. The platform provides both an inbound webhook for sending alerts and a REST API for managing alerts, statuses, annotations, and team data. Authentication uses a team or webhook secret embedded in the URL path or supplied via the X-S4-Api-Key header.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signl4.png
layout: provider
modified: '2026-05-11'
name: SIGNL4
nav: Providers
network: true
overview: 'SIGNL4 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Events API, Webhook API, and 2 more. Tagged areas include Alerting, Incident Management, On-Call, Mobile Alerts, and Notification.


  The SIGNL4 catalog on APIs.io includes 1 Spectral governance ruleset.


  SIGNL4''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, GitHub presence, and 6 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SIGNL4 API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: signl4-rules
score:
  band: thin
  composite: 35.7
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
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/signl4/signl4-2026-06-20T193912.png
security:
- kind: authentication
  name: SIGNL4 Authentication
  slug: signl4-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SIGNL4 Domain Security
  slug: signl4-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: SIGNL4 Trust Center
  slug: signl4-trust-center
  summary_line: ISO 27001, GDPR
slug: signl4
tags:
- Alerting
- Incident Management
- On-Call
- Mobile Alerts
- Notification
- DevOps
- IT Operations
- Monitoring
website: https://www.signl4.com
---
