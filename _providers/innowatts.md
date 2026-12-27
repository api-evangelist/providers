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
- description: Energy analytics API (no public documentation discovered)
  name: Innowatts API
  slug: innowatts-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/innowatts/hosts/innowatts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innowatts-hosts.yml
- group: other
  href: https://artifacts.apis.io/innowatts/vendors/innowatts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innowatts-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innowatts.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innowatts.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/innowatts/security/innowatts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innowatts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.innowatts.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.innowatts.com/openapi.json
  - status: 404
    url: https://www.innowatts.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Innowatts provides advanced energy analytics and forecasting solutions for utilities, grid operators, and retail energy providers. Leveraging machine learning, the platform delivers insights on demand, generation, weather impacts, and market dynamics to help customers improve sustainability, reliability, and profitability. Innowatts integrates data from meters, weather services, and market sources to offer real‑time dashboards, predictive models, and actionable recommendations for energy management and strategic planning.
layout: provider
modified: '2026-12-04'
name: Innowatts
nav: Providers
network: true
overview: Innowatts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Analytics, Forecasting, Utilities, and Grid.
random_paper: 39
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innowatts/innowatts-2026-12-08T220656.png
security:
- kind: domain-security
  name: Innowatts Domain Security
  slug: innowatts-domain-security
  summary_line: TLSv1.3 · DMARC
slug: innowatts
tags:
- Energy
- Analytics
- Forecasting
- Utilities
- Grid
website: https://www.innowatts.com/
---
