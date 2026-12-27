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
api_count: 2
apis:
- description: Free JSON and CSV access to every official data series on gov.house.
  name: Data API
  slug: data-api
- baseURL: https://gov.house
  baseurl_source: declared
  description: GOV.HOUSE API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: GOV.HOUSE API
  slug: gov-house-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/gov-house/rules/gov-house-rules.yml
  title: ''
  type: Spectral
  url: rules/gov-house-rules.yml
- group: design
  href: https://artifacts.apis.io/gov-house/vocabulary/gov-house-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gov-house-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gov-house/conformance/gov-house-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gov-house-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gov-house/llms/gov-house-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gov-house-llms.txt
- group: other
  href: https://artifacts.apis.io/gov-house/hosts/gov-house-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gov-house-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gov.house/press/
- group: start
  title: ''
  type: Login
  url: https://gov.house/sign-in/?return=/
- group: auth
  href: https://artifacts.apis.io/gov-house/security/gov-house-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gov-house-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gov.house
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gov.house/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gov.house/terms/
- group: docs
  title: ''
  type: Documentation
  url: https://gov.house/data-api/
- group: docs
  title: ''
  type: APIReference
  url: https://gov.house/data-api/
coverage:
  checked: '2026-12-22'
  detail: Documentation page provides data but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://gov.house/data-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: GOV.HOUSE is an independent publication that aggregates and normalizes U.S. government economic data, including prices, employment, housing, taxes, tariffs, and Federal Reserve information. It provides a searchable catalog of series from official sources, offering calculators, forecasts, and cross‑source comparisons for every state, county, and ZIP code.
image: https://gov.house/wp-content/themes/govhouse/assets/img/og-default.png?v=2
layout: provider
modified: '2026-12-22'
name: GOV.HOUSE
nav: Providers
network: true
overview: 'GOV.HOUSE is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Economics, US Government, and Open Data.


  The GOV.HOUSE catalog on APIs.io includes 1 Spectral governance ruleset.


  GOV.HOUSE''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: GOV.HOUSE API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: gov-house-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 21.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.25
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GOV.HOUSE Domain Security
  slug: gov-house-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gov-house
tags:
- Company
- Data
- Economics
- US Government
- Open Data
website: https://gov.house
---
