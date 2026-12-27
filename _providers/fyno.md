---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Fyno Agentic Access
  operation_count: 23
  slug: fyno-agentic-access
  summary_line: 23 operations · 20 acting
api_count: 1
apis:
- description: REST API for creating, reading, updating, and deleting user profiles within the Fyno platform. Supports adding and updating channel-specific destination data, merging user profiles, and managing chann
  name: Fyno User Profiles API
  slug: user-profiles
- description: REST API for managing user notification preferences and subscription settings. Allows retrieval and updates of per-user channel preferences and opt-in/opt-out controls for notification categories.
  name: Fyno User Subscriptions API
  slug: user-subscriptions
- description: 'REST API for managing the global suppression list to prevent unwanted notifications from being sent to specific users. Supports fetching the list, adding users to suppression, and removing suppressed '
  name: Fyno Suppression List API
  slug: suppression-list
- description: 'OTP and TOTP-based verification API for authenticating users via SMS, email, or authenticator apps. Bundled with Growth and above plans at no additional cost. Supports mobile SDKs for iOS (Swift) and '
  name: Fyno Verify API
  slug: verify
- baseURL: https://api.fyno.io/v1
  baseurl_source: declared
  description: The Fire an Event API from Fyno — 2 operation(s) for fire an event.
  name: Fyno Fire an Event API
  slug: fyno-fire-an-event-api
- baseURL: https://api.fyno.io/v1
  baseurl_source: declared
  description: The Fyno Verify API from Fyno — 1 operation(s) for fyno verify.
  name: Fyno Verify API
  slug: fyno-fyno-verify-api
- baseURL: https://api.fyno.io/v1
  baseurl_source: declared
  description: The Manage User Profiles API from Fyno — 6 operation(s) for manage user profiles.
  name: Fyno Manage User Profiles API
  slug: fyno-manage-user-profiles-api
- baseURL: https://api.fyno.io/v1
  baseurl_source: declared
  description: The Manage User Subscriptions & Preferences API from Fyno — 2 operation(s) for manage user subscriptions & preferences.
  name: Fyno Manage User Subscriptions & Preferences API
  slug: fyno-manage-user-subscriptions-preferences-api
- baseURL: https://api.fyno.io/v1
  baseurl_source: declared
  description: The Suppression List API from Fyno — 1 operation(s) for suppression list.
  name: Fyno Suppression List API
  slug: fyno-suppression-list-api
- baseURL: https://api.fyno.io/v1
  baseurl_source: declared
  description: The User Properties API from Fyno — 7 operation(s) for user properties.
  name: Fyno User Properties API
  slug: fyno-user-properties-api
artifact_total: 37
collections:
- collection_type: postman
  name: Fyno Rest Fire an Event API
  slug: postman-fyno-fire-an-event-api
- collection_type: postman
  name: Fyno Rest Fire an Event Fyno Verify API
  slug: postman-fyno-fyno-verify-api
- collection_type: postman
  name: Fyno Rest Fire an Event Manage User Profiles API
  slug: postman-fyno-manage-user-profiles-api
- collection_type: postman
  name: Fyno Rest Fire an Event Manage User Subscriptions & Preferences API
  slug: postman-fyno-manage-user-subscriptions-preferences-api
- collection_type: postman
  name: Fyno Rest Fire an Event Suppression List API
  slug: postman-fyno-suppression-list-api
- collection_type: postman
  name: Fyno Rest Fire an Event User Properties API
  slug: postman-fyno-user-properties-api
- collection_type: open
  name: Fyno Rest Fire an Event API
  slug: open-fyno-fire-an-event-api
- collection_type: open
  name: Fyno Rest Fire an Event Fyno Verify API
  slug: open-fyno-fyno-verify-api
- collection_type: open
  name: Fyno Rest Fire an Event Manage User Profiles API
  slug: open-fyno-manage-user-profiles-api
- collection_type: open
  name: Fyno Rest Fire an Event Manage User Subscriptions & Preferences API
  slug: open-fyno-manage-user-subscriptions-preferences-api
