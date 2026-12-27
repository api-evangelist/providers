---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
api_count: 2
apis:
- description: Microbilt provides various verification APIs such as Bank Account Verification, as listed on their developer portal.
  name: Microbilt API
  slug: microbilt-api-2
- baseURL: https://apitest.microbilt.com
  baseurl_source: declared
  description: 'Microbilt API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-10-20); not the provider''s own document.'
  name: Microbilt API
  slug: microbilt-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/microbilt/rules/microbilt-rules.yml
  title: ''
  type: Spectral
  url: rules/microbilt-rules.yml
- group: design
  href: https://artifacts.apis.io/microbilt/json-ld/microbilt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microbilt-context.jsonld
- group: design
  href: https://artifacts.apis.io/microbilt/vocabulary/microbilt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microbilt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microbilt/data-model/microbilt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microbilt-data-model.yml
- group: auth
  href: https://artifacts.apis.io/microbilt/authentication/microbilt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microbilt-authentication.yml
- group: design
  href: https://artifacts.apis.io/microbilt/conformance/microbilt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microbilt-conformance.yml
- group: other
  href: https://artifacts.apis.io/microbilt/hosts/microbilt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microbilt-hosts.yml
- group: other
  href: https://artifacts.apis.io/microbilt/vendors/microbilt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microbilt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.microbilt.com/legal-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.microbilt.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.microbilt.com/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developer.microbilt.com/
- group: auth
  href: https://artifacts.apis.io/microbilt/security/microbilt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microbilt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microbilt.com/
- group: commercial
  href: https://artifacts.apis.io/microbilt/terms/microbilt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microbilt-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/microbilt/data-license/microbilt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microbilt-data-license.yml
created: '2026-10-20'
description: 'Microbilt is a company surfaced via the API Evangelist harvest backlog (source: g2-catalog) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostOauthGetaccesstokenRequest
  property_count: 3
  slug: microbilt-post-oauth-getaccesstoken-request
- name: PostOauthGetaccesstokenResponse
  property_count: 5
  slug: microbilt-post-oauth-getaccesstoken-response
- name: PostOauthTokenRequest
  property_count: 3
  slug: microbilt-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 5
  slug: microbilt-post-oauth-token-response
jsonld:
- class_count: 4
  name: Microbilt Context
  property_count: 8
  slug: microbilt-context
layout: provider
modified: '2026-10-20'
name: Microbilt
nav: Providers
network: true
overview: 'Microbilt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Credit Decisioning, Identity Verification, Background Screening, Business Credentialing, and Risk Management.


  The Microbilt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microbilt''s developer surface includes authentication, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Microbilt API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: microbilt-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 32.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 23.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microbilt/microbilt-2026-11-03T135549.png
security:
- kind: authentication
  name: Microbilt Authentication
  slug: microbilt-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Microbilt Domain Security
  slug: microbilt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microbilt
tags:
- Credit Decisioning
- Identity Verification
- Background Screening
- Business Credentialing
- Risk Management
- Alternative Credit Data
- Compliance
website: https://microbilt.com/
---
