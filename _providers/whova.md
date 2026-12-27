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
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Modeled view of Whova's attendee integration surface. Whova exposes attendee data to organizers only through the Zapier CRM integration - a Get Attendees trigger that fires when the attendee list chan
  name: Whova Attendees API (Modeled)
  slug: whova-attendees-api
- description: Modeled view of Whova's registration and order surface. The Zapier integration provides a Get Orders trigger (fires on order-list changes) and a Get Registrants trigger (fires when a registrant submit
  name: Whova Registration and Orders API (Modeled)
  slug: whova-registration-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/whova/security/whova-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whova-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whova
- group: company
  title: ''
  type: Website
  url: https://whova.com/
- group: docs
  title: ''
  type: Documentation
  url: https://whova.zendesk.com/hc/en-us
- group: build
  title: ''
  type: Integrations
  url: https://zapier.com/apps/whova/integrations
- group: commercial
  href: https://artifacts.apis.io/whova/plans/whova-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whova-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://whova.com/blog/
- group: other
  title: ''
  type: ProductPage
  url: https://whova.com/blog/openreview-integration/
- group: other
  title: ''
  type: ProductPage
  url: https://whova.com/pages/whova-app-exhibitor-guide/
created: '2026-07-05'
description: Whova is an award-winning all-in-one event management platform built around a mobile event app that carries the agenda, speaker profiles, attendee networking, live polls, and session Q&A, plus registration, ticketing, name badges, surveys, abstract/speaker management, and exhibitor/sponsor tools. Whova does NOT publish an open, self-serve developer API - there is no public developer portal, no documented REST reference, no OpenAPI definition, and no SDKs. Its only programmatic surface for organizers is a partner/CRM integration layer exposed through Zapier (triggers for attendee, order, and registrant changes plus a create/update-attendee action), reached from the organizer dashboard under Attendees > Integrations > CRM Integration, alongside prebuilt connectors to Eventbrite, Cvent, Constant Contact, RegFox, OpenReview, SharePoint/OneDrive, MailChimp, Wild Apricot, and Google Drive. The API entries below are logical, HONESTLY MODELED views of that integration surface (see endpointsModeled)
  - they are not sourced from a public Whova API reference, and no base URL, auth scheme, or endpoint paths are published by Whova.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whova.png
layout: provider
modified: '2026-07-25'
name: Whova
nav: Providers
network: true
overview: 'Whova is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Event Management, Event App, Registration, and Conferences.


  Whova''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Whova Plans Pricing
  plan_count: 2
  slug: whova-plans-pricing
random_paper: 29
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whova/whova-2026-09-02T170731.png
security:
- kind: domain-security
  name: Whova Domain Security
  slug: whova-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whova
tags:
- Event
- Event Management
- Event App
- Registration
- Conferences
- Attendees
- Exhibitors
- Gated API
- Modeled
website: https://whova.com/
---
