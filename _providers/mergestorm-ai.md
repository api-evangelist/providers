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
    dry_run_mode: true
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
    openapi_examples: partial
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 6
  name: Mergestorm Agentic Access
  operation_count: 95
  slug: mergestorm-ai-agentic-access
  summary_line: 95 operations · 56 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: The account behind the API key.
  name: Mergestorm Account API
  slug: mergestorm-ai-account-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Start Vortex reviews, Cyclone fixes and builds, and Surge CI setup on a repository.
  name: Mergestorm Agents API
  slug: mergestorm-ai-agents-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Manage API keys. These endpoints use the dashboard session cookie, not an API key.
  name: Mergestorm API keys API
  slug: mergestorm-ai-api-keys-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: The device sign-in flow `mg login` uses to mint an API key after approval in the browser.
  name: Mergestorm CLI sign-in API
  slug: mergestorm-ai-cli-sign-in-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: The hosted Model Context Protocol server. Its tools call the endpoints on this page with the same API key.
  name: Mergestorm MCP API
  slug: mergestorm-ai-mcp-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Read and write what Breeze remembers about the user and their repositories.
  name: Mergestorm Memories API
  slug: mergestorm-ai-memories-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Queue a stack for verified landing, read the queue, land or promote the next layer, and cancel an entry.
  name: Mergestorm Merge queue API
  slug: mergestorm-ai-merge-queue-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Read and dismiss Vortex reviews of open pull requests, and wake a Breeze chat when one finishes.
  name: Mergestorm Pull request reviews API
  slug: mergestorm-ai-pull-request-reviews-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Open pull requests and issues and push branches through the Mergestorm GitHub App, without a local GitHub token.
  name: Mergestorm Pull requests and issues API
  slug: mergestorm-ai-pull-requests-and-issues-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Review a diff or a set of files without opening a pull request. Reviews run on the same engine as pull request reviews and debit review credits. Reviews with the same thread name are grouped into a th
  name: Mergestorm Reviews API
  slug: mergestorm-ai-reviews-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Account and per-repository agent settings.
  name: Mergestorm Settings API
  slug: mergestorm-ai-settings-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Stacks are chains of pull requests that Mergestorm reviews and lands layer by layer. These endpoints list, adopt, configure and repair them.
  name: Mergestorm Stacks API
  slug: mergestorm-ai-stacks-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Public code review benchmark tracks, leaderboard rows, raw audit packages, sponsored submission judging, and the hosted StormEval MCP endpoint.
  name: Mergestorm Storm Eval API
  slug: mergestorm-ai-stormeval-api
- baseURL: https://api.mergestorm.ai
  baseurl_source: declared
  description: Search the public web and read a public page, for agents that run as the user. Each call uses the web budget of 30 calls per key per hour, and of 450 calls per person per hour over all keys.
  name: Mergestorm Web API
  slug: mergestorm-ai-web-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/mergestorm-ai/agentic-access/mergestorm-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mergestorm-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mergestorm-ai/rate-limits/mergestorm-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mergestorm-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mergestorm-ai/plans/mergestorm-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mergestorm-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/rules/mergestorm-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mergestorm-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/json-ld/mergestorm-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mergestorm-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/vocabulary/mergestorm-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mergestorm-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mergestorm-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/data-model/mergestorm-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mergestorm-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/mergestorm-ai/cli/mergestorm-ai-cli.yml
  title: ''
  type: CLI
  url: cli/mergestorm-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/conventions/mergestorm-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mergestorm-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/conventions/mergestorm-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mergestorm-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/lifecycle/mergestorm-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mergestorm-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/errors/mergestorm-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mergestorm-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mergestorm-ai/conformance/mergestorm-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mergestorm-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/mergestorm-ai/overlays/mergestorm-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mergestorm-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mergestorm-ai/llms/mergestorm-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mergestorm-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/mergestorm-ai/mcp/mergestorm-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mergestorm-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/mergestorm-ai/well-known/mergestorm-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mergestorm-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/mergestorm-ai/well-known/mergestorm-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mergestorm-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mergestorm-ai/hosts/mergestorm-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mergestorm-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/mergestorm-ai/integrations/mergestorm-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mergestorm-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mergestorm-ai/vendors/mergestorm-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mergestorm-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mergestorm-ai/packages/mergestorm-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/mergestorm-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/mergestorm-ai/packages/mergestorm-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mergestorm-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/mergestorm-ai/authentication/mergestorm-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mergestorm-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mergestorm-ai/security/mergestorm-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mergestorm-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mergestorm-ai/security/mergestorm-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mergestorm-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mergestorm-ai/security/mergestorm-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mergestorm-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mergestorm.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mergestorm.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://mergestorm.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mergestorm.ai/api/reference/web