- collection_type: open
  name: Fyno Rest Fire an Event Suppression List API
  slug: open-fyno-suppression-list-api
- collection_type: open
  name: Fyno Rest Fire an Event User Properties API
  slug: open-fyno-user-properties-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fyno/overview
- group: agent
  href: https://artifacts.apis.io/fyno/agentic-access/fyno-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fyno-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fyno/security/fyno-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fyno-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fyno/security/fyno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fyno-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fyno/authentication/fyno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fyno-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fyno.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fyno.io/docs/home
- group: docs
  title: ''
  type: APIReference
  url: https://fyno.io/docs/api-reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fynoio
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/fyno-io
- group: other
  title: ''
  type: X
  url: https://x.com/fynohq
- group: company
  title: ''
  type: Blog
  url: https://fyno.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fyno.io/ratecard
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fyno.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://fyno.io/docs/release-notes
- group: commercial
  href: https://artifacts.apis.io/fyno/plans/fyno-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fyno-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fyno/rate-limits/fyno-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fyno-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fyno/finops/fyno-finops.yml
  title: ''
  type: FinOps
  url: finops/fyno-finops.yml
- group: design
  href: https://artifacts.apis.io/fyno/vocabulary/fyno-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fyno-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fyno/json-ld/fyno-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/fyno-context.jsonld
- group: other
  href: https://artifacts.apis.io/fyno/compliance/fyno-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fyno-compliance.yml
created: '2026-06-12'
description: Fyno is a notification routing and orchestration platform that provides a single unified REST API for sending and managing notifications across 10+ communication channels including email, SMS, push, WhatsApp, in-app, RCS, voice, and iMessage. Engineering teams integrate once to gain access to 100+ pre-built provider integrations, a no-code workflow builder, and an advanced routing engine with automated throttling. The platform provides detailed analytics, delivery tracking, user profile management, suppression lists, and campaign management capabilities with a 99.99% uptime SLA. Fyno also includes Fyno Verify (OTP/TOTP authentication) and Fyno Shorty (URL shortener) as bundled services.
examples:
- key_count: 4
  name: Fyno Bulk Notify Example
  slug: fyno-bulk-notify-example
- key_count: 4
  name: Fyno Create User Profile Example
  slug: fyno-create-user-profile-example
- key_count: 4
  name: Fyno Notify Single User Example
  slug: fyno-notify-single-user-example
- key_count: 4
  name: Fyno Notify With Explicit Channels Example
  slug: fyno-notify-with-explicit-channels-example
finops:
- has_sources: false
  method: generated
  name: Fyno Finops
  primary_unit: ''
  service_category: ''
  slug: fyno-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fyno.png
json_schemas:
- name: Fyno Notification Event
  property_count: 6
  slug: fyno-notification-event
- name: Fyno User Profile
  property_count: 5
  slug: fyno-user-profile
jsonld:
- class_count: 0
  name: Fyno Context
  property_count: 26
  slug: fyno-context
layout: provider
modified: '2026-09-16'
name: Fyno
nav: Providers
network: true
overview: 'Fyno publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Fire an Event API, Verify API, Manage User Profiles API, and 7 more. Tagged areas include Notification, Messaging, Communications, Push Notifications, and Email.


  The Fyno catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fyno''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, changelog, and 15 more developer resources.'
plans:
- name: Fyno Plans Pricing
  plan_count: 5
  slug: fyno-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 6
  name: Fyno Rate Limits
  slug: fyno-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fyno — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fyno-jsonschema-spectral-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 20.4
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.05
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 77.8
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/fyno/fyno-2026-06-20T181627.png
security:
- kind: authentication
  name: Fyno Authentication
  slug: fyno-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fyno Domain Security
  slug: fyno-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fyno Trust Center
  slug: fyno-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: fyno
tags:
- Notification
- Messaging
- Communications
- Push Notifications
- Email
- SMS
- WhatsApp
- In-App
- Orchestration
- Multi-Channel
website: https://fyno.io/
---
