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
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for creating, retrieving and analyzing short links, documented at https://toui.io/docs. Base URL https://toui.io/api/v1/.
  name: toui Short Link API
  slug: toui-short-link-api
- description: toui API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: toui API
  slug: toui-io-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/toui-io/plans/toui-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toui-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toui-io/rules/toui-io-rules.yml
  title: ''
  type: Spectral
  url: rules/toui-io-rules.yml
- group: design
  href: https://artifacts.apis.io/toui-io/json-ld/toui-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toui-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/toui-io/vocabulary/toui-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toui-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toui-io/data-model/toui-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toui-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/toui-io/security/toui-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/toui-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/toui-io/conformance/toui-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toui-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toui-io/llms/toui-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toui-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/toui-io/well-known/toui-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toui-io-security.txt
- group: agent
  href: https://artifacts.apis.io/toui-io/well-known/toui-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toui-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/toui-io/hosts/toui-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toui-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/toui-io/vendors/toui-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toui-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://toui.io/press
- group: start
  title: ''
  type: Login
  url: https://toui.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://toui.io/blog/byo-5min-cf-setup/
- group: auth
  href: https://artifacts.apis.io/toui-io/security/toui-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toui-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toui-io/security/toui-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toui-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toui.io/
- group: docs
  title: ''
  type: Documentation
  url: https://toui.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://toui.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://toui.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://toui.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toui.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toui.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://toui.io/faq
coverage:
  checked: '2026-11-27'
  detail: The provider's docs list API endpoints but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is publicly available.
  evidence:
  - status: 200
    url: https://toui.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: toui provides a short‑link service tightly integrated into AI workflows, allowing users to create, track, and analyze shortened URLs directly within tools like Claude or ChatGPT. Operated by combolab Co., Ltd. in Taiwan, toui.io offers analytics on link performance, supports permanent links, and includes features such as SMS marketing and link‑in‑bio pages, all without requiring an account for basic use.
image: https://toui.io/og-home-en.png
json_schemas:
- name: GetApiV1UrlsCodeResponse
  property_count: 9
  slug: toui-io-get-api-v1-urls-code-response
- name: GetApiV1UrlsCodeStatsResponse
  property_count: 10
  slug: toui-io-get-api-v1-urls-code-stats-response
- name: PostApiV1ShortenRequest
  property_count: 1
  slug: toui-io-post-api-v1-shorten-request
- name: PostApiV1ShortenResponse
  property_count: 4
  slug: toui-io-post-api-v1-shorten-response
jsonld:
- class_count: 4
  name: Toui Io Context
  property_count: 19
  slug: toui-io-context
layout: provider
modified: '2026-11-26'
name: toui
nav: Providers
network: true
overview: 'toui is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Short Link, AI Integration, Analytics, Marketing, and Taiwan.


  The toui catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  toui''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: toui Plans Pricing
  plan_count: 3
  slug: toui-io-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: toui API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: toui-io-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 37.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: toui Domain Security
  slug: toui-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: toui Vulnerability Disclosure
  slug: toui-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: toui-io
tags:
- Short Link
- AI Integration
- Analytics
- Marketing
- Taiwan
website: https://toui.io/
---
