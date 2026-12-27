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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://connect.iprally.com
  baseurl_source: declared
  description: Iprally API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: Iprally API
  slug: iprally-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/iprally/rules/iprally-rules.yml
  title: ''
  type: Spectral
  url: rules/iprally-rules.yml
- group: design
  href: https://artifacts.apis.io/iprally/json-ld/iprally-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iprally-context.jsonld
- group: design
  href: https://artifacts.apis.io/iprally/vocabulary/iprally-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iprally-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iprally/data-model/iprally-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iprally-data-model.yml
- group: auth
  href: https://artifacts.apis.io/iprally/authentication/iprally-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iprally-authentication.yml
- group: design
  href: https://artifacts.apis.io/iprally/conformance/iprally-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iprally-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iprally/llms/iprally-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iprally-llms.txt
- group: auth
  href: https://artifacts.apis.io/iprally/well-known/iprally-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iprally-help-security.txt
- group: agent
  href: https://artifacts.apis.io/iprally/well-known/iprally-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iprally-well-known.yml
- group: other
  href: https://artifacts.apis.io/iprally/hosts/iprally-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iprally-hosts.yml
- group: other
  href: https://artifacts.apis.io/iprally/vendors/iprally-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iprally-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.iprally.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iprally.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.iprally.com/security/vulnerability-disclosure
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iprally.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iprally.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.iprally.com/news
- group: start
  title: ''
  type: Login
  url: https://login.iprally.com/u/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.iprally.com/en/articles/16034656-setup-for-personal-accounts
- group: docs
  title: ''
  type: Documentation
  url: https://help.iprally.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iprally
- group: auth
  href: https://artifacts.apis.io/iprally/security/iprally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iprally-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iprally.com
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the API host (api.iprally.com) despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.iprally.com/openapi.json
  - status: 404
    url: https://api.iprally.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: IPRally provides a patent search and intelligence platform that helps professionals find, understand, and protect intellectual property. Founded in 2018, the service combines AI-driven prior‑art discovery, freedom‑to‑operate analysis, and drafting assistance across major patent offices. It serves corporate IP teams, law firms, and innovators, offering a searchable database, analytics dashboards, and an MCP/API for integration into workflows. The platform emphasizes speed, accuracy, and compliance, aiming to reduce patent research time by up to 75% for its customers.
image: https://cdn.prod.website-files.com/6a61f83dd6519b24eb655fde/6ad92a8f2eb98d1ee52c18b1_Social%20Share-Homepage.jpg
json_schemas:
- name: PostApiV1SearchRequest
  property_count: 2
  slug: iprally-post-api-v1-search-request
jsonld:
- class_count: 1
  name: Iprally Context
  property_count: 2
  slug: iprally-context
layout: provider
modified: '2026-12-04'
name: Iprally
nav: Providers
network: true
overview: 'Iprally is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Patents, Search, Intelligence, Law, and Artificial Intelligence.


  The Iprally catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Iprally''s developer surface includes authentication, pricing, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Iprally API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: iprally-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 35.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 32.6
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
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
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iprally/iprally-2026-12-08T221231.png
security:
- kind: authentication
  name: Iprally Authentication
  slug: iprally-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Iprally Domain Security
  slug: iprally-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: iprally
tags:
- Patents
- Search
- Intelligence
- Law
- Artificial Intelligence
website: https://www.iprally.com
---
