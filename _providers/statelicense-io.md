---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Contractor license verification API providing verification and search endpoints across 16 US jurisdictions.
  name: StateLicense API
  slug: statelicense-api
- baseURL: https://api.statelicense.io
  baseurl_source: declared
  description: Contractor license verification API for onboarding and compliance.
  name: StateLicense API API
  slug: statelicense-api-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/statelicense-io/plans/statelicense-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statelicense-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/statelicense-io/rules/statelicense-io-rules.yml
  title: ''
  type: Spectral
  url: rules/statelicense-io-rules.yml
- group: design
  href: https://artifacts.apis.io/statelicense-io/json-ld/statelicense-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statelicense-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/statelicense-io/vocabulary/statelicense-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statelicense-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/statelicense-io/data-model/statelicense-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statelicense-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/statelicense-io/errors/statelicense-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/statelicense-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/statelicense-io/conformance/statelicense-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statelicense-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statelicense-io/llms/statelicense-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statelicense-io-llms.txt
- group: other
  href: https://artifacts.apis.io/statelicense-io/hosts/statelicense-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statelicense-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/statelicense-io/vendors/statelicense-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statelicense-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statelicense.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statelicense.io/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://statelicense.io/blog/contractor-onboarding-verification-checklist/
- group: auth
  href: https://artifacts.apis.io/statelicense-io/security/statelicense-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statelicense-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statelicense.io
- group: docs
  title: ''
  type: Documentation
  url: https://api.statelicense.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://statelicense.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://statelicense.io/blog
- group: company
  title: ''
  type: About
  url: https://statelicense.io/about
- group: start
  title: ''
  type: SignUp
  url: https://app.statelicense.io/sign-up/?redirect_url=%2F%3Ftab%3Dapi-key
created: '2026-11-24'
description: StateLicense is an independent contractor‑license lookup and data platform that aggregates fragmented public licensing information across 16 U.S. jurisdictions, providing a searchable API and dashboard for free basic access and a Pro tier for higher limits. It normalizes records from various authorities, retains source attribution, and offers tools for hiring, compliance, and legal verification.
image: https://statelicense.io/opengraph-image?33948fd6661dd231
json_schemas:
- name: CreateMonitor
  property_count: 6
  slug: statelicense-io-create-monitor
- name: RequestUsage
  property_count: 6
  slug: statelicense-io-request-usage
- name: SearchRequest
  property_count: 9
  slug: statelicense-io-search-request
- name: SearchResponse
  property_count: 4
  slug: statelicense-io-search-response
- name: UpdateMonitor
  property_count: 3
  slug: statelicense-io-update-monitor
- name: VerifyResponse
  property_count: 3
  slug: statelicense-io-verify-response
jsonld:
- class_count: 16
  name: Statelicense Io Context
  property_count: 66
  slug: statelicense-io-context
layout: provider
modified: '2026-11-24'
name: StateLicense
nav: Providers
network: true
overview: 'StateLicense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Contractor, License, and Data.


  The StateLicense catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StateLicense''s developer surface includes getting-started guide, documentation, pricing, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: StateLicense Plans Pricing
  plan_count: 2
  slug: statelicense-io-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: StateLicense API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: statelicense-io-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: StateLicense Domain Security
  slug: statelicense-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: statelicense-io
tags:
- Company
- Contractor
- License
- Data
website: https://statelicense.io
---
