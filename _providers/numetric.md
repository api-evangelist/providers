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
api_count: 1
apis:
- description: Numetric's authentication-gated REST API, served from api.numetric.com. The base host responds with a Numetric API banner and requires credentials on every path.
  name: Numetric API
  slug: numetric-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/numetric/security/numetric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numetric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.numetric.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.numetric.com/
- group: operate
  title: ''
  type: Support
  url: https://support.numetric.com/en/
created: '2026-07-17'
description: Numetric operates a cloud data-analytics platform exposed through the Numetric REST API (api.numetric.com) alongside a developer portal and an Intercom-hosted help center for support. It is a portfolio company of Insight Partners, added to the API Evangelist network and enriched from its public API surface. The public API is authentication-gated and the marketing site is bot-protected, so this profile captures the verified developer, API, and support surfaces discovered by live probes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/numetric.png
layout: provider
modified: '2026-07-20'
name: Numetric
nav: Providers
network: true
overview: 'Numetric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Data, and Software-as-a-Service.


  Numetric''s developer surface includes support and 3 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.64
  coverage:
    artifact_dirs: 3
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/numetric/numetric-2026-08-07T185739.png
security:
- kind: domain-security
  name: Numetric Domain Security
  slug: numetric-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: numetric
tags:
- Company
- Analytics
- Data
- Software-as-a-Service
website: http://www.numetric.com/
---
