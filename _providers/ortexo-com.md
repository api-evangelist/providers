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
- description: Developer portal providing access to Ortexo legislative data APIs.
  name: Ortexo API
  slug: ortexo-api
- baseURL: https://api.ortexo.com
  baseurl_source: declared
  description: 'Ortexo API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Ortexo API
  slug: ortexo-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/ortexo-com/plans/ortexo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ortexo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ortexo-com/rules/ortexo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ortexo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ortexo-com/json-ld/ortexo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ortexo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ortexo-com/vocabulary/ortexo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ortexo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ortexo-com/data-model/ortexo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ortexo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ortexo-com/conformance/ortexo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ortexo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ortexo-com/llms/ortexo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ortexo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ortexo-com/well-known/ortexo-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ortexo-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/ortexo-com/well-known/ortexo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ortexo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ortexo-com/hosts/ortexo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ortexo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ortexo-com/vendors/ortexo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ortexo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ortexo.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://ortexo.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ortexo.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://ortexo.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://ortexo.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ortexo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ortexo
- group: auth
  href: https://artifacts.apis.io/ortexo-com/security/ortexo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ortexo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ortexo.com/
created: '2026-11-20'
description: Ortexo is a Romanian AI-powered legislative platform that provides comprehensive access to Romanian and European legal texts, including laws, regulations, and case law. The service offers AI agents that can search, read, and answer questions with cited legal articles, supporting lawyers, businesses, and citizens in navigating complex legal information. It integrates official sources such as the Monitorul Oficial, Portal Just, and EUR‑Lex, ensuring up‑to‑date and verified content across a large corpus of documents.
image: https://ortexo.com/og/ortexo-seara-37c89f35fd.png
json_schemas:
- name: GetApiToolsV1BalanceResponse
  property_count: 6
  slug: ortexo-com-get-api-tools-v1-balance-response
- name: PostApiAgentV1TurnRequest
  property_count: 2
  slug: ortexo-com-post-api-agent-v1-turn-request
- name: PostApiAgentV1TurnResponse
  property_count: 10
  slug: ortexo-com-post-api-agent-v1-turn-response
- name: PostApiToolsV1LookupResponse
  property_count: 2
  slug: ortexo-com-post-api-tools-v1-lookup-response
- name: PostApiToolsV1SearchJurisprudenceResponse
  property_count: 2
  slug: ortexo-com-post-api-tools-v1-search-jurisprudence-response
- name: PostApiToolsV1SearchRequest
  property_count: 2
  slug: ortexo-com-post-api-tools-v1-search-request
jsonld:
- class_count: 16
  name: Ortexo Com Context
  property_count: 28
  slug: ortexo-com-context
layout: provider
modified: '2026-11-20'
name: Ortexo
nav: Providers
network: true
overview: 'Ortexo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Romanian, Legislative, and Platform.


  The Ortexo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ortexo''s developer surface includes pricing, documentation, and 18 more developer resources.'
plans:
- name: Ortexo Plans Pricing
  plan_count: 4
  slug: ortexo-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Ortexo API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: ortexo-com-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.83
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 31.8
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ortexo Domain Security
  slug: ortexo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ortexo-com
tags:
- Legal Tech
- Artificial Intelligence
- Romanian
- Legislative
- Platform
website: https://ortexo.com/
---
