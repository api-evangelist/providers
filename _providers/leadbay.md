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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Leadbay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Leadbay API
  slug: leadbay-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/leadbay/rules/leadbay-rules.yml
  title: ''
  type: Spectral
  url: rules/leadbay-rules.yml
- group: design
  href: https://artifacts.apis.io/leadbay/json-ld/leadbay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadbay-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadbay/vocabulary/leadbay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadbay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadbay/data-model/leadbay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadbay-data-model.yml
- group: auth
  href: https://artifacts.apis.io/leadbay/authentication/leadbay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadbay-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadbay/conformance/leadbay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadbay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadbay/llms/leadbay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadbay-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadbay/well-known/leadbay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadbay-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadbay/hosts/leadbay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leadbay-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadbay/vendors/leadbay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leadbay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadbay.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadbay.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://leadbay.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://leadbay.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://leadbay.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://leadbay.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/leadbay/security/leadbay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadbay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadbay.ai/
created: '2026-12-20'
description: Leadbay provides AI-powered company and person search, qualification, and enrichment directly within Claude and ChatGPT. It aggregates data from multiple sources to surface hard‑to‑find businesses and decision‑makers, offering free access to qualified leads for sales and marketing teams. Backed by Y Combinator, Leadbay aims to streamline prospecting with natural‑language queries, supporting both English and French, and delivering results with contact details, firmographics, and relevance scores.
image: https://leadbay.ai/opengraph-image-35z9bs?9b0e277731dd3828
json_schemas:
- name: PostV1FindCompaniesRequest
  property_count: 8
  slug: leadbay-post-v1-find-companies-request
- name: PostV1FindCompaniesResponse
  property_count: 5
  slug: leadbay-post-v1-find-companies-response
- name: PostV1FindPeopleRequest
  property_count: 7
  slug: leadbay-post-v1-find-people-request
- name: PostV1FindPeopleResponse
  property_count: 5
  slug: leadbay-post-v1-find-people-response
- name: PostV1QualifyCompaniesRequest
  property_count: 5
  slug: leadbay-post-v1-qualify-companies-request
- name: PostV1QualifyCompaniesResponse
  property_count: 5
  slug: leadbay-post-v1-qualify-companies-response
jsonld:
- class_count: 10
  name: Leadbay Context
  property_count: 25
  slug: leadbay-context
layout: provider
modified: '2026-12-20'
name: Leadbay
nav: Providers
network: true
overview: 'Leadbay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Search, Data Enrichment, Sales, and Marketing.


  The Leadbay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leadbay''s developer surface includes authentication, pricing, documentation, engineering blog, API reference, and 13 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Leadbay API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 1
  slug: leadbay-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.63
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 28.5
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Leadbay Authentication
  slug: leadbay-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Leadbay Domain Security
  slug: leadbay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leadbay
tags:
- Artificial Intelligence
- Search
- Data Enrichment
- Sales
- Marketing
- Company Data
website: https://leadbay.ai/
---
