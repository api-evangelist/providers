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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Expand Agentic Access
  operation_count: 11
  slug: expandai-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 2
apis:
- description: Remote MCP server for connecting coding agents to Expand, documented at https://expand.ai/docs/mcp-server; the endpoint answers anonymous requests with 401 and an OAuth protected-resource challenge.
  name: Expand MCP Server
  slug: expand-mcp-server
- baseURL: https://api.expand.ai
  baseurl_source: declared
  description: The Extract API from Expand, for extract.
  name: Expand Extract API
  slug: expandai-extract-api
- baseURL: https://api.expand.ai
  baseurl_source: declared
  description: Fetch web pages as LLM-ready Markdown, JSON Mode responses, Highlights snippets, and Batched Fetch runs.
  name: Expand Fetch API
  slug: expandai-fetch-api
- baseURL: https://api.expand.ai
  baseurl_source: declared
  description: The Search API from Expand, for search.
  name: Expand Search API
  slug: expandai-search-api
- baseURL: https://api.expand.ai
  baseurl_source: declared
  description: The Snapshots API from Expand, for snapshots.
  name: Expand Snapshots API
  slug: expandai-snapshots-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/expandai/agentic-access/expandai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/expandai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/expandai/rate-limits/expandai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/expandai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/expandai/plans/expandai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/expandai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/expandai/rules/expandai-rules.yml
  title: ''
  type: Spectral
  url: rules/expandai-rules.yml
- group: design
  href: https://artifacts.apis.io/expandai/json-ld/expandai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/expandai-context.jsonld
- group: design
  href: https://artifacts.apis.io/expandai/vocabulary/expandai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/expandai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/expandai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/expandai/data-model/expandai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/expandai-data-model.yml
- group: build
  href: https://artifacts.apis.io/expandai/cli/expandai-cli.yml
  title: ''
  type: CLI
  url: cli/expandai-cli.yml
- group: design
  href: https://artifacts.apis.io/expandai/conventions/expandai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/expandai-conventions.yml
- group: design
  href: https://artifacts.apis.io/expandai/conventions/expandai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/expandai-conventions.yml
- group: start
  href: https://artifacts.apis.io/expandai/sandbox/expandai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/expandai-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/expandai/lifecycle/expandai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/expandai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/expandai/lifecycle/expandai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/expandai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/expandai/errors/expandai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/expandai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/expandai/conformance/expandai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/expandai-conformance.yml
- group: other
  href: https://artifacts.apis.io/expandai/overlays/expandai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/expandai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/expandai/llms/expandai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expandai-llms.txt
- group: agent
  href: https://artifacts.apis.io/expandai/llms/expandai-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expandai-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/expandai/mcp/expandai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/expandai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/expandai/well-known/expandai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/expandai-well-known.yml
- group: other
  href: https://artifacts.apis.io/expandai/hosts/expandai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expandai-hosts.yml
- group: build
  href: https://artifacts.apis.io/expandai/integrations/expandai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/expandai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/expandai/vendors/expandai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/expandai-vendors.yml
- group: build
  href: https://artifacts.apis.io/expandai/packages/expandai-packages.yml
  title: ''
  type: SDKs
  url: packages/expandai-packages.yml
- group: build
  href: https://artifacts.apis.io/expandai/packages/expandai-packages.yml
  title: ''
  type: Packages
  url: packages/expandai-packages.yml
- group: auth
  href: https://artifacts.apis.io/expandai/authentication/expandai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/expandai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/expandai/security/expandai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expandai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expand.ai/
- group: company
  title: ''
  type: AboutUs
  url: https://expand.ai/about
- group: docs
  title: ''
  type: Documentation
  url: https://expand.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://expand.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://expand.ai/docs/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://expand.ai/docs/authentication
- group: agent
  title: ''
  type: MCPServer
  url: https://expand.ai/docs/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://expand.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://expand.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.expand.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/expandai
- group: start
  title: ''
  type: SignUp
  url: https://expand.ai/signup
- group: start
  title: ''
  type: Login
  url: https://expand.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://expand.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://expand.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/use-expand-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/getexpandai
- group: other
  title: ''
  type: Email
  url: mailto:support@expand.ai
created: '2026-12-16'
description: Expand (expand.ai, operated by Meridian, Inc.) is a Y Combinator-backed applied research lab building tools that let AI agents read the web the way people do. Its API opens a URL in a real browser, and its vision model Iris returns the rendered page as clean Markdown with tables and icons intact, plus the hidden State JSON (X-Ray) and a replayable Snapshot (Wayback Machine). The platform also offers Highlights (ranked, cited snippets answering a question about a page), Search, Crawl and WebSync (a continuous crawl that streams changes), a TypeScript SDK, and an MCP server for connecting coding agents.
image: https://expand.ai/opengraph-image.jpg?opengraph-image.11drh8ruf.2a9.jpg
json_schemas:
- name: BatchedStatus
  property_count: 6
  slug: expandai-batched-status
- name: ExtractInput
  property_count: 3
  slug: expandai-extract-input
- name: FetchNetworkOriginError
  property_count: 6
  slug: expandai-fetch-network-origin-error
- name: FetchObjectModeResult
  property_count: 5
  slug: expandai-fetch-object-mode-result
- name: SnapshotCatalog
  property_count: 5
  slug: expandai-snapshot-catalog
- name: SnapshotHighlightsInput
  property_count: 2
  slug: expandai-snapshot-highlights-input
jsonld:
- class_count: 79
  name: Expandai Context
  property_count: 185
  slug: expandai-context
layout: provider
mcp_servers:
- description: ''
  name: Expand MCP Server
  slug: mcp-server
modified: '2026-12-16'
name: Expand
nav: Providers
network: true
overview: 'Expand publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Extract API, Fetch API, Search API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Web Scraping, and Web Crawling.


  The Expand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Expand''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 39 more developer resources.'
plans:
- name: Expand Plans Pricing
  plan_count: 3
  slug: expandai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: Expand Rate Limits
  slug: expandai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Expand API Rules
  rule_count: 63
  severity_counts:
    error: 43
    hint: 0
    info: 7
    warn: 13
  slug: expandai-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.71
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.3
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Expand Authentication
  slug: expandai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Expand Domain Security
  slug: expandai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: expandai-batched-fetch
  slug: expandai-batched-fetch
  url: https://artifacts.apis.io/expandai/skills/expandai-batched-fetch.md
- name: expandai-extract-fields
  slug: expandai-extract-fields
  url: https://artifacts.apis.io/expandai/skills/expandai-extract-fields.md
- name: expandai-fetch-and-cite
  slug: expandai-fetch-and-cite
  url: https://artifacts.apis.io/expandai/skills/expandai-fetch-and-cite.md
- name: expandai-search-then-fetch
  slug: expandai-search-then-fetch
  url: https://artifacts.apis.io/expandai/skills/expandai-search-then-fetch.md
slug: expandai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Web Scraping
- Web Crawling
- Markdown
- Search
- MCP
- Browser Automation
website: https://expand.ai/
---
