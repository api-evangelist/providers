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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: false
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Method provides an API to read saved Methods, manage runs, and access benchmarking data.
  name: Method API
  slug: method-api-2
- baseURL: https://app.withmethod.ai
  baseurl_source: declared
  description: Method API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Method API
  slug: method-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/method/plans/method-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/method-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/method/rules/method-rules.yml
  title: ''
  type: Spectral
  url: rules/method-rules.yml
- group: design
  href: https://artifacts.apis.io/method/json-ld/method-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/method-context.jsonld
- group: design
  href: https://artifacts.apis.io/method/vocabulary/method-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/method-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/method/data-model/method-data-model.yml
  title: ''
  type: DataModel
  url: data-model/method-data-model.yml
- group: build
  href: https://artifacts.apis.io/method/cli/method-cli.yml
  title: ''
  type: CLI
  url: cli/method-cli.yml
- group: auth
  href: https://artifacts.apis.io/method/authentication/method-authentication.yml
  title: ''
  type: Authentication
  url: authentication/method-authentication.yml
- group: design
  href: https://artifacts.apis.io/method/conformance/method-conformance.yml
  title: ''
  type: Conformance
  url: conformance/method-conformance.yml
- group: agent
  href: https://artifacts.apis.io/method/llms/method-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/method-llms.txt
- group: other
  href: https://artifacts.apis.io/method/a2a/method-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/method-a2a.yml
- group: agent
  href: https://artifacts.apis.io/method/well-known/method-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/method-well-known.yml
- group: other
  href: https://artifacts.apis.io/method/hosts/method-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/method-hosts.yml
- group: other
  href: https://artifacts.apis.io/method/vendors/method-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/method-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.withmethod.ai/guides/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://docs.withmethod.ai/api-reference/overview
- group: auth
  href: https://artifacts.apis.io/method/security/method-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/method-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withmethod.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withmethod.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.withmethod.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withmethod.ai/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://withmethod.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/method-ai-hq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withmethod.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withmethod.ai/privacy/
coverage:
  checked: '2026-12-22'
  detail: API documentation is reachable but no OpenAPI, AsyncAPI, GraphQL, or MCP spec is publicly available without authentication.
  evidence:
  - status: 401
    url: https://api.withmethod.ai/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Method provides a platform to measure, benchmark, and improve AI agents in production. It collects real usage logs, creates reproducible benchmarks, and enables teams to test changes before deployment, ensuring higher quality and compliance. Backed by Y Combinator, Method helps organizations iterate on AI agents with data-driven insights and robust tooling.
image: https://withmethod.ai/brand/art-steps.webp
json_schemas:
- name: GetTicketsIdResponse
  property_count: 3
  slug: method-get-tickets-id-response
- name: PatchTicketsIdRequest
  property_count: 4
  slug: method-patch-tickets-id-request
- name: PatchTicketsIdResponse
  property_count: 3
  slug: method-patch-tickets-id-response
- name: PostApiWorkspaceMethodsIdRestoreRequest
  property_count: 2
  slug: method-post-api-workspace-methods-id-restore-request
- name: PutApiCliMethodsIdVersionsVersionidRequest
  property_count: 4
  slug: method-put-api-cli-methods-id-versions-versionid-request
- name: PutApiCliRunsIdRequest
  property_count: 4
  slug: method-put-api-cli-runs-id-request
jsonld:
- class_count: 9
  name: Method Context
  property_count: 18
  slug: method-context
layout: provider
modified: '2026-12-21'
name: Method
nav: Providers
network: true
overview: 'Method is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Benchmarking, Data, and Platform.


  The Method catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Method''s developer surface includes CLI, authentication, pricing, API reference, documentation, getting-started guide, engineering blog, and 17 more developer resources.'
plans:
- name: Method Plans Pricing
  plan_count: 2
  slug: method-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Method API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: method-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 38.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 4.8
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Method Authentication
  slug: method-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Method Domain Security
  slug: method-domain-security
  summary_line: TLSv1.3 · DMARC
slug: method
tags:
- Company
- Artificial Intelligence
- Benchmarking
- Data
- Platform
website: https://withmethod.ai/
---
