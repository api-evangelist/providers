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
    operation_distinctiveness: false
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: API documentation for Everdays insurance platform, covering endpoints for user, insurance, payments, and integrations.
  name: Everdays API
  slug: everdays-api
- baseURL: https://everdays.com
  baseurl_source: declared
  description: Everdays core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Everdays core API
  slug: core-api
- baseURL: https://everdays.com
  baseurl_source: declared
  description: Everdays general API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Everdays general API
  slug: general-api
- baseURL: https://everdays.com
  baseurl_source: declared
  description: Everdays v2 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Everdays v2 API
  slug: v2-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/everdays/rules/everdays-rules.yml
  title: ''
  type: Spectral
  url: rules/everdays-rules.yml
- group: design
  href: https://artifacts.apis.io/everdays/json-ld/everdays-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everdays-context.jsonld
- group: design
  href: https://artifacts.apis.io/everdays/vocabulary/everdays-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everdays-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/everdays/data-model/everdays-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everdays-data-model.yml
- group: design
  href: https://artifacts.apis.io/everdays/conformance/everdays-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everdays-conformance.yml
- group: other
  href: https://artifacts.apis.io/everdays/hosts/everdays-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everdays-hosts.yml
- group: other
  href: https://artifacts.apis.io/everdays/vendors/everdays-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everdays-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everdays.com/terms
- group: operate
  title: ''
  type: Support
  url: https://everdays.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everdays.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.everdays.com/press/
- group: start
  title: ''
  type: Login
  url: https://everdays.com/lead/dash/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/izimobile
- group: docs
  title: ''
  type: Documentation
  url: https://docs.everdays.com/
- group: auth
  href: https://artifacts.apis.io/everdays/security/everdays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everdays-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.everdays.com/
coverage:
  checked: '2026-12-01'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL files were found.
  evidence:
  - status: 404
    url: https://docs.everdays.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Everdays provides a digital platform that simplifies the purchase of life insurance. Using licensed agents and proprietary quoting technology, the service offers instant approvals, no medical exams, and competitive pricing. The company aims to make insurance accessible and straightforward for consumers, leveraging an online experience to compare policies and secure coverage quickly.
json_schemas:
- name: GetHealthandcareResponse
  property_count: 9
  slug: everdays-get-healthandcare-response
- name: GetV2PrivateHealthandcareResponse
  property_count: 21
  slug: everdays-get-v2-private-healthandcare-response
- name: PostV2PrivateEngineBasicsRequest
  property_count: 3
  slug: everdays-post-v2-private-engine-basics-request
- name: PostV2PrivateEngineHealthRequest
  property_count: 11
  slug: everdays-post-v2-private-engine-health-request
- name: PostV2PrivateEngineMatchesResponse
  property_count: 4
  slug: everdays-post-v2-private-engine-matches-response
- name: PostV2PrivatePreneedFamilyRequest
  property_count: 3
  slug: everdays-post-v2-private-preneed-family-request
- name: PostV2PrivateUserFamilyRequest
  property_count: 5
  slug: everdays-post-v2-private-user-family-request
jsonld:
- class_count: 18
  name: Everdays Context
  property_count: 50
  slug: everdays-context
layout: provider
modified: '2026-12-01'
name: Everdays
nav: Providers
network: true
overview: 'Everdays is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, general API, v2 API, and 1 more. Tagged areas include Life Insurance, Whole Life, Term Life, Digital Insurance, and Consumer Insurance.


  The Everdays catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Everdays'' developer surface includes support, documentation, and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Everdays API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: everdays-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 24.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Everdays Domain Security
  slug: everdays-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everdays
tags:
- Life Insurance
- Whole Life
- Term Life
- Digital Insurance
- Consumer Insurance
website: https://www.everdays.com/
---
