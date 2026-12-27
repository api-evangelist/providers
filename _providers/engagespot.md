---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Engagespot REST API enables sending multi-channel notifications to users, listing and deleting notification records, managing user accounts and preferences, triggering and canceling notification w
  name: Engagespot Notifications API
  slug: notifications-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/engagespot/security/engagespot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engagespot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engagespot.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.engagespot.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Engagespot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/engagespot-co
- group: other
  title: ''
  type: X
  url: https://x.com/engagespot
- group: company
  title: ''
  type: Blog
  url: https://engagespot.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://engagespot.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://engagespot.statuspage.io/
- group: commercial
  href: https://artifacts.apis.io/engagespot/plans/engagespot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engagespot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/engagespot/rate-limits/engagespot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/engagespot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/engagespot/finops/engagespot-finops.yml
  title: ''
  type: FinOps
  url: finops/engagespot-finops.yml
created: '2026-06-12'
description: Engagespot is a notification infrastructure platform that provides developers with a unified REST API to send multi-channel notifications including in-app, email, web push, mobile push, SMS, WhatsApp, Slack, Discord, and webhooks from a single integration. The platform includes a pre-built customizable in-app notification inbox, a visual workflow editor for complex messaging logic, and a fine-grained user preference management system. Engagespot handles over 850 million monthly notifications and 3.7 billion API requests with 99.98% uptime, supporting data residency in both US and EU regions. Teams can manage notification templates, monitor delivery logs, and connect to third-party providers such as SendGrid, AWS SES, Firebase, Twilio, and APNS through a centralized dashboard.
finops:
- has_sources: false
  method: generated
  name: Engagespot Finops
  primary_unit: ''
  service_category: ''
  slug: engagespot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/engagespot.png
jsonld:
- class_count: 15
  name: Engagespot Context
  property_count: 7
  slug: engagespot-context
layout: provider
modified: '2026-06-12'
name: Engagespot
nav: Providers
network: true
overview: 'Engagespot is listed with 1 API on the [APIs.io](https://apis.io/) network: Notifications API. Tagged areas include Notification, In-App Notifications, Push Notifications, Email, and SMS.


  The Engagespot catalog on APIs.io includes 1 JSON-LD context.


  Engagespot''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Engagespot Plans Pricing
  plan_count: 3
  slug: engagespot-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Engagespot Rate Limits
  slug: engagespot-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 20.4
      score: 4.9
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/engagespot/engagespot-2026-06-20T180716.png
security:
- kind: domain-security
  name: Engagespot Domain Security
  slug: engagespot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: engagespot
tags:
- Notification
- In-App Notifications
- Push Notifications
- Email
- SMS
- Multi-Channel
- Messaging
- Developer Tools
- Notification Infrastructure
website: https://engagespot.co/
---
