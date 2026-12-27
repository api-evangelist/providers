---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
- group: company
  title: ''
  type: Website
  url: https://irl.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/irl_stock/
- group: auth
  href: https://artifacts.apis.io/irl/security/irl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irl-domain-security.yml
coverage:
  checked: '2026-08-23'
  detail: IRL (Get Together, Inc.) was dissolved by its own board in June 2023 after a special committee found ~95% of its users were bots; irl.com now returns only an asset-inquiry notice, the Postman-hosted developer docs at docs.irl.com are deleted, and api.irl.com is a dangling CNAME to a removed AWS Elastic Beanstalk environment.
  evidence:
  - status: 200
    url: https://irl.com/
  - status: 404
    url: https://docs.irl.com/
  - status: 403
    url: https://irl.com/openapi.json
  - status: 200
    url: https://www.irl.com/.well-known/api-catalog
  - status: 0
    url: https://api.irl.com/
  reason: defunct
  state: none
created: '2026-08-23'
description: 'IRL (legal name Get Together, Inc.) was a San Francisco social calendar and group-messaging app that let people share and sync calendars with friends and follow venues, organizations and notable figures. It raised more than $200 million in venture capital, including a $170 million Series C led by SoftBank Vision Fund 2 in 2021 that valued the company at $1.17 billion. In June 2023 a special committee of the board reported that roughly 95 percent of the app''s claimed users were automated or bot accounts, and the board voted to dissolve the company; the SEC charged founder and former CEO Abraham Shafi with fraud on July 31, 2024. The company is defunct: irl.com now serves only an asset-inquiry notice, the marketing and app hosts are abandoned Netlify shells, docs.irl.com (Postman-hosted developer docs) returns 404, and api.irl.com is a dangling CNAME to a deleted AWS Elastic Beanstalk environment. No public API, OpenAPI, SDK, or developer program remains.'
image: https://www.irl.com/apple-touch-icon.png
layout: provider
modified: '2026-09-15'
name: IRL
nav: Providers
network: true
overview: IRL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Messaging, Event, and Calendar.
random_paper: 7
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irl/irl-2026-09-02T145926.png
security:
- kind: domain-security
  name: IRL Domain Security
  slug: irl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: irl
tags:
- Company
- Social
- Messaging
- Event
- Calendar
- Consumer
- Mobile
- Defunct
website: https://irl.com/
---
