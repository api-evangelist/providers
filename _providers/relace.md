---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Relace Agentic Access
  operation_count: 11
  slug: relace-agentic-access
  summary_line: 11 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.relace.run
  baseurl_source: declared
  description: The Code API from Relace — 5 operation(s) for code.
  name: Relace Code API
  phrasing_intents:
  - id: postV1CodeCompact
    intent: Compress an agent trace to important details
    question: How do I shrink an agent trace down to its essential details?
  - id: postV1CodeApply
    intent: Merge an LLM code snippet into existing code
    question: How do I apply an LLM-generated code edit to my existing code?
  - id: postV1CodeRank
    intent: Rank files by relevance to a query (v1)
    question: Which files in my codebase are most relevant to a given query?
  - id: postV2CodeRank
    intent: Assess file relevance to a query (v2)
    question: How do I assess each file in my codebase for relevance to a query with the v2 endpoint?
  - id: postV1CodeEmbed
    intent: Embed code snippets into a vector database
    question: How do I embed code snippets so I can search them semantically?
  phrasing_ops: 5
  slug: relace-code-api
- baseURL: https://api.relace.run
  baseurl_source: declared
  description: The Repo API from Relace — 5 operation(s) for repo.
  name: Relace Repo API
  phrasing_intents:
  - id: postV1Repo
    intent: Create a repository
    question: How do I create a new repository?
  - id: getV1Repo
    intent: List repositories
    question: Which repositories do I have in Relace?
  - id: deleteV1RepoByRepoId
    intent: Delete a repository
    question: How do I delete a repository?
  - id: postV1RepoByRepoIdUpdate
    intent: Update a repository's content
    question: How do I push new content into a repository?
  - id: postV1RepoByRepoIdRetrieve
    intent: Retrieve files from a repo with a semantic query
    question: How do I find files in a repository that match a semantic query?
  - id: postV1RepoByRepoIdSearch
    intent: Search a repository for text patterns
    question: How do I search a repository for a text pattern?
  phrasing_ops: 6
  slug: relace-repo-api
artifact_total: 14
collections:
- collection_type: open
  name: Relace Code API
  slug: open-relace-code-api
- collection_type: open
  name: Relace Code Repo API
  slug: open-relace-repo-api
common:
- group: commercial
  href: https://artifacts.apis.io/relace/plans/relace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relace-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/relace/capabilities/relace-capability-edges.yml
  title: Relace Business Capability Map
  type: CapabilityMap
  url: capabilities/relace-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.relace.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.relace.ai/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.relace.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.relace.ai/docs/instant-apply/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.relace.ai/docs/instant-apply/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.relace.ai/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://relace.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://relace.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relace.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relace.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/squack-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.relace.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://relace.ai/pricing
- group: auth
  href: https://artifacts.apis.io/relace/authentication/relace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relace-authentication.yml
- group: docs
  href: https://artifacts.apis.io/relace/openapi/_original/relace-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/relace-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/relace/mcp/relace-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relace-mcp.yml
- group: build
  href: https://artifacts.apis.io/relace/packages/relace-packages.yml
  title: ''
  type: Packages
  url: packages/relace-packages.yml
- group: build
  href: https://artifacts.apis.io/relace/packages/relace-packages.yml
  title: ''
  type: SDKs
  url: packages/relace-packages.yml
- group: agent
  href: https://artifacts.apis.io/relace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/relace/llms/relace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relace-llms.txt
- group: design
  href: https://artifacts.apis.io/relace/errors/relace-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/relace-error-codes.yml
- group: design
  href: https://artifacts.apis.io/relace/lifecycle/relace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/relace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/relace/conventions/relace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relace-conventions.yml
- group: design
  href: https://artifacts.apis.io/relace/conformance/relace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relace-conformance.yml
- group: design
  href: https://artifacts.apis.io/relace/data-model/relace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relace-data-model.yml
- group: start
  href: https://artifacts.apis.io/relace/sandbox/relace-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/relace-sandbox.yml
- group: other
  href: https://artifacts.apis.io/relace/overlays/relace-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/relace-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/relace/agentic-access/relace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/relace/security/relace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relace.ai
- group: commercial
  href: https://artifacts.apis.io/relace/terms/relace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/relace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/relace/privacy/relace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/relace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/relace/eligibility/relace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/relace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/relace/ai-preferences/relace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/relace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/relace/data-license/relace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/relace-data-license.yml
created: '2026-07-17'
description: Relace builds purpose-built AI models and infrastructure for coding agents. Its hosted API exposes fast, specialized models — Instant Apply (relace-apply-3) for merging LLM code edits at over 10k tok/s, a Code Reranker (relace-rank) and code embeddings for semantic codebase retrieval, and Compact for compressing agent traces — alongside Relace Repos, a "GitHub for AI agents" source-control layer with built-in two-stage retrieval and Fast Agentic Search. Authentication is a Bearer API key (rlc- prefix); official Python and TypeScript SDKs and an MCP server are published, and enterprise SOC 2, on-premise, and VPC-isolated deployments are offered. Backed by Matrix Partners and Y Combinator.
finops:
- has_sources: true
  method: derived
  name: Relace Finops
  primary_unit: million input tokens
  service_category: ''
  slug: relace-finops
  template: false
image: https://framerusercontent.com/images/D6XFBAXygf3ZHyjrXSmLmItnPI.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 1 tool listed.
  name: Relace MCP Server
  slug: relace-mcp-server
modified: '2026-07-21'
name: Relace
nav: Providers
network: true
overview: 'Relace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Code API and Repo API. Tagged areas include Company, Artificial Intelligence, Coding Agents, Code Generation, and Developer Tools.


  The Relace catalog on APIs.io includes 1 Spectral governance ruleset.


  Relace''s developer surface includes documentation, API reference, getting-started guide, quickstart, signup flow, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: Relace Plans Pricing
  plan_count: 6
  slug: relace-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Relace API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: relace-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.96
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/relace/relace-2026-08-17T081505.png
security:
- kind: authentication
  name: Relace Authentication
  slug: relace-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Relace Domain Security
  slug: relace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Retrieve relevant files from a codebase with Relace
  slug: relace-code-retrieval
  url: https://artifacts.apis.io/relace/skills/relace-code-retrieval.md
- name: Apply LLM code edits with Relace Instant Apply
  slug: relace-instant-apply
  url: https://artifacts.apis.io/relace/skills/relace-instant-apply.md
- name: Manage a Relace Repo lifecycle
  slug: relace-repos-lifecycle
  url: https://artifacts.apis.io/relace/skills/relace-repos-lifecycle.md
slug: relace
tags:
- Company
- Artificial Intelligence
- Coding Agents
- Code Generation
- Developer Tools
- Machine Learning
- Code Search
- LLM
- Foundation Models
website: https://relace.ai
---
