---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.data.investsuite.com
  baseurl_source: declared
  description: Investsuite API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: Investsuite API
  slug: investsuite-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/investsuite/rules/investsuite-rules.yml
  title: ''
  type: Spectral
  url: rules/investsuite-rules.yml
- group: design
  href: https://artifacts.apis.io/investsuite/json-ld/investsuite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/investsuite-context.jsonld
- group: design
  href: https://artifacts.apis.io/investsuite/vocabulary/investsuite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/investsuite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/investsuite/data-model/investsuite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/investsuite-data-model.yml
- group: operate
  href: https://artifacts.apis.io/investsuite/changelog/investsuite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/investsuite-changelog.yml
- group: auth
  href: https://artifacts.apis.io/investsuite/authentication/investsuite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/investsuite-authentication.yml
- group: design
  href: https://artifacts.apis.io/investsuite/conformance/investsuite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/investsuite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/investsuite/llms/investsuite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/investsuite-llms.txt
- group: auth
  href: https://artifacts.apis.io/investsuite/well-known/investsuite-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/investsuite-help-security.txt
- group: agent
  href: https://artifacts.apis.io/investsuite/well-known/investsuite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/investsuite-well-known.yml
- group: other
  href: https://artifacts.apis.io/investsuite/hosts/investsuite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/investsuite-hosts.yml
- group: other
  href: https://artifacts.apis.io/investsuite/vendors/investsuite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/investsuite-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.investsuite.com/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.investsuite.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.investsuite.com/en/articles/520373-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.investsuite.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.ivs.tst.investsuite.com/redoc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/investsuite
- group: auth
  href: https://artifacts.apis.io/investsuite/security/investsuite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investsuite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.investsuite.com
created: '2026-12-04'
description: InvestSuite provides white‑label InvestTech modules that enable banks and wealth managers to launch digital investing platforms, reporting tools, robo‑advisor services and crypto investment options on their existing technology stack. Its solutions include front‑to‑middleware platforms, portfolio construction frameworks, AI‑driven investment agents and narrative‑driven client reporting, compatible with any cloud, data provider or broker/custodian.
image: https://framerusercontent.com/images/kI8jUNDv2PMArbjquyO0mYbxvs.jpg
json_schemas:
- name: GetIdCardQueryResponse
  property_count: 1
  slug: investsuite-get-id-card-query-response
- name: GetIdCardUniverseResponse
  property_count: 1
  slug: investsuite-get-id-card-universe-response
- name: PostAttributionTransactionBasedResponse
  property_count: 8
  slug: investsuite-post-attribution-transaction-based-response
- name: PostDataCustomCompositionTimeseriesBatchRequest
  property_count: 1
  slug: investsuite-post-data-custom-composition-timeseries-batch-request
- name: PostDataCustomTimeseriesBatchHttpRequest
  property_count: 5
  slug: investsuite-post-data-custom-timeseries-batch-http-request
- name: PostDataReferenceQueryHttpRequest
  property_count: 3
  slug: investsuite-post-data-reference-query-http-request
jsonld:
- class_count: 100
  name: Investsuite Context
  property_count: 46
  slug: investsuite-context
layout: provider
modified: '2026-12-04'
name: Investsuite
nav: Providers
network: true
overview: 'Investsuite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include WealthTech, Digital Investing, Robo-Advisor, Portfolio Construction, and Investment Reporting.


  The Investsuite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Investsuite''s developer surface includes changelog, authentication, support, getting-started guide, documentation, API reference, and 14 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Investsuite API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 4
  slug: investsuite-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 31.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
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
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/investsuite/investsuite-2026-12-08T221102.png
security:
- kind: authentication
  name: Investsuite Authentication
  slug: investsuite-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Investsuite Domain Security
  slug: investsuite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: investsuite
tags:
- WealthTech
- Digital Investing
- Robo-Advisor
- Portfolio Construction
- Investment Reporting
- Crypto Investing
- White‑Label Platform
website: https://www.investsuite.com
---
