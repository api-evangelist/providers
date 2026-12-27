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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: MoveMentors Agentic Access
  operation_count: 34
  slug: movementors-com-agentic-access
  summary_line: 34 operations · 14 acting
api_count: 1
apis:
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Auth API from MoveMentors — 3 operation(s) for auth.
  name: MoveMentors Auth API
  slug: movementors-com-auth-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Bookings API from MoveMentors — 3 operation(s) for bookings.
  name: MoveMentors Bookings API
  slug: movementors-com-bookings-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Classes API from MoveMentors — 1 operation(s) for classes.
  name: MoveMentors Classes API
  slug: movementors-com-classes-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Notifications API from MoveMentors — 1 operation(s) for notifications.
  name: MoveMentors Notifications API
  slug: movementors-com-notifications-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Public API from MoveMentors — 3 operation(s) for public.
  name: MoveMentors Public API
  slug: movementors-com-public-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: Versioned, read-only, unauthenticated endpoints for agents and integrators.
  name: MoveMentors Public API v1 API
  slug: movementors-com-public-api-v1-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Push API from MoveMentors — 1 operation(s) for push.
  name: MoveMentors Push API
  slug: movementors-com-push-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Reviews API from MoveMentors — 1 operation(s) for reviews.
  name: MoveMentors Reviews API
  slug: movementors-com-reviews-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Search API from MoveMentors — 2 operation(s) for search.
  name: MoveMentors Search API
  slug: movementors-com-search-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Settings API from MoveMentors — 3 operation(s) for settings.
  name: MoveMentors Settings API
  slug: movementors-com-settings-api
- baseURL: https://movementors.com
  baseurl_source: declared
  description: The Upload API from MoveMentors — 2 operation(s) for upload.
  name: MoveMentors Upload API
  slug: movementors-com-upload-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/movementors-com/capabilities/movementors-com-capability-edges.yml
  title: MoveMentors Business Capability Map
  type: CapabilityMap
  url: capabilities/movementors-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/movementors-com/agentic-access/movementors-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/movementors-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/movementors-com/plans/movementors-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/movementors-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/movementors-com/rules/movementors-com-rules.yml
  title: ''
  type: Spectral
  url: rules/movementors-com-rules.yml
- group: design
  href: https://artifacts.apis.io/movementors-com/json-ld/movementors-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/movementors-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/movementors-com/vocabulary/movementors-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/movementors-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/movementors-com/data-model/movementors-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/movementors-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/movementors-com/errors/movementors-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/movementors-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/movementors-com/conformance/movementors-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/movementors-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/movementors-com/llms/movementors-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/movementors-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/movementors-com/well-known/movementors-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/movementors-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/movementors-com/hosts/movementors-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/movementors-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/movementors-com/vendors/movementors-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/movementors-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://movementors.com/terms
- group: operate
  title: ''
  type: Support
  url: https://movementors.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://movementors.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://movementors.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://movementors.com/press
- group: start
  title: ''
  type: Login
  url: https://movementors.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://movementors.com/help/getting-started/welcome-to-movementors
- group: docs
  title: ''
  type: APIReference
  url: https://movementors.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoveMentors
- group: auth
  href: https://artifacts.apis.io/movementors-com/authentication/movementors-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/movementors-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/movementors-com/security/movementors-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movementors-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://movementors.com/
created: '2026-11-18'
description: MoveMentors is a booking platform for independent yoga, pilates, barre, boxing, and other movement teachers and small studios. Founded in 2026 by Julien de Bats in Aruba, it offers free starter plans and paid subscriptions for teachers ($9.99/mo) and studios ($49/mo) with no commission on bookings. The service supports multiple languages, Stripe payments, and tools like class packs, promotions, and reminders.
image: https://movementors.com/opengraph-image
json_schemas:
- name: Booking
  property_count: 10
  slug: movementors-com-booking
- name: Notification
  property_count: 7
  slug: movementors-com-notification
- name: PublicMentor
  property_count: 11
  slug: movementors-com-public-mentor
- name: PublicStudio
  property_count: 10
  slug: movementors-com-public-studio
- name: Review
  property_count: 8
  slug: movementors-com-review
- name: User
  property_count: 10
  slug: movementors-com-user
jsonld:
- class_count: 8
  name: Movementors Com Context
  property_count: 46
  slug: movementors-com-context
layout: provider
modified: '2026-11-18'
name: MoveMentors
nav: Providers
network: true
overview: 'MoveMentors publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Bookings API, Classes API, and 8 more. Tagged areas include Wellness, Booking, Yoga, Pilates, and Independent.


  The MoveMentors catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MoveMentors'' developer surface includes support, pricing, getting-started guide, API reference, authentication, and 20 more developer resources.'
plans:
- name: MoveMentors Plans Pricing
  plan_count: 6
  slug: movementors-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: MoveMentors API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: movementors-com-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 34.9
    discoverability: 85.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MoveMentors Authentication
  slug: movementors-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MoveMentors Domain Security
  slug: movementors-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: movementors-com
tags:
- Wellness
- Booking
- Yoga
- Pilates
- Independent
website: https://movementors.com/
---
