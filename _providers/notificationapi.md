---
access_model:
  confidence: medium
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
  - security
  - '{''url'': ''https://www.notificationapi.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.pingram.io/ — a different registrable domain (notificationapi.com -> pingram.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: NotificationAPI Agentic Access
  operation_count: 12
  slug: notificationapi-agentic-access
  summary_line: 12 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.notificationapi.com/{clientId}
  baseurl_source: declared
  description: Read and update a user's in-app (INAPP_WEB) notifications.
  name: NotificationAPI In-App Inbox API
  slug: notificationapi-in-app-inbox-api
- baseURL: https://api.notificationapi.com/{clientId}
  baseurl_source: declared
  description: Query delivery and event logs.
  name: NotificationAPI Logs API
  slug: notificationapi-logs-api
- baseURL: https://api.notificationapi.com/{clientId}
  baseurl_source: declared
  description: Configure notifications and their subNotifications.
  name: NotificationAPI Notifications API
  slug: notificationapi-notifications-api
- baseURL: https://api.notificationapi.com/{clientId}
  baseurl_source: declared
  description: Update or delete scheduled notifications.
  name: NotificationAPI Schedule API
  slug: notificationapi-schedule-api
- baseURL: https://api.notificationapi.com/{clientId}
  baseurl_source: declared
  description: Send and retract notifications across channels.
  name: NotificationAPI Send API
  slug: notificationapi-send-api
- baseURL: https://api.notificationapi.com/{clientId}
  baseurl_source: declared
  description: Read and write per-user channel and opt-out preferences.
  name: NotificationAPI User Preferences API
  slug: notificationapi-user-preferences-api
- baseURL: https://api.notificationapi.com/{clientId}
  baseurl_source: declared
  description: Identify and manage the users you notify.
  name: NotificationAPI Users API
  slug: notificationapi-users-api
artifact_total: 22
collections:
- collection_type: open
  name: NotificationAPI REST In-App Inbox API
  slug: open-notificationapi-in-app-inbox-api
- collection_type: open
  name: NotificationAPI REST In-App Inbox Logs API
  slug: open-notificationapi-logs-api
- collection_type: open
  name: NotificationAPI REST In-App Inbox Notifications API
  slug: open-notificationapi-notifications-api
- collection_type: open
  name: NotificationAPI REST In-App Inbox Schedule API
  slug: open-notificationapi-schedule-api
- collection_type: open
  name: NotificationAPI REST In-App Inbox Send API
  slug: open-notificationapi-send-api
- collection_type: open
  name: NotificationAPI REST In-App Inbox User Preferences API
  slug: open-notificationapi-user-preferences-api
- collection_type: open
  name: NotificationAPI REST In-App Inbox Users API
  slug: open-notificationapi-users-api
- collection_type: open
  name: NotificationAPI REST API
  slug: open-notificationapi
common:
- group: agent
  href: https://artifacts.apis.io/notificationapi/agentic-access/notificationapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notificationapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/notificationapi/security/notificationapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notificationapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/notificationapi/authentication/notificationapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notificationapi-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pingram.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notificationapi-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/notificationapi
- group: company
  title: ''
  type: Website
  url: https://www.notificationapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.notificationapi.com
- group: commercial
  href: https://artifacts.apis.io/notificationapi/plans/notificationapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notificationapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/notificationapi/rate-limits/notificationapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notificationapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/notificationapi/finops/notificationapi-finops.yml
  title: ''
  type: FinOps
  url: finops/notificationapi-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.notificationapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://notificationapi.com/.well-known/agent-skills/index.json
created: '2026-07-01'
description: NotificationAPI is notifications infrastructure for developers. A single REST API and drop-in in-app inbox component send multi-channel notifications - email, SMS, mobile and web push, in-app inbox, automated voice call, and Slack - while managing user identities, per-user preferences and opt-outs, templates, scheduling, and delivery logs. All calls are scoped to a clientId and authenticated with HTTP Basic auth.
finops:
- has_sources: true
  method: generated
  name: NotificationAPI Finops
  primary_unit: ''
  service_category: Developer Tools and Messaging
  slug: notificationapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/notificationapi.png
layout: provider
modified: '2026-07-01'
name: NotificationAPI
nav: Providers
network: true
overview: 'NotificationAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including In-App Inbox API, Logs API, Notifications API, and 4 more. Tagged areas include Notification, Messaging, Email, SMS, and Push.


  The NotificationAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  NotificationAPI''s developer surface includes authentication, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: NotificationAPI Plans Pricing
  plan_count: 4
  slug: notificationapi-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: NotificationAPI Rate Limits
  slug: notificationapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: NotificationAPI API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 1
  slug: notificationapi-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/notificationapi/notificationapi-2026-08-07T185548.png
security:
- kind: authentication
  name: NotificationAPI Authentication
  slug: notificationapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NotificationAPI Domain Security
  slug: notificationapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notificationapi
tags:
- Notification
- Messaging
- Email
- SMS
- Push
- In-App Inbox
website: https://www.notificationapi.com/
---
