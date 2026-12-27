---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Career Coach Careers API is a RESTful API service that contains economic data for all careers in the Career Coach app stored in JSON format.
  name: Lightcast Careers API
  slug: lightcast
- baseURL: https://api.lightcast.io
  baseurl_source: declared
  description: Lightcast API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Lightcast API
  slug: lightcast-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/lightcast/rules/lightcast-rules.yml
  title: ''
  type: Spectral
  url: rules/lightcast-rules.yml
- group: design
  href: https://artifacts.apis.io/lightcast/json-ld/lightcast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightcast-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightcast/vocabulary/lightcast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lightcast-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lightcast/data-model/lightcast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightcast-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lightcast/changelog/lightcast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightcast-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lightcast/authentication/lightcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightcast-authentication.yml
- group: design
  href: https://artifacts.apis.io/lightcast/conformance/lightcast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightcast-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lightcast/llms/lightcast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightcast-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightcast/well-known/lightcast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightcast-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightcast/hosts/lightcast-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lightcast-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightcast/vendors/lightcast-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lightcast-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightcast.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lightcast.io/lightcast-api/docs/introduction
- group: commercial
  href: https://artifacts.apis.io/lightcast/plans/lightcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightcast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lightcast/rate-limits/lightcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightcast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightcast/finops/lightcast-finops.yml
  title: ''
  type: FinOps
  url: finops/lightcast-finops.yml
- group: company
  title: ''
  type: Website
  url: https://lightcast.io
- group: auth
  href: https://artifacts.apis.io/lightcast/security/lightcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightcast-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lightcast-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lightcastdata
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lightcast.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://lightcast.io/resources/blog
created: '2025-01-07'
description: Lightcast provides the world’s most trusted labor market intelligence, empowering smarter decisions for businesses, education institutions, and governments worldwide. With the world’s most comprehensive database—spanning over 2.5 billion job postings, 800 million career profiles, and 100+ government sources—Lightcast delivers unparalleled insight across 160+ countries.
finops:
- has_sources: false
  method: generated
  name: Lightcast Finops
  primary_unit: request
  service_category: API
  slug: lightcast-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lightcast.png
json_schemas:
- name: GetJpaMetaResponse
  property_count: 1
  slug: lightcast-get-jpa-meta-response
- name: GetJpaOpenapiResponse
  property_count: 1
  slug: lightcast-get-jpa-openapi-response
- name: GetJpaPostingsPostingidResponse
  property_count: 1
  slug: lightcast-get-jpa-postings-postingid-response
- name: PostJpaDistributionsSalaryResponse
  property_count: 2
  slug: lightcast-post-jpa-distributions-salary-response
- name: PostJpaPostingsResponse
  property_count: 1
  slug: lightcast-post-jpa-postings-response
- name: PostJpaRankingsCompanyNameTimeseriesRequest
  property_count: 3
  slug: lightcast-post-jpa-rankings-company-name-timeseries-request
jsonld:
- class_count: 51
  name: Lightcast Context
  property_count: 32
  slug: lightcast-context
layout: provider
modified: '2026-09-16'
name: Lightcast
nav: Providers
network: true
overview: 'Lightcast is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Careers, Economics, Labor Market, and Workforce.


  The Lightcast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lightcast''s developer surface includes changelog, authentication, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Lightcast Plans Pricing
  plan_count: 3
  slug: lightcast-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Lightcast Rate Limits
  slug: lightcast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Lightcast API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 3
  slug: lightcast-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 25.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.8
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 6.7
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightcast/lightcast-2026-06-20T184514.png
security:
- kind: authentication
  name: Lightcast Authentication
  slug: lightcast-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lightcast Domain Security
  slug: lightcast-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lightcast
tags:
- Careers
- Economics
- Labor Market
- Workforce
website: https://lightcast.io
---
