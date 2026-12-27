---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/textaurant/security/textaurant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textaurant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://textaurant.com
created: '2026-07-17'
description: 'Textaurant was an early SMS-based restaurant waitlist and table-management startup founded around 2010 by Josh Bob in Waltham, Massachusetts, and later surfaced as a 500 Global portfolio company. Its software let a restaurant manage its waiting list from a laptop and text guests when a table opened up, positioning itself as a lower-cost alternative to pager-based systems from JTECH and OpenTable. The original company is defunct: its primary domain, textaurant.com, now resolves to a parked GoDaddy "for sale" landing page with no product, documentation, or API surface. A separate, unaffiliated live app reusing the name exists at app.textaurant.app (a small Twilio-backed Next.js application served through a personal proxy), but it publishes no public API, OpenAPI definition, SDK, or developer documentation. There is no API to onboard against; this profile is retained as a network record of a defunct provider.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/textaurant.png
layout: provider
modified: '2026-07-21'
name: Textaurant
nav: Providers
network: true
overview: Textaurant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Waitlist, and Reservations.
random_paper: 24
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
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
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/textaurant/textaurant-2026-09-02T163253.png
security:
- kind: domain-security
  name: Textaurant Domain Security
  slug: textaurant-domain-security
  summary_line: TLSv1.3
slug: textaurant
tags:
- Company
- Restaurant
- Hospitality
- Waitlist
- Reservations
- SMS
- Restaurant Technology
- Defunct
website: https://textaurant.com
---
