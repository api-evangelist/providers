---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.searchlight.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.searchlight.ai/
- group: design
  href: https://artifacts.apis.io/searchlight/lifecycle/searchlight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/searchlight-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/searchlight/security/searchlight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searchlight-domain-security.yml
created: '2026-07-17'
description: Searchlight (searchlight.ai) is an Accel-backed company in the services sector, added to the API Evangelist network from Accel's portfolio. Its primary web presence is a Webflow-hosted marketing site at www.searchlight.ai, with a product application at app.searchlight.ai and an internal API host at api.searchlight.ai — both of which sit behind Cloudflare and return HTTP 525 (origin unreachable to the public), and the marketing site rejects non-browser TLS clients, so no public developer documentation, OpenAPI, or SDKs could be discovered. A public Instatus status page is live at status.searchlight.ai (monitoring Website and App components). Email runs on Google Workspace with HubSpot, and the domain publishes SPF and DMARC records. This profile captures the verifiable public infrastructure; no public API surface was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/searchlight.png
layout: provider
modified: '2026-07-21'
name: Searchlight
nav: Providers
network: true
overview: Searchlight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Services, Software-as-a-Service, Accel, and Web Application.
random_paper: 6
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.31
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Searchlight Domain Security
  slug: searchlight-domain-security
  summary_line: DMARC
slug: searchlight
tags:
- Company
- Services
- Software-as-a-Service
- Accel
- Web Application
website: https://www.searchlight.ai
---
