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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Structured document store and query surface. Create collections with typed, indexed fields (keyword_index, semantic_index, vector index), upsert/update/delete documents by `_id`, and run hybrid querie
  name: TopK Collection API
  slug: collection-api
- description: Unstructured document ingestion, semantic search, and grounded question answering. Upload document files (PDF, Markdown, HTML, and more) to a dataset, retrieve the most relevant passages, and get evid
  name: TopK Dataset API
  slug: dataset-api
- description: Create, list, get, update, and delete datasets and collections that back TopK search and retrieval.
  name: TopK Management API
  slug: management-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/topk/plans/topk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topk-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.topk.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.topk.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.topk.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.topk.io/sdk/topk-py
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.topk.io/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.topk.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/topk-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.topk.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.topk.io
- group: start
  title: ''
  type: Login
  url: https://console.topk.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.topk.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topk.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topk.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.topk.io
- group: auth
  href: https://artifacts.apis.io/topk/security/topk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/topk-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://topk.io/security
- group: build
  href: https://artifacts.apis.io/topk/packages/topk-packages.yml
  title: ''
  type: Packages
  url: packages/topk-packages.yml
- group: build
  href: https://artifacts.apis.io/topk/packages/topk-packages.yml
  title: ''
  type: SDKs
  url: packages/topk-packages.yml
- group: build
  href: https://artifacts.apis.io/topk/cli/topk-cli.yml
  title: ''
  type: CLI
  url: cli/topk-cli.yml
- group: agent
  href: https://artifacts.apis.io/topk/mcp/topk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/topk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/topk/llms/topk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topk-llms.txt
- group: agent
  href: https://artifacts.apis.io/topk/well-known/topk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topk-well-known.yml
- group: auth
  href: https://artifacts.apis.io/topk/well-known/topk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/topk-security.txt
- group: auth
  href: https://artifacts.apis.io/topk/authentication/topk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topk-authentication.yml
- group: design
  href: https://artifacts.apis.io/topk/lifecycle/topk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/topk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/topk/changelog/topk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/topk-changelog.yml
- group: design
  href: https://artifacts.apis.io/topk/conventions/topk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/topk-conventions.yml
- group: design
  href: https://artifacts.apis.io/topk/data-model/topk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topk-data-model.yml
- group: design
  href: https://artifacts.apis.io/topk/conformance/topk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topk-conformance.yml
- group: auth
  href: https://artifacts.apis.io/topk/security/topk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/topk/security/topk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/topk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/topk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/topk/compliance/topk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/topk-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/topk-io/topk
created: '2026-07-17'
description: TopK is a search engine for accuracy-critical AI applications, delivering hybrid search, multi-vector (late-interaction) retrieval, dense and sparse vector search, BM25 keyword search, custom ranking, document parsing, and grounded question answering through a single API. Built on object storage for roughly 10x lower cost and effectively unlimited scale, TopK exposes a Collection API for structured document storage and querying, a Dataset API for unstructured document ingestion, semantic search, and evidence-backed answers, and a Management API for datasets and collections. It ships official Python, JavaScript, Rust, and SQL (PostgreSQL-wire) SDKs, a Homebrew-installable CLI, and a hosted MCP server so AI agents can query private data with natural language. TopK is developed by topk-io and is a portfolio company of Earlybird.
finops:
- has_sources: true
  method: derived
  name: Topk Finops
  primary_unit: gib / month
  service_category: ''
  slug: topk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/topk.png
layout: provider
mcp_servers:
- description: TopK ships an official hosted, remote MCP server that lets any MCP-compatible AI agent query private datasets using natural language. It is region-scoped (one HTTP endpoint per region) and authenticat
  name: Topk MCP Server
  slug: topk
modified: '2026-07-21'
name: Topk
nav: Providers
network: true
overview: 'Topk is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Search, Vector Search, Hybrid Search, and Multi-Vector Retrieval.


  Topk''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 28 more developer resources.'
plans:
- name: Topk Plans Pricing
  plan_count: 10
  slug: topk-plans-pricing
random_paper: 6
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 46.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 79.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 47.6
  previous_composite: 49.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/topk/topk-2026-08-17T082413.png
security:
- kind: authentication
  name: Topk Authentication
  slug: topk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Topk Domain Security
  slug: topk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Topk Vulnerability Disclosure
  slug: topk-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Topk Trust Center
  slug: topk-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Ingest documents and get grounded answers (RAG)
  slug: topk-grounded-qa
  url: https://artifacts.apis.io/topk/skills/topk-grounded-qa.md
- name: Build a collection and run hybrid search
  slug: topk-hybrid-search
  url: https://artifacts.apis.io/topk/skills/topk-hybrid-search.md
slug: topk
tags:
- Company
- Search
- Vector Search
- Hybrid Search
- Multi-Vector Retrieval
- Semantic Search
- BM25
- Retrieval
- RAG
- Question Answering
- AI Infrastructure
- Embeddings
- MCP
website: https://www.topk.io/
---
