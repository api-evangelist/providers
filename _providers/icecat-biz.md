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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://bo.icecat.biz/restful/v3
  baseurl_source: declared
  description: 'Icecat API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Icecat API
  slug: icecat-biz-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/icecat-biz/rules/icecat-biz-rules.yml
  title: ''
  type: Spectral
  url: rules/icecat-biz-rules.yml
- group: design
  href: https://artifacts.apis.io/icecat-biz/vocabulary/icecat-biz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/icecat-biz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/icecat-biz/conformance/icecat-biz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/icecat-biz-conformance.yml
- group: other
  href: https://artifacts.apis.io/icecat-biz/hosts/icecat-biz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icecat-biz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/icecat-biz/security/icecat-biz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icecat-biz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icecat.biz/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.icecat.biz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Icecat provides an extensive product catalog with over 32 million product data‑sheets covering more than 14,000 brands in 78 languages. It offers open feeds for e‑commerce, enabling merchants to access detailed product information, specifications, images, and pricing data to enrich online stores and marketplaces.
layout: provider
modified: '2026-11-11'
name: Icecat
nav: Providers
network: true
overview: 'Icecat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Product Catalog, Data Feed, and Multilingual.


  The Icecat catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Icecat API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: icecat-biz-rules
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icecat-biz/icecat-biz-2026-12-08T215800.png
security:
- kind: domain-security
  name: Icecat Domain Security
  slug: icecat-biz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icecat-biz
tags:
- Company
- E-Commerce
- Product Catalog
- Data Feed
- Multilingual
website: https://icecat.biz/
---
