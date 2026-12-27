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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful API for managing B2B events including conferences, speakers, ticketing, attendee registration, contacts, sessions, and event analytics. Enables third-party developers and Bizzabo customers to '
  name: Bizzabo Public API
  slug: bizzabo-public-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/bizzabo/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/bizzabo/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bizzabo/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: auth
  href: https://artifacts.apis.io/bizzabo/security/bizzabo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizzabo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bizzabo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bizzabo.stoplight.io/docs/bizzabo-partner-apis/784b40317b1fa-introduction-to-bizzabo-s-open-application-programming-interface-api
- group: company
  title: ''
  type: Blog
  url: https://www.bizzabo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bizzabo.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bizzabo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bizzabo
- group: operate
  title: ''
  type: ContactUs
  url: https://www.bizzabo.com/contact-us
- group: build
  title: ''
  type: Integrations
  url: https://www.bizzabo.com/event-management-software/event-software-integrations
- group: start
  title: ''
  type: Login
  url: https://login.bizzabo.com/
created: '2026-06-13'
description: Bizzabo is a B2B event experience platform with REST APIs for managing conferences, speakers, ticketing, attendee data, and event analytics and performance metrics. The open API enables developers to build custom integrations, automate event workflows, synchronize attendee data with CRM and marketing platforms, and deliver personalized event experiences at scale.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bizzabo.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: Bizzabo
nav: Providers
network: true
overview: 'Bizzabo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Event Management, B2B Events, Conference Management, and Ticketing.


  The Bizzabo catalog on APIs.io includes 1 JSON-LD context.


  Bizzabo''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 33
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 21.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bizzabo/bizzabo-2026-06-20T173329.png
security:
- kind: domain-security
  name: Bizzabo Domain Security
  slug: bizzabo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bizzabo
tags:
- Event
- Event Management
- B2B Events
- Conference Management
- Ticketing
- Attendees
- Speakers
- Registration
- Analytics
- Event Technology
website: https://www.bizzabo.com/
---
