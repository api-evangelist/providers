---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    operation_distinctiveness: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HipChat REST API v2 was the primary developer surface for the team chat platform, exposing rooms, users, messages, notifications, emoticons, OAuth sessions, add-on capabilities, and webhook manage
  name: HipChat REST API v2
  slug: hipchat-rest-api-v2
- description: 'Event-driven webhook delivery from HipChat rooms. Webhooks could be registered via the REST API or declared in an add-on descriptor. Each delivery included a JWT-signed signed_request query parameter '
  name: HipChat Webhooks API
  slug: hipchat-webhooks-api
artifact_total: 23
asyncapis:
- description: Event-driven webhook deliveries from Atlassian's discontinued HipChat platform. Every webhook POST included a `signed_request` query parameter containing a JWT that the receiver was expected to verify
  name: HipChat Webhooks API
  slug: hipchat-webhooks-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/hipchat/plans/hipchat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hipchat-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.atlassian.com/
- group: auth
  href: https://artifacts.apis.io/hipchat/security/hipchat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hipchat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hipchat/security/hipchat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hipchat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hipchat/security/hipchat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hipchat-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.atlassian.com/server/hipchat/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.atlassian.com/server/hipchat/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hipchat
- group: company
  title: Atlassian-Slack partnership announcement (July 26, 2018)
  type: Blog
  url: https://www.atlassian.com/blog/announcements/new-atlassian-slack-partnership
- group: other
  title: HipChat → Slack migration (sunset February 15, 2019)
  type: Sunset
  url: https://www.atlassian.com/migration/move-from-hipchat-to-slack
- group: build
  title: Atlassian + Slack partnership
  type: Integrations
  url: https://www.atlassian.com/partnerships/slack
- group: commercial
  href: https://artifacts.apis.io/hipchat/plans/hipchat-plans-pricing.yml
  title: Historical pricing (no longer in market)
  type: Pricing
  url: plans/hipchat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hipchat/rate-limits/hipchat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hipchat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hipchat/finops/hipchat-finops.yml
  title: Historical FinOps record (no longer billable)
  type: FinOps
  url: finops/hipchat-finops.yml
- group: operate
  href: https://artifacts.apis.io/hipchat/deprecation/hipchat-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/hipchat-deprecation-policy.yml
created: 2024-01-01 00:00:00+00:00
deprecated: true
deprecated_note: HipChat has been discontinued. Retained for historical reference.
description: HipChat was Atlassian's team chat platform, providing persistent group chat, video, file sharing, and an extensive integration ecosystem. Atlassian discontinued HipChat Cloud, Stride, HipChat Server, and HipChat Data Center on February 15, 2019 after selling the IP to Slack in July 2018 and committing to a joint migration path for customers. This profile preserves the historical API surface (REST API v2, Webhooks, Connect add-on framework) for archival and migration-pattern research; no live endpoints remain.
examples:
- key_count: 13
  name: HipChat Room Example
  slug: hipchat-room-example
- key_count: 4
  name: HipChat Room Message Webhook Example
  slug: hipchat-room-message-webhook-example
- key_count: 2
  name: HipChat Send Notification Example
  slug: hipchat-send-notification-example
- key_count: 15
  name: HipChat User Example
  slug: hipchat-user-example
finops:
- has_sources: false
  method: generated
  name: HipChat Finops
  primary_unit: ''
  service_category: ''
  slug: hipchat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hipchat.png
json_schemas:
- name: HipChat Message
  property_count: 10
  slug: hipchat-message
- name: HipChat Room
  property_count: 13
  slug: hipchat-room
- name: HipChat User
  property_count: 15
  slug: hipchat-user
- name: HipChat Webhook
  property_count: 7
  slug: hipchat-webhook
json_structures:
- name: HipChat Message Structure
  property_count: 8
  slug: hipchat-message-structure
- name: HipChat Room Structure
  property_count: 11
  slug: hipchat-room-structure
jsonld:
- class_count: 27
  name: Hipchat Context
  property_count: 12
  slug: hipchat-context
layout: provider
modified: '2026-05-23'
name: HipChat
nav: Providers
network: true
overview: 'HipChat is listed with 2 APIs on the [APIs.io](https://apis.io/) network: REST API v2 and Webhooks API. Tagged areas include Chat, Messaging, Collaboration, Team Communication, and Sunset.


  The HipChat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  HipChat''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: HipChat Plans Pricing
  plan_count: 4
  slug: hipchat-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: HipChat Rate Limits
  slug: hipchat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: HipChat — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: hipchat-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: HipChat — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hipchat-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: HipChat — rest api rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 4
  slug: hipchat-rest-api-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.5
    catalog_earned_first_party: 0.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hipchat/hipchat-2026-06-20T182747.png
security:
- kind: domain-security
  name: HipChat Domain Security
  slug: hipchat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HipChat Vulnerability Disclosure
  slug: hipchat-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: HipChat Trust Center
  slug: hipchat-trust-center
  summary_line: FedRAMP
slug: hipchat
tags:
- Chat
- Messaging
- Collaboration
- Team Communication
- Sunset
- Historical
- Atlassian
- Webhook
- Defunct
website: https://www.atlassian.com/
---
