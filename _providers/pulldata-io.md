---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Pulldata REST API providing data extraction endpoints as documented.
  name: Pulldata API
  slug: pulldata-api
- baseURL: https://pdb.pulldata.io
  baseurl_source: declared
  description: 'Pulldata API as documented publicly: 42 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Pulldata API
  slug: pulldata-io-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/pulldata-io/plans/pulldata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pulldata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pulldata-io/rules/pulldata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pulldata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pulldata-io/json-ld/pulldata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pulldata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pulldata-io/vocabulary/pulldata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pulldata-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pulldata-io/data-model/pulldata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pulldata-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pulldata-io/changelog/pulldata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pulldata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pulldata-io/conventions/pulldata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pulldata-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pulldata-io/authentication/pulldata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pulldata-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pulldata-io/conformance/pulldata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pulldata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pulldata-io/llms/pulldata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pulldata-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pulldata-io/hosts/pulldata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pulldata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pulldata-io/vendors/pulldata-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pulldata-io-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://app.pulldata.io/playground
- group: operate
  title: ''
  type: Roadmap
  url: https://www.pulldata.io/roadmap
- group: start
  title: ''
  type: Login
  url: https://app.pulldata.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.pulldata.io/changelog
- group: auth
  href: https://artifacts.apis.io/pulldata-io/security/pulldata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulldata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pulldata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pulldata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.pulldata.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pulldata.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pulldata.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.pulldata.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://www.pulldata.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pulldata.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pulldata.io/terms-of-service
coverage:
  checked: '2026-11-22'
  detail: Documentation provides HTML reference pages but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.pulldata.io/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Pulldata provides no-code tools and APIs to extract data from top web platforms such as Google Maps, social media, and business directories. Users can scrape leads, emails, and company information into clean spreadsheets, paying per successful row. The service offers a free $10 credit, various pricing plans, and supports REST API v1 with Model Context Protocol for AI integration.
image: https://www.pulldata.io/opengraph-image?9b29ed2557d6c72d
json_schemas:
- name: PostV1WalletRequest
  property_count: 2
  slug: pulldata-io-post-v1-wallet-request
- name: PostV1WalletResponse
  property_count: 2
  slug: pulldata-io-post-v1-wallet-response
jsonld:
- class_count: 2
  name: Pulldata Io Context
  property_count: 2
  slug: pulldata-io-context
layout: provider
modified: '2026-11-22'
name: Pulldata
nav: Providers
network: true
overview: 'Pulldata is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Extraction, No-Code, Lead Generation, and Web Scraping.


  The Pulldata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pulldata''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, pricing, and 19 more developer resources.'
plans:
- name: Pulldata Plans Pricing
  plan_count: 3
  slug: pulldata-io-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Pulldata API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: pulldata-io-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 40.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.29
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pulldata Authentication
  slug: pulldata-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pulldata Domain Security
  slug: pulldata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pulldata-io
tags:
- Data Extraction
- No-Code
- Lead Generation
- Web Scraping
website: https://pulldata.io/
---
