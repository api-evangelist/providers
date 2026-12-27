---
access_model:
  confidence: medium
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The business-to-business delivery API behind Kiwibot's autonomous last-mile fleet, served from a Google Cloud Endpoints gateway at api.kiwibot.com. Probed anonymously on 2026-08-23 the gateway answers
  name: Kiwibot Delivery Platform API
  slug: kiwibot-delivery-platform-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/kiwibot/rate-limits/kiwibot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kiwibot-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/kiwibot/packages/kiwibot-packages.yml
  title: ''
  type: Packages
  url: packages/kiwibot-packages.yml
- group: design
  href: https://artifacts.apis.io/kiwibot/conventions/kiwibot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kiwibot-conventions.yml
- group: design
  href: https://artifacts.apis.io/kiwibot/lifecycle/kiwibot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kiwibot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kiwibot/conformance/kiwibot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kiwibot-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/kiwibot/plans/kiwibot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kiwibot-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kiwibot/llms/kiwibot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kiwibot-llms.txt
- group: auth
  href: https://artifacts.apis.io/kiwibot/security/kiwibot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiwibot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robot.com/
- group: company
  title: ''
  type: Blog
  url: https://robot.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://robot.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kiwicampus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robot.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robot.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/kiwibot/terms/kiwibot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kiwibot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kiwibot/eligibility/kiwibot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kiwibot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kiwibot/ai-preferences/kiwibot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kiwibot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kiwibot/data-license/kiwibot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kiwibot-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: api.kiwibot.com is a live Google Cloud Endpoints gateway that answers 401 UNAUTHENTICATED on defined resources /deliveries and /zones, but Robot.com publishes no developer portal, reference or spec on any host (developers./docs./api.robot.com do not resolve) — the only published route to a key is the demo-request form at robot.com/contact.
  evidence:
  - status: 401
    url: https://api.kiwibot.com/deliveries
  - status: 404
    url: https://api.kiwibot.com/openapi.json
  - status: 200
    url: https://robot.com/contact
  - status: 404
    url: https://robot.com/pricing
  reason: sales-gate
  state: gated
created: '2026-08-23'
description: Kiwibot — legally Kiwi Campus, Inc., and rebranded to Robot.com in October 2025 — builds and operates fleets of autonomous sidewalk delivery robots, warehouse logistics robots, quadruped and humanoid platforms, and robot-mounted advertising units. Founded in Berkeley, California in 2017 by Felipe Chavez and Jason Oviedo out of a UC Berkeley campus food-delivery pilot, the company reports more than 1.7 million completed real-world autonomous tasks for campus dining, retail, grocery and enterprise customers across the United States, Canada, Colombia, the United Arab Emirates and Saudi Arabia, and acquired mobile-advertising firm Nickelytics in 2023. Its B2B delivery platform is exposed as an API-key-gated REST service on a Google Cloud Endpoints gateway at api.kiwibot.com — historically integrated by ordering partners such as Shopify and Ordermark — but the company publishes no developer portal, no public API reference, and no machine-readable contract; access runs through the
  sales/demo form. Its autonomy team publishes substantial first-party open source ROS 2 tooling from the github.com/kiwicampus organization.
image: https://avatars.githubusercontent.com/u/31900628?v=4
layout: provider
modified: '2026-08-23'
name: Kiwibot
nav: Providers
network: true
overview: 'Kiwibot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous Vehicles, Delivery, and Last Mile Delivery.


  Kiwibot''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Kiwibot Plans Pricing
  plan_count: 0
  slug: kiwibot-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Kiwibot Rate Limits
  slug: kiwibot-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kiwibot/kiwibot-2026-09-02T150054.png
security:
- kind: authentication
  name: Kiwibot Authentication
  slug: kiwibot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kiwibot Domain Security
  slug: kiwibot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kiwibot
tags:
- Company
- Robotics
- Autonomous Vehicles
- Delivery
- Last Mile Delivery
- Logistics
- Warehouse Automation
- Advertising
- ROS
- Open Source
website: https://robot.com/
---
