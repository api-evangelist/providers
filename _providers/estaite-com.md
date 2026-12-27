---
access_model:
  confidence: high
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
  - rate-limits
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for accessing rental market data and owner leads as documented in the developer portal.
  name: Estaite API
  slug: estaite-api
- baseURL: https://mcp.estaite.com
  baseurl_source: declared
  description: 'Estaite Solutions API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Estaite Solutions API
  slug: estaite-com-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/estaite-com/rate-limits/estaite-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/estaite-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/estaite-com/plans/estaite-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/estaite-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/estaite-com/rules/estaite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/estaite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/estaite-com/json-ld/estaite-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/estaite-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/estaite-com/vocabulary/estaite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/estaite-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/estaite-com/data-model/estaite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/estaite-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/estaite-com/authentication/estaite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/estaite-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/estaite-com/errors/estaite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/estaite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/estaite-com/conformance/estaite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estaite-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/estaite-com/llms/estaite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estaite-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/estaite-com/well-known/estaite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estaite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/estaite-com/hosts/estaite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/estaite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/estaite-com/vendors/estaite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/estaite-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.estaite.com/reference/errors
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.estaite.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.estaite.com/
- group: auth
  href: https://artifacts.apis.io/estaite-com/security/estaite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estaite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estaite.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://estaite.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://estaite.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://estaite.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://estaite.com/privacy-policy/
coverage:
  checked: '2026-11-07'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC spec could be found.
  evidence:
  - status: 200
    url: https://docs.estaite.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Estaite Solutions provides owner leads for property managers, delivering monthly local rental market data published under your firm’s name. The service aggregates comprehensive rental information across the United States, enabling property managers to receive qualified owner leads directly into their pipeline, enhancing acquisition and outreach efforts.
json_schemas:
- name: PostResponse
  property_count: 1
  slug: estaite-com-post-response
jsonld:
- class_count: 1
  name: Estaite Com Context
  property_count: 1
  slug: estaite-com-context
layout: provider
modified: '2026-11-07'
name: Estaite Solutions
nav: Providers
network: true
overview: 'Estaite Solutions is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Lead Generation, Data Analytics, Property Management, and Software-as-a-Service.


  The Estaite Solutions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Estaite Solutions'' developer surface includes authentication, API reference, getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: Estaite Solutions Plans Pricing
  plan_count: 4
  slug: estaite-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 8
  name: Estaite Solutions Rate Limits
  slug: estaite-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Estaite Solutions API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: estaite-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 34.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.38
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.2
    catalog_earned_first_party: 24.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Estaite Solutions Authentication
  slug: estaite-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Estaite Solutions Domain Security
  slug: estaite-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: estaite-com
tags:
- Real Estate
- Lead Generation
- Data Analytics
- Property Management
- Software-as-a-Service
- Company
website: https://estaite.com/
---
