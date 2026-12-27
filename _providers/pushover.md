---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Pushover Agentic Access
  operation_count: 6
  slug: pushover-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: Real-time client API for Pushover. Combines a WebSocket channel at wss://client.pushover.net/push that streams single-byte control frames (`#` keepalive, `!` new message, `R` reload, `E` permanent err
  name: Pushover Open Client API
  slug: open-client-api
- baseURL: https://api.pushover.net/1
  baseurl_source: declared
  description: The Apps API from Pushover — 1 operation(s) for apps.
  name: Pushover Apps API
  phrasing_intents:
  - id: getAppLimits
    intent: Check an application's rate limit status
    question: How many Pushover messages can my app send per second?
  phrasing_ops: 1
  slug: pushover-apps-api
- baseURL: https://api.pushover.net/1
  baseurl_source: declared
  description: The Messages.json API from Pushover — 1 operation(s) for messages.json.
  name: Pushover Messages.json API
  phrasing_intents:
  - id: sendMessage
    intent: Send a push notification
    question: How do I send a push notification to a user's phone?
  phrasing_ops: 1
  slug: pushover-messages-json-api
- baseURL: https://api.pushover.net/1
  baseurl_source: declared
  description: The Receipts API from Pushover — 2 operation(s) for receipts.
  name: Pushover Receipts API
  phrasing_intents:
  - id: getReceipt
    intent: Check the status of an emergency message receipt
    question: Has the emergency message I sent been acknowledged yet?
  - id: cancelReceipt
    intent: Cancel an emergency message receipt
    question: Can I cancel an emergency message receipt after it's been sent?
  phrasing_ops: 2
  slug: pushover-receipts-api
- baseURL: https://api.pushover.net/1
  baseurl_source: declared
  description: The Sounds.json API from Pushover — 1 operation(s) for sounds.json.
  name: Pushover Sounds.json API
  phrasing_intents:
  - id: listSounds
    intent: List Pushover sounds
    question: Which sounds can I choose for a Pushover notification?
  phrasing_ops: 1
  slug: pushover-sounds-json-api
- baseURL: https://api.pushover.net/1
  baseurl_source: declared
  description: The Users API from Pushover — 1 operation(s) for users.
  name: Pushover Users API
  phrasing_intents:
  - id: validateUser
    intent: Check whether a user or group key is valid
    question: Is a user key still valid for Pushover?
  phrasing_ops: 1
  slug: pushover-users-api
artifact_total: 16
collections:
- collection_type: open
  name: Pushover Message Apps API
  slug: open-pushover-apps-api
- collection_type: open
  name: Pushover Open Client API
  slug: open-pushover-asyncapi
- collection_type: open
  name: Pushover Message Apps Messages.json API
  slug: open-pushover-messages-json-api
- collection_type: open
  name: Pushover Message Apps Receipts API
  slug: open-pushover-receipts-api
- collection_type: open
  name: Pushover Message Apps Sounds.json API
  slug: open-pushover-sounds-json-api
- collection_type: open
  name: Pushover Message Apps Users API
  slug: open-pushover-users-api
- collection_type: open
  name: Pushover Message API
  slug: open-pushover
common:
- group: other
  href: https://artifacts.apis.io/pushover/capabilities/pushover-capability-edges.yml
  title: Pushover Business Capability Map
  type: CapabilityMap
  url: capabilities/pushover-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pushover/agentic-access/pushover-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pushover-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pushover/security/pushover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pushover-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pushoverapp
- group: company
  title: ''
  type: Website
  url: https://pushover.net
- group: docs
  title: ''
  type: Documentation
  url: https://pushover.net/api
- group: commercial
  title: ''
  type: Pricing
  url: https://pushover.net/pricing
- group: start
  title: ''
  type: Signup
  url: https://pushover.net/signup
- group: operate
  title: ''
  type: FAQ
  url: https://pushover.net/faq
- group: operate
  title: ''
  type: Support
  url: https://pushover.net/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pushover.net
- group: company
  title: ''
  type: Blog
  url: https://blog.pushover.net/rss
created: '2026-05-11'
description: Pushover is a simple push notification service that delivers real-time notifications to phones, tablets, desktops, and watches from servers, scripts, and applications. The Pushover Message API accepts HTTPS POSTs with an application token and user/group key to send formatted messages with priorities, sounds, images, and supplementary URLs. Additional APIs exist for groups, subscriptions, licensing, receipts, and Open Client.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pushover.png
layout: provider
modified: '2026-05-30'
name: Pushover
nav: Providers
network: true
overview: 'Pushover publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Open Client API, Apps API, Messages.json API, and 3 more. Tagged areas include Notification, Push Notifications, Messaging, Alerts, and Monitoring.


  The Pushover catalog on APIs.io includes 1 Spectral governance ruleset.


  Pushover''s developer surface includes documentation, pricing, signup flow, FAQ, support, engineering blog, and 6 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Pushover API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: pushover-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 47.9
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pushover/pushover-2026-06-20T192319.png
security:
- kind: domain-security
  name: Pushover Domain Security
  slug: pushover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pushover
tags:
- Notification
- Push Notifications
- Messaging
- Alerts
- Monitoring
website: https://pushover.net
---
