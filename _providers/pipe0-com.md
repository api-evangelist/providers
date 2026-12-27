---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pipe0 provides enrichment and search APIs.
  name: Pipe0 API
  slug: pipe0-api
- baseURL: https://api.pipe0.com
  baseurl_source: declared
  description: 'Pipe0 API Openapi API: 33 operations.'
  name: Pipe0 API Openapi API
  slug: pipe0-api-openapi-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/pipe0-com/rules/pipe0-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pipe0-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pipe0-com/json-ld/pipe0-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipe0-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipe0-com/vocabulary/pipe0-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipe0-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/pipe0-com/rate-limits/pipe0-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pipe0-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipe0-com/plans/pipe0-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipe0-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pipe0-com/data-model/pipe0-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipe0-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pipe0-com/conventions/pipe0-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipe0-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pipe0-com/authentication/pipe0-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipe0-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pipe0-com/errors/pipe0-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipe0-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipe0-com/conformance/pipe0-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipe0-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipe0-com/llms/pipe0-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipe0-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pipe0-com/well-known/pipe0-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipe0-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipe0-com/hosts/pipe0-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipe0-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipe0-com/vendors/pipe0-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipe0-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pipe0-com/packages/pipe0-com-packages.yml
  title: ''
  type: SDKs
  url: packages/pipe0-com-packages.yml
- group: build
  href: https://artifacts.apis.io/pipe0-com/packages/pipe0-com-packages.yml
  title: ''
  type: Packages
  url: packages/pipe0-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipe0.com/resources/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://pipe0.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipe0.com/resources/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://pipe0.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://pipe0.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://pipe0.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pipe0.com/docs/api
- group: auth
  href: https://artifacts.apis.io/pipe0-com/security/pipe0-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipe0-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipe0.com/
created: '2026-11-21'
description: pipe0 offers an AI‑driven platform that lets go‑to‑market (GTM) and product teams build and run automation workflows. The service provides spreadsheet‑like tables, MCP servers, and a stateless API for data enrichment, lead routing, and integration with CRM systems. Users can purchase credits on a pay‑as‑you‑go basis and export data at any size.
image: https://pipe0.com/opengraph-image
json_schemas:
- name: EffectsRequest
  property_count: 3
  slug: pipe0-com-effects-request
- name: EffectsResponse
  property_count: 9
  slug: pipe0-com-effects-response
- name: PipePayload
  property_count: 0
  slug: pipe0-com-pipe-payload
- name: PipesInputSchema
  property_count: 0
  slug: pipe0-com-pipes-input-schema
- name: PipesResponseSchema
  property_count: 8
  slug: pipe0-com-pipes-response-schema
- name: SearchResponseSchema
  property_count: 11
  slug: pipe0-com-search-response-schema
jsonld:
- class_count: 23
  name: Pipe0 Com Context
  property_count: 73
  slug: pipe0-com-context
layout: provider
modified: '2026-11-21'
name: pipe0
nav: Providers
network: true
overview: 'pipe0 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Openapi API, and 1 more. Tagged areas include GTM Automation, Data Enrichment, MCP Server, AI Platform, and Lead Routing.


  The pipe0 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pipe0''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: pipe0 Plans Pricing
  plan_count: 5
  slug: pipe0-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: pipe0 Rate Limits
  slug: pipe0-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: pipe0 API Rules
  rule_count: 40
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 7
  slug: pipe0-com-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.03
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: pipe0 Authentication
  slug: pipe0-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: pipe0 Domain Security
  slug: pipe0-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pipe0-com
tags:
- GTM Automation
- Data Enrichment
- MCP Server
- AI Platform
- Lead Routing
website: https://pipe0.com/
---
