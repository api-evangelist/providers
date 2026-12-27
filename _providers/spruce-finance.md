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
  type: Blog
  url: https://sprucepower.com/blog/
- group: auth
  href: https://artifacts.apis.io/spruce-finance/security/spruce-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spruce-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprucepower.com
- group: operate
  title: ''
  type: Support
  url: https://sprucepower.com/get-in-touch
created: '2026-07-17'
description: 'Spruce Power operates sprucepower.com as a customer portal ("CustomerPortal") for its residential solar and home energy services, giving homeowners a dashboard to monitor their solar energy systems and production, manage their service agreement, and get in touch with support (public routes include /dashboard, /monitoring, /pro, and /get-in-touch). Surfaced as a GV portfolio company (sector: frontier-tech) and added to the API Evangelist network. Enrichment found no public developer API, developer portal, OpenAPI specification, or working /.well-known/ discovery surface — all /.well-known/ paths return the customer-portal single-page-app shell rather than real documents, and no api./developer./docs. host resolves.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spruce-finance.png
layout: provider
modified: '2026-10-06'
name: Spruce Finance *
nav: Providers
network: true
overview: 'Spruce Finance * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Energy, Solar, and Home Solar.


  Spruce Finance *''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spruce-finance/spruce-finance-2026-09-02T160625.png
security:
- kind: domain-security
  name: Spruce Finance * Domain Security
  slug: spruce-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spruce-finance
tags:
- Company
- Frontier Tech
- Energy
- Solar
- Home Solar
- Energy Monitoring
- Customer Portal
website: https://sprucepower.com
---
