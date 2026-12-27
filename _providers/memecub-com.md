---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Memecub provides a meme search API and MCP endpoint.
  name: Memecub API
  slug: memecub-api
- description: 'memecub API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: memecub API
  slug: memecub-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/memecub-com/capabilities/memecub-com-capability-edges.yml
  title: memecub Business Capability Map
  type: CapabilityMap
  url: capabilities/memecub-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/memecub-com/plans/memecub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memecub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/memecub-com/rules/memecub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/memecub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/memecub-com/json-ld/memecub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memecub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/memecub-com/vocabulary/memecub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memecub-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/memecub-com/data-model/memecub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memecub-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/memecub-com/cli/memecub-com-cli.yml
  title: ''
  type: CLI
  url: cli/memecub-com-cli.yml
- group: design
  href: https://artifacts.apis.io/memecub-com/conformance/memecub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memecub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memecub-com/llms/memecub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memecub-com-llms.txt
- group: build
  href: https://artifacts.apis.io/memecub-com/mcp/memecub-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/memecub-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/memecub-com/mcp/memecub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/memecub-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/memecub-com/hosts/memecub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memecub-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://memecub.com/login
- group: auth
  href: https://artifacts.apis.io/memecub-com/security/memecub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memecub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memecub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://memecub.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://memecub.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memecub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memecub.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://memecub.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite developer docs being public.
  evidence:
  - status: 200
    url: https://memecub.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Memecub is a meme search engine and AI-powered meme generation platform that aggregates trending memes, offers a meme maker, and provides an API for developers to integrate meme creation and retrieval into their applications. It supports multiple AI tools, offers free credits, and targets both casual users and developers looking to enhance content with memes.
image: https://memecub.com/en/opengraph-image?5dc578aad77f9b5c
json_schemas:
- name: PostApiV1GenerateRequest
  property_count: 4
  slug: memecub-com-post-api-v1-generate-request
- name: PostApiV1MatchRequest
  property_count: 3
  slug: memecub-com-post-api-v1-match-request
- name: PostApiV1UploadsRequest
  property_count: 3
  slug: memecub-com-post-api-v1-uploads-request
jsonld:
- class_count: 3
  name: Memecub Com Context
  property_count: 10
  slug: memecub-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at memecub.com.
  name: memecub MCP Server
  slug: memecub-com-mcp-yml
modified: '2026-11-18'
name: memecub
nav: Providers
network: true
overview: 'memecub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Meme, Artificial Intelligence, Search, Generation, and Platform.


  The memecub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  memecub''s developer surface includes CLI, documentation, pricing, and 17 more developer resources.'
plans:
- name: memecub Plans Pricing
  plan_count: 4
  slug: memecub-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: memecub API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: memecub-com-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 33.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.7
    developer_ergonomics: 24.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
screenshot: https://apis.io/screenshots/memecub-com/memecub-com-2026-12-08T230711.png
security:
- kind: domain-security
  name: memecub Domain Security
  slug: memecub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memecub-com
tags:
- Meme
- Artificial Intelligence
- Search
- Generation
- Platform
- Company
website: https://memecub.com/
---
