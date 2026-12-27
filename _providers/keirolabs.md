---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.keirolabs.cloud
  baseurl_source: declared
  description: 'Keirolabs API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Keirolabs API
  slug: keirolabs-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/keirolabs/capabilities/keirolabs-capability-edges.yml
  title: Keirolabs Business Capability Map
  type: CapabilityMap
  url: capabilities/keirolabs-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/keirolabs/plans/keirolabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keirolabs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keirolabs/rules/keirolabs-rules.yml
  title: ''
  type: Spectral
  url: rules/keirolabs-rules.yml
- group: design
  href: https://artifacts.apis.io/keirolabs/json-ld/keirolabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keirolabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/keirolabs/vocabulary/keirolabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keirolabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keirolabs/data-model/keirolabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keirolabs-data-model.yml
- group: auth
  href: https://artifacts.apis.io/keirolabs/authentication/keirolabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keirolabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/keirolabs/conformance/keirolabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keirolabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keirolabs/llms/keirolabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keirolabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/keirolabs/mcp/keirolabs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keirolabs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/keirolabs/well-known/keirolabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keirolabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/keirolabs/hosts/keirolabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keirolabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/keirolabs/vendors/keirolabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keirolabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/keirolabs/packages/keirolabs-packages.yml
  title: ''
  type: SDKs
  url: packages/keirolabs-packages.yml
- group: build
  href: https://artifacts.apis.io/keirolabs/packages/keirolabs-packages.yml
  title: ''
  type: Packages
  url: packages/keirolabs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keirolabs.cloud/terms
- group: operate
  title: ''
  type: Support
  url: https://keirolabs.cloud/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keirolabs.cloud/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keirolabs.cloud/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keirolabs
- group: company
  title: ''
  type: Blog
  url: https://blog.keirolabs.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://www.keirolabs.cloud/docs/api-reference
- group: start
  title: ''
  type: Login
  url: https://platform.keirolabs.cloud/login
- group: start
  title: ''
  type: SignUp
  url: https://platform.keirolabs.cloud/register?src=docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.keirolabs.cloud/quickstart
- group: auth
  href: https://artifacts.apis.io/keirolabs/security/keirolabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keirolabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keirolabs.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keirolabs.cloud
coverage:
  checked: '2026-11-08'
  detail: Documentation is rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.keirolabs.cloud/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Keirolabs provides a web search and extraction platform designed for AI agents. It offers a unified API called browserfoundry that delivers live search, content extraction, deep research, and embeddings, with a freemium tier of 750 free credits and paid plans starting at $29.99. The service includes cloud browsers, rate‑limit controls, and enterprise features such as SSO and audit trails, targeting developers building RAG pipelines, data enrichment, and automated research workflows.
image: https://keirolabs.cloud/opengraph-image?b7af2433b40c5ee1
json_schemas:
- name: PostApiV2AnswerResponse
  property_count: 4
  slug: keirolabs-post-api-v2-answer-response
- name: PostApiV2DeepResponse
  property_count: 7
  slug: keirolabs-post-api-v2-deep-response
- name: PostApiV2EmbeddingsResponse
  property_count: 7
  slug: keirolabs-post-api-v2-embeddings-response
- name: PostApiV2SearchContentResponse
  property_count: 8
  slug: keirolabs-post-api-v2-search-content-response
- name: PostApiV2SearchFastResponse
  property_count: 7
  slug: keirolabs-post-api-v2-search-fast-response
- name: PostApiV2SitemapResponse
  property_count: 7
  slug: keirolabs-post-api-v2-sitemap-response
jsonld:
- class_count: 18
  name: Keirolabs Context
  property_count: 37
  slug: keirolabs-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.keirolabs.cloud requiring an API key.
  name: Keirolabs MCP Server
  slug: keirolabs-mcp-yml
modified: '2026-11-08'
name: Keirolabs
nav: Providers
network: true
overview: 'Keirolabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Search, Data Extraction, Web API, and Software-as-a-Service.


  The Keirolabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keirolabs'' developer surface includes authentication, support, pricing, engineering blog, API reference, signup flow, getting-started guide, and 21 more developer resources.'
plans:
- name: Keirolabs Plans Pricing
  plan_count: 4
  slug: keirolabs-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Keirolabs API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: keirolabs-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keirolabs/keirolabs-2026-12-08T222606.png
security:
- kind: authentication
  name: Keirolabs Authentication
  slug: keirolabs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Keirolabs Domain Security
  slug: keirolabs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: keirolabs
tags:
- Artificial Intelligence
- Search
- Data Extraction
- Web API
- Software-as-a-Service
website: https://keirolabs.cloud/
---
