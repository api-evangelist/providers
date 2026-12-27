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
- description: API reference for Lanovamedicines (no public contract discovered)
  name: Lanovamedicines API
  slug: lanovamedicines-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lanovamedicines/hosts/lanovamedicines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lanovamedicines-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lanovamedicines/security/lanovamedicines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lanovamedicines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lanovamedicines.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lanovamedicines.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.lanovamedicines.com/about-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.lanovamedicines.com/our-science
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lanovamedicines.com/pipeline
- group: operate
  title: ''
  type: Contact
  url: https://www.lanovamedicines.com/contact-us
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract could be fetched from the provider's API hosts.
  evidence:
  - status: none
    url: https://api.lanovamedicines.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lanovamedicines is a healthcare company that appears in secondary-market data sources. The stub entry provides a placeholder for future enrichment as the provider’s API documentation, services, and operational details become available. This description will be expanded as more information is gathered about the company’s offerings, target markets, and technical integrations.
layout: provider
modified: '2026-12-05'
name: Lanovamedicines
nav: Providers
network: true
overview: 'Lanovamedicines is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Pharmaceuticals, Data, and Services.


  Lanovamedicines'' developer surface includes documentation, pricing, and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lanovamedicines/lanovamedicines-2026-12-08T223936.png
security:
- kind: domain-security
  name: Lanovamedicines Domain Security
  slug: lanovamedicines-domain-security
  summary_line: TLSv1.2 · HSTS
slug: lanovamedicines
tags:
- Healthcare
- Pharmaceuticals
- Data
- Services
website: https://www.lanovamedicines.com
---
