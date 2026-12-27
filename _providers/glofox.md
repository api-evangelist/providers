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
    agent_skills: partial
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Access, create, and edit member records - the central pivot of the Glofox data model, spanning leads, active members, and ex-members (soft-deleted via an active flag rather than hard-deleted). The doc
  name: Glofox Members API
  slug: glofox-members-api
- description: Manage Plans (the terms, duration, and pricing of a service offering), a member's Membership against a given Plan, and Credits - the units of value a member redeems to book Classes, Appointments, or F
  name: Glofox Memberships, Plans & Credits API
  slug: glofox-memberships-plans-credits-api
- description: Scheduled Events - classes, appointments, and facility slots - with capacity and attendance tracking that members book against within a given Location/Branch.
  name: Glofox Classes & Events API
  slug: glofox-classes-events-api
- description: Create and manage a member's booking - the record of intent to attend a scheduled Event - governed by available Credits and Event capacity. Documented end to end in the portal's "Book" integration flo
  name: Glofox Bookings API
  slug: glofox-bookings-api
- description: 'Purchase products and plans and process payments through the Payment Collector flow - a hosted, domain-authorized iframe kept out of direct API credential exposure - covering transaction handling for '
  name: Glofox Payments & Purchases API
  slug: glofox-payments-purchases-api
- description: Capture prospective members as leads and convert them into paying members through the "Lead Sale" integration flow documented in the developer portal.
  name: Glofox Leads API
  slug: glofox-leads-api
- description: Locations/Branches are the physical studios or gyms that contextualize Plans, Events, and Bookings. Every API request is scoped to a branch via the required x-glofox-branch-id header.
  name: Glofox Branches (Locations) API
  slug: glofox-branches-locations-api
- description: Outbound change-data-capture webhooks - an HMAC-SHA256-signed Member Webhook (MEMBER_CREATED, MEMBER_UPDATED; deletes are soft via an active flag, no MEMBER_DELETED event) and an Access Webhook that k
  name: Glofox CDC Webhooks
  slug: glofox-cdc-webhooks
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/glofox/security/glofox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/glofox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/glofox/security/glofox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glofox-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glofoxinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abcglofox
- group: company
  title: ''
  type: Website
  url: https://www.glofox.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs-plat.aws.glofox.com/
- group: commercial
  href: https://artifacts.apis.io/glofox/plans/glofox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glofox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/glofox/rate-limits/glofox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/glofox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/glofox/finops/glofox-finops.yml
  title: ''
  type: FinOps
  url: finops/glofox-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.glofox.com/feed/
- group: other
  href: https://artifacts.apis.io/glofox/compliance/glofox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/glofox-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glofoxinc/Release_Orchestrator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glofoxinc/semantic_scout
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glofoxinc/intake_scout
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glofoxinc/semantic_forge
created: '2026-07-03'
description: Glofox is boutique gym and fitness studio management software - member management, class/appointment scheduling, bookings, memberships, credits, payments, and lead conversion for studios, gyms, and fitness franchises. Glofox was acquired by ABC Fitness Solutions in August 2022 and now operates as the ABC Glofox business unit within ABC's fitness technology platform. Glofox publishes a partner/developer REST API (the "ABC Glofox API Developer Portal") covering members, memberships, plans, credits, classes, bookings, purchases, branches, and leads, plus CDC (change data capture) webhooks for member and access-control events. Access is gated - integrators request x-api-key and x-glofox-api-token credentials by email before they can call the API.
finops:
- has_sources: true
  method: generated
  name: Glofox Finops
  primary_unit: ''
  service_category: Vertical SaaS - Fitness & Studio Management
  slug: glofox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glofox.png
layout: provider
modified: '2026-07-03'
name: Glofox
nav: Providers
network: true
overview: 'Glofox is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Gym Management, Boutique Fitness, Class Scheduling, and Booking.


  Glofox''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Glofox Plans Pricing
  plan_count: 3
  slug: glofox-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Glofox Rate Limits
  slug: glofox-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glofox/glofox-2026-07-25T215925.png
security:
- kind: domain-security
  name: Glofox Domain Security
  slug: glofox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Glofox Trust Center
  slug: glofox-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: glofox
tags:
- Fitness
- Gym Management
- Boutique Fitness
- Class Scheduling
- Booking
- Membership
- Leads
- ABC Fitness
- CDC Webhooks
website: https://www.glofox.com
---
