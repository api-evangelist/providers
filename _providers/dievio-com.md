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
    agent_skills: documented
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
  score: 31.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to search and export leads via Dievio's B2B lead generation platform.
  name: Dievio API
  slug: dievio-api
- baseURL: https://dievio.com
  baseurl_source: declared
  description: 'Dievio API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-05); not the provider''s own document.'
  name: Dievio API
  slug: dievio-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/dievio-com/capabilities/dievio-com-capability-edges.yml
  title: Dievio Business Capability Map
  type: CapabilityMap
  url: capabilities/dievio-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/dievio-com/plans/dievio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dievio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dievio-com/rules/dievio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dievio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dievio-com/json-ld/dievio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dievio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dievio-com/vocabulary/dievio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dievio-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dievio-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dievio-com/data-model/dievio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dievio-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dievio-com/conventions/dievio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dievio-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dievio-com/authentication/dievio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dievio-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/dievio-com/conformance/dievio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dievio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dievio-com/llms/dievio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dievio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dievio-com/well-known/dievio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dievio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dievio-com/hosts/dievio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dievio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dievio-com/vendors/dievio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dievio-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dievio.com/terms
- group: operate
  title: ''
  type: Support
  url: https://dievio.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dievio.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://dievio.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://dievio.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dievio.com/api-reference/search
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dievio.com/getting-started/overview
- group: auth
  href: https://artifacts.apis.io/dievio-com/security/dievio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dievio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dievio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/59401719/2sBYHXQJMH
coverage:
  checked: '2026-11-05'
  detail: Documentation is public but no OpenAPI/AsyncAPI/GraphQL spec could be found despite probing known paths.
  evidence:
  - status: 200
    url: https://docs.dievio.com/api-reference/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Dievio provides a B2B lead generation platform that enables users to build targeted contact lists using advanced filters for company data, email addresses, phone numbers, and LinkedIn profiles. The service offers a free tier and paid plans with higher limits, and includes an API for programmatic access to search and export leads. It positions itself as a data enrichment tool for sales and marketing teams, emphasizing ease of use and integration capabilities across various workflows.
finops:
- has_sources: true
  method: derived
  name: Dievio Finops
  primary_unit: subscription
  service_category: ''
  slug: dievio-com-finops
  template: false
image: https://dievio.com/hero-dashboard-dark.png
json_schemas:
- name: PostApiLinkedinExportRequest
  property_count: 9
  slug: dievio-com-post-api-linkedin-export-request
- name: PostApiLinkedinExportResponse
  property_count: 2
  slug: dievio-com-post-api-linkedin-export-response
- name: PostApiPreviewRequest
  property_count: 3
  slug: dievio-com-post-api-preview-request
- name: PostApiPublicSearchRequest
  property_count: 4
  slug: dievio-com-post-api-public-search-request
- name: PostApiPublicSearchResponse
  property_count: 14
  slug: dievio-com-post-api-public-search-response
jsonld:
- class_count: 5
  name: Dievio Com Context
  property_count: 27
  slug: dievio-com-context
layout: provider
modified: '2026-11-05'
name: Dievio
nav: Providers
network: true
overview: 'Dievio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Lead Generation, Sales, Marketing, and Data.


  The Dievio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dievio''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Dievio Plans Pricing
  plan_count: 4
  slug: dievio-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Dievio API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: dievio-com-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 38.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.2
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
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
  name: Dievio Authentication
  slug: dievio-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dievio Domain Security
  slug: dievio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dievio-com
tags:
- B2B
- Lead Generation
- Sales
- Marketing
- Data
website: https://dievio.com/
---
