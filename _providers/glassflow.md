---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GlassFlow API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: GlassFlow API
  slug: glassflow-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/glassflow/plans/glassflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glassflow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/glassflow/rules/glassflow-rules.yml
  title: ''
  type: Spectral
  url: rules/glassflow-rules.yml
- group: design
  href: https://artifacts.apis.io/glassflow/json-ld/glassflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glassflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/glassflow/vocabulary/glassflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glassflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/glassflow/data-model/glassflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glassflow-data-model.yml
- group: operate
  href: https://artifacts.apis.io/glassflow/changelog/glassflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/glassflow-changelog.yml
- group: design
  href: https://artifacts.apis.io/glassflow/conformance/glassflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glassflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glassflow/llms/glassflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glassflow-llms.txt
- group: other
  href: https://artifacts.apis.io/glassflow/hosts/glassflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glassflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/glassflow/vendors/glassflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glassflow-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glassflow.ai/rius/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glassflow
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.glassflow.ai/rius/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://docs.glassflow.ai/tares/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.glassflow.ai/rius/quickstart
- group: auth
  href: https://artifacts.apis.io/glassflow/security/glassflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glassflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glassflow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.glassflow.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.glassflow.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glassflow.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glassflow.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.glassflow.ai/contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glassflow/tares
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glassflow/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glassflow/rius-coding-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glassflow/arche-design
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glassflow/arche-ui
coverage:
  checked: '2026-11-16'
  detail: Documentation is provided as HTML pages without any publicly accessible OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.glassflow.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: GlassFlow provides infrastructure for AI agents, offering data pipelines, observability, and tools like Tares and Rius to collect, store, and analyze agent interactions. Their platform enables reliable production deployment of AI agents, with features for tracing, cost monitoring, and multi‑tenant observability, helping teams debug and improve agent performance at scale.
image: https://framerusercontent.com/assets/PTY3z7Ur6ZW6KXa0gAPOKvtrsw.jpg
json_schemas:
- name: PostApiKeysRequest
  property_count: 3
  slug: glassflow-post-api-keys-request
- name: PostApiProjectsIdKeysRequest
  property_count: 2
  slug: glassflow-post-api-projects-id-keys-request
- name: PostApiSourcesRequest
  property_count: 11
  slug: glassflow-post-api-sources-request
- name: PostRequest
  property_count: 3
  slug: glassflow-post-request
- name: PostV1TracesRequest
  property_count: 2
  slug: glassflow-post-v1-traces-request
- name: PostV1TracesResponse
  property_count: 8
  slug: glassflow-post-v1-traces-response
jsonld:
- class_count: 8
  name: Glassflow Context
  property_count: 14
  slug: glassflow-context
layout: provider
modified: '2026-11-16'
name: GlassFlow
nav: Providers
network: true
overview: 'GlassFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Observability, Data Infrastructure, and Agents.


  The GlassFlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GlassFlow''s developer surface includes changelog, pricing, API reference, getting-started guide, documentation, engineering blog, support, and 20 more developer resources.'
plans:
- name: GlassFlow Plans Pricing
  plan_count: 3
  slug: glassflow-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: GlassFlow API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: glassflow-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 36.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 36.6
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glassflow/glassflow-2026-12-08T212443.png
security:
- kind: domain-security
  name: GlassFlow Domain Security
  slug: glassflow-domain-security
  summary_line: TLSv1.3 · HSTS
slug: glassflow
tags:
- Company
- Artificial Intelligence
- Observability
- Data Infrastructure
- Agents
website: https://glassflow.ai/
---
