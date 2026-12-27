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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.goveda.com
  baseurl_source: declared
  description: 'GoVeda API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GoVeda API
  slug: goveda-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/goveda-com/plans/goveda-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goveda-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goveda-com/rules/goveda-com-rules.yml
  title: ''
  type: Spectral
  url: rules/goveda-com-rules.yml
- group: design
  href: https://artifacts.apis.io/goveda-com/json-ld/goveda-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goveda-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/goveda-com/vocabulary/goveda-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goveda-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/goveda-com/data-model/goveda-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goveda-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/goveda-com/changelog/goveda-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goveda-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.goveda.com/security
- group: auth
  href: https://artifacts.apis.io/goveda-com/authentication/goveda-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goveda-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://openapi.goveda.com/api-references#tag/changelog
- group: design
  href: https://artifacts.apis.io/goveda-com/lifecycle/goveda-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goveda-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goveda-com/conformance/goveda-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goveda-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/goveda-com/llms/goveda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goveda-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/goveda-com/well-known/goveda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goveda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/goveda-com/hosts/goveda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goveda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goveda-com/vendors/goveda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goveda-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/goveda-com/packages/goveda-com-packages.yml
  title: ''
  type: SDKs
  url: packages/goveda-com-packages.yml
- group: build
  href: https://artifacts.apis.io/goveda-com/packages/goveda-com-packages.yml
  title: ''
  type: Packages
  url: packages/goveda-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goveda.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.goveda.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goveda.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goveda.com/en/docs/plans-and-billing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.goveda.com/docs/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.goveda.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.goveda.com/docs/getting-started/your-first-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goveda.com/
- group: docs
  title: ''
  type: APIReference
  url: https://openapi.goveda.com/api-references
- group: auth
  href: https://artifacts.apis.io/goveda-com/security/goveda-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/goveda-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/goveda-com/security/goveda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goveda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goveda.com/
created: '2026-11-10'
description: 'GoVeda Agent does the research and analysis behind your innovation decisions: what exists, whether your idea is new, whether the path is clear and who would pay for it. You get reports, decks and workbooks you can check.'
image: https://www.goveda.com/api/og?title=GoVeda%20Agent%3A%20know%20what%27s%20been%20invented%2C%20invent%20what%20hasn%27t%2C%20get%20it%20to%20market&description=GoVeda%20Agent%20does%20the%20research%20and%20analysis%20behind%20your%20innovation%20decisions%3A%20what%20exists%2C%20whether%20your%20idea%20is%20new%2C%20whether%20the%20path%20is%20clear%20and%20who%20would%20pay%20for%20it.%20You%20get%20reports%2C%20decks%20and%20workbooks%20you%20can%20check.
json_schemas:
- name: GetApiV2PatentsPriorArtJobidResponse
  property_count: 3
  slug: goveda-com-get-api-v2-patents-prior-art-jobid-response
- name: PostApiReportsRequest
  property_count: 2
  slug: goveda-com-post-api-reports-request
- name: PostApiV2PatentsPriorArtRequest
  property_count: 6
  slug: goveda-com-post-api-v2-patents-prior-art-request
- name: PostApiV2PatentsSearchRequest
  property_count: 10
  slug: goveda-com-post-api-v2-patents-search-request
- name: PostApiV2StatsAggregateRequest
  property_count: 3
  slug: goveda-com-post-api-v2-stats-aggregate-request
- name: PostApiV2StatsListRequest
  property_count: 3
  slug: goveda-com-post-api-v2-stats-list-request
jsonld:
- class_count: 21
  name: Goveda Com Context
  property_count: 33
  slug: goveda-com-context
layout: provider
modified: '2026-11-10'
name: GoVeda
nav: Providers
network: true
overview: 'GoVeda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Innovation, Research, and Market Analysis.


  The GoVeda catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoVeda''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: GoVeda Plans Pricing
  plan_count: 4
  slug: goveda-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GoVeda API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: goveda-com-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 45.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.29
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    conformance: first-party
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
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goveda-com/goveda-com-2026-12-08T213001.png
security:
- kind: authentication
  name: GoVeda Authentication
  slug: goveda-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GoVeda Domain Security
  slug: goveda-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GoVeda Trust Center
  slug: goveda-com-trust-center
  summary_line: SOC 2
slug: goveda-com
tags:
- Company
- Artificial Intelligence
- Innovation
- Research
- Market Analysis
- Reporting
website: https://goveda.com/
---
