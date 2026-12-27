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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.healthparse.io
  baseurl_source: declared
  description: 'Healthparse API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Healthparse API
  slug: healthparse-io-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/healthparse-io/rules/healthparse-io-rules.yml
  title: ''
  type: Spectral
  url: rules/healthparse-io-rules.yml
- group: design
  href: https://artifacts.apis.io/healthparse-io/json-ld/healthparse-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/healthparse-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/healthparse-io/vocabulary/healthparse-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/healthparse-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/healthparse-io/data-model/healthparse-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/healthparse-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/healthparse-io/conformance/healthparse-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthparse-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/healthparse-io/llms/healthparse-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthparse-io-llms.txt
- group: other
  href: https://artifacts.apis.io/healthparse-io/hosts/healthparse-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthparse-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthparse-io/vendors/healthparse-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthparse-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.healthparse.io</code
- group: auth
  href: https://artifacts.apis.io/healthparse-io/security/healthparse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthparse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthparse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://healthparse.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://healthparse.io/trial
- group: commercial
  title: ''
  type: Pricing
  url: https://healthparse.io/api/platform/checkout?tier=gateway
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthparse.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthparse.io/privacy
created: '2026-11-11'
description: Healthparse provides government health‑data infrastructure, offering over 120 datasets from US healthcare filings such as hospital cost reports, price‑transparency files, and financial statements. The data is refreshed weekly to quarterly and can be accessed via API or bulk downloads, supporting analytics, research, and fintech applications.
json_schemas:
- name: PostApiPlatformApiKeysRequest
  property_count: 1
  slug: healthparse-io-post-api-platform-api-keys-request
jsonld:
- class_count: 1
  name: Healthparse Io Context
  property_count: 1
  slug: healthparse-io-context
layout: provider
modified: '2026-11-11'
name: Healthparse
nav: Providers
network: true
overview: 'Healthparse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Data, Datasets, and Analytics.


  The Healthparse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Healthparse''s developer surface includes documentation, getting-started guide, pricing, and 13 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Healthparse API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: healthparse-io-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 24.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 25.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthparse-io/healthparse-io-2026-12-08T214055.png
security:
- kind: domain-security
  name: Healthparse Domain Security
  slug: healthparse-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: healthparse-io
tags:
- Healthcare
- Data
- Datasets
- Analytics
website: https://healthparse.io/
---
