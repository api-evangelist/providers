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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://agent.parse.gl
  baseurl_source: declared
  description: 'Parse API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Parse API
  slug: parse-gl-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/parse-gl/rules/parse-gl-rules.yml
  title: ''
  type: Spectral
  url: rules/parse-gl-rules.yml
- group: design
  href: https://artifacts.apis.io/parse-gl/json-ld/parse-gl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parse-gl-context.jsonld
- group: design
  href: https://artifacts.apis.io/parse-gl/vocabulary/parse-gl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parse-gl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parse-gl/data-model/parse-gl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parse-gl-data-model.yml
- group: auth
  href: https://artifacts.apis.io/parse-gl/authentication/parse-gl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parse-gl-authentication.yml
- group: design
  href: https://artifacts.apis.io/parse-gl/conformance/parse-gl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parse-gl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parse-gl/llms/parse-gl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parse-gl-llms.txt
- group: agent
  href: https://artifacts.apis.io/parse-gl/well-known/parse-gl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parse-gl-well-known.yml
- group: other
  href: https://artifacts.apis.io/parse-gl/hosts/parse-gl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parse-gl-hosts.yml
- group: other
  href: https://artifacts.apis.io/parse-gl/vendors/parse-gl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parse-gl-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://parse.gl/login
- group: start
  title: ''
  type: GettingStarted
  url: https://parse.gl/docs/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://parse.gl/docs/changelog
- group: auth
  href: https://artifacts.apis.io/parse-gl/security/parse-gl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parse-gl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parse.gl/
- group: docs
  title: ''
  type: Documentation
  url: https://parse.gl/docs
- group: company
  title: ''
  type: Blog
  url: https://parse.gl/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://parse.gl/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parse.gl/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parse.gl/privacy
created: '2026-11-20'
description: Parse provides an AI‑powered workspace that lets agents like Claude, ChatGPT and Cursor share a unified environment for market research, drafting edits, and pitch creation. Users can collaborate in real‑time, access shared data, and leverage integrated tools to boost productivity and visibility across AI platforms.
image: https://parse.gl/api/og/home
json_schemas:
- name: PostV1ToolsCheckBrandRequest
  property_count: 1
  slug: parse-gl-post-v1-tools-check-brand-request
- name: PostV1ToolsQueryMetricsRequest
  property_count: 5
  slug: parse-gl-post-v1-tools-query-metrics-request
- name: PostV1ToolsResolveIdsRequest
  property_count: 2
  slug: parse-gl-post-v1-tools-resolve-ids-request
- name: PostV1ToolsSearchAnswersRequest
  property_count: 3
  slug: parse-gl-post-v1-tools-search-answers-request
- name: PostV1ToolsSearchCitedPagesRequest
  property_count: 3
  slug: parse-gl-post-v1-tools-search-cited-pages-request
- name: PostV1WorkspacesClaimRequest
  property_count: 1
  slug: parse-gl-post-v1-workspaces-claim-request
jsonld:
- class_count: 6
  name: Parse Gl Context
  property_count: 10
  slug: parse-gl-context
layout: provider
modified: '2026-11-20'
name: Parse
nav: Providers
network: true
overview: 'Parse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Visibility, Market Research, Citation Tracking, AI Agents, and Pricing.


  The Parse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parse''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, pricing, and 14 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Parse API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: parse-gl-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 32.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Parse Authentication
  slug: parse-gl-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Parse Domain Security
  slug: parse-gl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parse-gl
tags:
- AI Visibility
- Market Research
- Citation Tracking
- AI Agents
- Pricing
website: https://parse.gl/
---
