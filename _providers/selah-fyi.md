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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Selah Agentic Access
  operation_count: 1
  slug: selah-fyi-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: Price a brand deal from a raw outreach message, or recompute totals from edited deliverables without burning quota.
  name: Selah Quotes API
  slug: selah-fyi-quotes-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/selah-fyi/agentic-access/selah-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/selah-fyi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/selah-fyi/plans/selah-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selah-fyi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/selah-fyi/rules/selah-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/selah-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/selah-fyi/json-ld/selah-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/selah-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/selah-fyi/vocabulary/selah-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selah-fyi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/selah-fyi/data-model/selah-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selah-fyi-data-model.yml
- group: design
  href: https://artifacts.apis.io/selah-fyi/errors/selah-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/selah-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/selah-fyi/conformance/selah-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selah-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selah-fyi/llms/selah-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selah-fyi-llms.txt
- group: agent
  href: https://artifacts.apis.io/selah-fyi/mcp/selah-fyi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/selah-fyi-mcp.yml
- group: other
  href: https://artifacts.apis.io/selah-fyi/hosts/selah-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/selah-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/selah-fyi/vendors/selah-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/selah-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.selah.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.selah.fyi/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.selah.fyi/pricing
- group: start
  title: ''
  type: Login
  url: https://www.selah.fyi/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.selah.fyi/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.selah.fyi/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.selah.fyi/docs/api
- group: auth
  href: https://artifacts.apis.io/selah-fyi/authentication/selah-fyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selah-fyi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/selah-fyi/security/selah-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selah-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selah.fyi/
created: '2026-11-24'
description: Selah provides a brand‑deal pricing engine for content creators, offering calculators that generate defensible rates for brand collaborations. Founded by software engineer Brandon Bedford, the platform helps creators price deliverables, usage rights, exclusivity, and audience value, aiming to close the information gap between creators and brands. It offers free demos, a suite of calculators, and an API for integration.
image: https://www.selah.fyi/selah-social-preview.png?v=2
json_schemas:
- name: QuoteResult
  property_count: 13
  slug: selah-fyi-quote-result
jsonld:
- class_count: 5
  name: Selah Fyi Context
  property_count: 37
  slug: selah-fyi-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.selah.fyi requiring an API key.
  name: Selah MCP Server
  slug: selah-fyi-mcp-yml
modified: '2026-11-24'
name: Selah
nav: Providers
network: true
overview: 'Selah publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Quotes API. Tagged areas include Pricing and Brand Deals.


  The Selah catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Selah''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 17 more developer resources.'
plans:
- name: Selah Plans Pricing
  plan_count: 3
  slug: selah-fyi-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Selah API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: selah-fyi-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.2
    catalog_earned_first_party: 12.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 30.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Selah Authentication
  slug: selah-fyi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Selah Domain Security
  slug: selah-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: selah-fyi
tags:
- Pricing
- Brand Deals
website: https://selah.fyi/
---
