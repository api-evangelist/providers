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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for supply‑chain intelligence, providing graph nodes, relationships and analysis.
  name: ForcedAlpha REST API
  slug: forcedalpha-rest-api
- description: 'Forced Alpha API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Forced Alpha API
  slug: forcedalpha-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/forcedalpha-com/plans/forcedalpha-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forcedalpha-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forcedalpha-com/rules/forcedalpha-com-rules.yml
  title: ''
  type: Spectral
  url: rules/forcedalpha-com-rules.yml
- group: design
  href: https://artifacts.apis.io/forcedalpha-com/json-ld/forcedalpha-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forcedalpha-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/forcedalpha-com/vocabulary/forcedalpha-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forcedalpha-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forcedalpha-com/data-model/forcedalpha-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forcedalpha-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/forcedalpha-com/authentication/forcedalpha-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forcedalpha-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/forcedalpha-com/conformance/forcedalpha-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forcedalpha-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forcedalpha-com/llms/forcedalpha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forcedalpha-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/forcedalpha-com/well-known/forcedalpha-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forcedalpha-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/forcedalpha-com/hosts/forcedalpha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forcedalpha-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/forcedalpha-com/vendors/forcedalpha-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forcedalpha-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forcedalpha.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://forcedalpha.com/login/
- group: auth
  href: https://artifacts.apis.io/forcedalpha-com/security/forcedalpha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forcedalpha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forcedalpha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://forcedalpha.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://forcedalpha.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forcedalpha.com/terms/
- group: auth
  href: https://artifacts.apis.io/forcedalpha-com/security/forcedalpha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forcedalpha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forcedalpha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://forcedalpha.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://forcedalpha.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forcedalpha.com/terms/
coverage:
  checked: '2026-11-08'
  detail: API documentation is rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://forcedalpha.com/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Forced Alpha provides portfolio supply‑chain intelligence, helping investors identify hidden common suppliers, material bottlenecks, and physical‑shock pathways across public‑equity portfolios. Their platform delivers evidence‑graded data to support risk assessment and strategic decision‑making in investment management.
image: https://forcedalpha.com/images/og-default.png
json_schemas:
- name: GetApiV1IntelligenceCascadeAxtiResponse
  property_count: 2
  slug: forcedalpha-com-get-api-v1-intelligence-cascade-axti-response
- name: GetApiV1NodesSearchResponse
  property_count: 3
  slug: forcedalpha-com-get-api-v1-nodes-search-response
- name: GetApiV1VerifyAxtiResponse
  property_count: 3
  slug: forcedalpha-com-get-api-v1-verify-axti-response
- name: GetV1VerifyNodeidResponse
  property_count: 3
  slug: forcedalpha-com-get-v1-verify-nodeid-response
- name: PostV1VerifyClaimRequest
  property_count: 1
  slug: forcedalpha-com-post-v1-verify-claim-request
jsonld:
- class_count: 5
  name: Forcedalpha Com Context
  property_count: 4
  slug: forcedalpha-com-context
layout: provider
modified: '2026-11-08'
name: Forced Alpha
nav: Providers
network: true
overview: 'Forced Alpha is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Investment, Data Intelligence, and Portfolio.


  The Forced Alpha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Forced Alpha''s developer surface includes authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: Forced Alpha Plans Pricing
  plan_count: 3
  slug: forcedalpha-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Forced Alpha API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 3
  slug: forcedalpha-com-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 31.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.23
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
    contract_quality: 24.4
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forcedalpha-com/forcedalpha-com-2026-12-08T210410.png
security:
- kind: authentication
  name: Forced Alpha Authentication
  slug: forcedalpha-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Forced Alpha Domain Security
  slug: forcedalpha-com-domain-security
  summary_line: TLSv1.3
slug: forcedalpha-com
tags:
- Company
- Supply Chain
- Investment
- Data Intelligence
- Portfolio
website: https://forcedalpha.com/
---