- group: start
  title: ''
  type: GettingStarted
  url: https://mergestorm.ai/docs#quick-start
- group: company
  title: ''
  type: Blog
  url: https://mergestorm.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mergestorm.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mergestorm.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mergestorm.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://mergestorm.ai/security
- group: agent
  title: ''
  type: MCPServer
  url: https://mergestorm.ai/mcp
- group: build
  title: ''
  type: CLI
  url: https://mergestorm.ai/cli
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/marginsystems/mergestorm-mcp
- group: build
  title: ''
  type: GitHubApp
  url: https://github.com/apps/mergestorm-surge
- group: company
  title: ''
  type: About
  url: https://mergestorm.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mergestorm
- group: other
  title: ''
  type: X
  url: https://x.com/mergestorm
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@mergestorm
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/vcsEcEba3r
created: '2026-12-24'
description: Mergestorm (Mergestorm, Inc., San Francisco) is a cloud "software factory" for AI coding agents working on GitHub. Its Vortex engine reviews every pull request and reports the result as a GitHub check, Cyclone can commit fixes straight to the pull request, and Surge runs GitHub Actions jobs on Mergestorm runners and adds a merge queue. Coding agents such as Claude Code, Cursor, Codex and Gemini CLI connect through an open-source remote MCP server (OAuth 2.1, Streamable HTTP). Mergestorm also publishes a REST API, a CLI and the Breeze desktop agent.
image: https://mergestorm.ai/images/og-image.jpg
json_schemas:
- name: AccountSettings
  property_count: 34
  slug: mergestorm-ai-account-settings
- name: CreateReviewRequest
  property_count: 19
  slug: mergestorm-ai-create-review-request
- name: FindingDismissResult
  property_count: 16
  slug: mergestorm-ai-finding-dismiss-result
- name: PatchSettingsRequest
  property_count: 28
  slug: mergestorm-ai-patch-settings-request
- name: ReviewJobListItem
  property_count: 20
  slug: mergestorm-ai-review-job-list-item
- name: StackPrReview
  property_count: 21
  slug: mergestorm-ai-stack-pr-review
jsonld:
- class_count: 120
  name: Mergestorm Ai Context
  property_count: 411
  slug: mergestorm-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Mergestorm MCP Server
  slug: mcp
modified: '2026-12-24'
name: Mergestorm
nav: Providers
network: true
overview: 'Mergestorm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Agents API, API keys API, and 11 more. Tagged areas include Company, AI Code Review, AI Agents, Pull Requests, and Continuous Integration.


  The Mergestorm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mergestorm''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Mergestorm Plans Pricing
  plan_count: 9
  slug: mergestorm-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 12
  name: Mergestorm Rate Limits
  slug: mergestorm-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Mergestorm API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 10
  slug: mergestorm-ai-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.9
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 76.2
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Mergestorm Authentication
  slug: mergestorm-ai-authentication
  summary_line: http/apiKey · 5 schemes
- kind: domain-security
  name: Mergestorm Domain Security
  slug: mergestorm-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mergestorm Vulnerability Disclosure
  slug: mergestorm-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mergestorm Trust Center
  slug: mergestorm-ai-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: fix-with-cyclone
  slug: mergestorm-ai-fix-with-cyclone
  url: https://artifacts.apis.io/mergestorm-ai/skills/mergestorm-ai-fix-with-cyclone.md
- name: land-a-stack
  slug: mergestorm-ai-land-a-stack
  url: https://artifacts.apis.io/mergestorm-ai/skills/mergestorm-ai-land-a-stack.md
- name: review-pull-request
  slug: mergestorm-ai-review-pull-request
  url: https://artifacts.apis.io/mergestorm-ai/skills/mergestorm-ai-review-pull-request.md
- name: setup-surge-ci
  slug: mergestorm-ai-setup-surge-ci
  url: https://artifacts.apis.io/mergestorm-ai/skills/mergestorm-ai-setup-surge-ci.md
slug: mergestorm-ai
tags:
- Company
- AI Code Review
- AI Agents
- Pull Requests
- Continuous Integration
- Merge Queue
- GitHub
- MCP
- Developer Tools
website: https://mergestorm.ai/
---
