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
- description: Programmatic access to contract data via a REST API as documented in the developer portal.
  name: Renewly API
  slug: renewly-api
- description: 'Renewly API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Renewly API
  slug: renewly-gg-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/renewly-gg/plans/renewly-gg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renewly-gg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/renewly-gg/rules/renewly-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/renewly-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/renewly-gg/json-ld/renewly-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/renewly-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/renewly-gg/vocabulary/renewly-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/renewly-gg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/renewly-gg/data-model/renewly-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/renewly-gg-data-model.yml
- group: auth
  href: https://artifacts.apis.io/renewly-gg/authentication/renewly-gg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/renewly-gg-authentication.yml
- group: design
  href: https://artifacts.apis.io/renewly-gg/conformance/renewly-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/renewly-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/renewly-gg/llms/renewly-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renewly-gg-llms.txt
- group: auth
  href: https://artifacts.apis.io/renewly-gg/well-known/renewly-gg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/renewly-gg-security.txt
- group: agent
  href: https://artifacts.apis.io/renewly-gg/well-known/renewly-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/renewly-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/renewly-gg/hosts/renewly-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/renewly-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/renewly-gg/vendors/renewly-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/renewly-gg-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://renewly.gg/trust
- group: auth
  title: ''
  type: Security
  url: https://renewly.gg/security
- group: start
  title: ''
  type: Login
  url: https://renewly.gg/auth/login
- group: auth
  href: https://artifacts.apis.io/renewly-gg/security/renewly-gg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/renewly-gg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/renewly-gg/security/renewly-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renewly-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renewly.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://renewly.gg/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://renewly.gg/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://renewly.gg/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://renewly.gg/help
- group: company
  title: ''
  type: Blog
  url: https://renewly.gg/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://renewly.gg/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renewly.gg/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renewly.gg/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://renewly.gg/api/mcp
  - status: 200
    url: https://renewly.gg/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Renewly provides a focused vendor contract renewal tracking service. It helps finance, procurement and IT teams monitor contract renewal dates, notice periods and auto‑renewal clauses. Users upload PDFs, the platform extracts key dates and sends alerts 90, 60, 30 and 7 days before deadlines. The SaaS is bootstrapped, self‑funded, based in London, and aims to be a lightweight alternative to full CLM systems.
image: https://renewly.gg/og/og-default.png?v=23
json_schemas:
- name: GetApiV1ContractsIdResponse
  property_count: 2
  slug: renewly-gg-get-api-v1-contracts-id-response
- name: PostApiV1ContractsExportRequest
  property_count: 2
  slug: renewly-gg-post-api-v1-contracts-export-request
- name: PostApiV1ContractsExportResponse
  property_count: 1
  slug: renewly-gg-post-api-v1-contracts-export-response
- name: PostApiV1ContractsRequest
  property_count: 1
  slug: renewly-gg-post-api-v1-contracts-request
- name: PostApiV1ContractsResponse
  property_count: 2
  slug: renewly-gg-post-api-v1-contracts-response
jsonld:
- class_count: 5
  name: Renewly Gg Context
  property_count: 4
  slug: renewly-gg-context
layout: provider
modified: '2026-11-23'
name: Renewly
nav: Providers
network: true
overview: 'Renewly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Vendor Management, Contract Renewal, Automation, and B2B.


  The Renewly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Renewly''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Renewly Plans Pricing
  plan_count: 4
  slug: renewly-gg-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Renewly API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: renewly-gg-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 40.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Renewly Authentication
  slug: renewly-gg-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Renewly Domain Security
  slug: renewly-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Renewly Vulnerability Disclosure
  slug: renewly-gg-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: renewly-gg
tags:
- Software-as-a-Service
- Vendor Management
- Contract Renewal
- Automation
- B2B
website: https://renewly.gg/
---
