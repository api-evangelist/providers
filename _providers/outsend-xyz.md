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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides endpoint GET /api/company/lookup to retrieve legal identity of French companies.
  name: Company Lookup API
  slug: company-lookup-api
- description: 'Outsend API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Outsend API
  slug: outsend-xyz-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/outsend-xyz/rules/outsend-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/outsend-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/outsend-xyz/json-ld/outsend-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outsend-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/outsend-xyz/vocabulary/outsend-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outsend-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/outsend-xyz/data-model/outsend-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outsend-xyz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/outsend-xyz/security/outsend-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/outsend-xyz-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/outsend-xyz/conformance/outsend-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outsend-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outsend-xyz/llms/outsend-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outsend-xyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/outsend-xyz/well-known/outsend-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/outsend-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/outsend-xyz/well-known/outsend-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outsend-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/outsend-xyz/hosts/outsend-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outsend-xyz-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://outsend.xyz/en/login
- group: start
  title: ''
  type: GettingStarted
  url: https://outsend.xyz/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/outsend-xyz/security/outsend-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/outsend-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/outsend-xyz/security/outsend-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outsend-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outsend.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://outsend.xyz/docs
- group: company
  title: ''
  type: Blog
  url: https://outsend.xyz/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://outsend.xyz/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outsend.xyz/en/conditions
- group: commercial
  title: ''
  type: TermsOfSale
  url: https://outsend.xyz/en/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outsend.xyz/en/confidentialite
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://outsend.xyz/mcp
  - status: 200
    url: https://outsend.xyz/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Outsend provides a free B2B prospecting platform that scrapes Google Maps listings, extracts emails, verifies deliverability, and enriches data with legal, social, and technology information. Users can run real‑time website analyses, export results in CSV, JSON or XLSX, and access advanced features such as anti‑bounce verification, brand logo extraction, and ad detection without creating an account.
image: https://outsend.xyz/static/icons/og-image.png
json_schemas:
- name: GetApiAuthMeExportResponse
  property_count: 3
  slug: outsend-xyz-get-api-auth-me-export-response
- name: PostApiAuthSignupRequest
  property_count: 5
  slug: outsend-xyz-post-api-auth-signup-request
- name: PostApiEstimateRequest
  property_count: 9
  slug: outsend-xyz-post-api-estimate-request
- name: PostApiEstimateResponse
  property_count: 8
  slug: outsend-xyz-post-api-estimate-response
- name: PostApiJobsRequest
  property_count: 9
  slug: outsend-xyz-post-api-jobs-request
- name: PostApiJobsTypeRequest
  property_count: 6
  slug: outsend-xyz-post-api-jobs-type-request
jsonld:
- class_count: 36
  name: Outsend Xyz Context
  property_count: 61
  slug: outsend-xyz-context
layout: provider
modified: '2026-11-20'
name: Outsend
nav: Providers
network: true
overview: 'Outsend is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Prospecting, Data Enrichment, and Web Scraping.


  The Outsend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Outsend''s developer surface includes getting-started guide, documentation, engineering blog, pricing, and 17 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Outsend API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: outsend-xyz-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 29.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.61
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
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
  name: Outsend Domain Security
  slug: outsend-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Outsend Vulnerability Disclosure
  slug: outsend-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: outsend-xyz
tags:
- B2B
- Prospecting
- Data Enrichment
- Web Scraping
website: https://outsend.xyz/
---
