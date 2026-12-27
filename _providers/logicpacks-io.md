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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: LogicPacks Agentic Access
  operation_count: 41
  slug: logicpacks-io-agentic-access
  summary_line: 41 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'OpenAI-format gateway for chat and code models, image generation and video jobs, called with a LogicPacks lpk_ key; any OpenAI SDK works by setting the base URL. Video and image submissions accept an '
  name: LogicPacks AI API
  slug: ai-api
- description: Key-authenticated routes on deploy.logicpacks.io to list, start and stop workspaces (machines), launch, check and stop GPU boxes with a download limit preview, and manage deployed apps (deploy, site u
  name: LogicPacks Workspaces, GPUs and Deploy API
  slug: deploy-api
- description: 'Remote MCP connector at mcp.logicpacks.io for Claude.ai, ChatGPT and any MCP client: public tools (search_packs, get_pack, convert_repo, handover_format) need no account, private tools for packs, invi'
  name: LogicPacks MCP Server
  slug: mcp-server
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The discover API from LogicPacks, for discover.
  name: LogicPacks Discover API
  slug: logicpacks-io-discover-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The fetch API from LogicPacks, for fetch.
  name: LogicPacks Fetch API
  slug: logicpacks-io-fetch-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The identity API from LogicPacks, for identity.
  name: LogicPacks Identity API
  slug: logicpacks-io-identity-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The links API from LogicPacks, for links.
  name: LogicPacks Links API
  slug: logicpacks-io-links-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The publish API from LogicPacks, for publish.
  name: LogicPacks Publish API
  slug: logicpacks-io-publish-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The review API from LogicPacks, for review.
  name: LogicPacks Review API
  slug: logicpacks-io-review-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The share API from LogicPacks, for share.
  name: LogicPacks Share API
  slug: logicpacks-io-share-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The spaces API from LogicPacks, for spaces.
  name: LogicPacks Spaces API
  slug: logicpacks-io-spaces-api
- baseURL: https://api.logicpacks.io
  baseurl_source: declared
  description: The stats API from LogicPacks, for stats.
  name: LogicPacks Stats API
  slug: logicpacks-io-stats-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/logicpacks-io/agentic-access/logicpacks-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logicpacks-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/logicpacks-io/rate-limits/logicpacks-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logicpacks-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/logicpacks-io/plans/logicpacks-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logicpacks-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/logicpacks-io/rules/logicpacks-io-rules.yml
  title: ''
  type: Spectral
  url: rules/logicpacks-io-rules.yml
- group: design
  href: https://artifacts.apis.io/logicpacks-io/vocabulary/logicpacks-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logicpacks-io-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/logicpacks-io/cli/logicpacks-io-cli.yml
  title: ''
  type: CLI
  url: cli/logicpacks-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/logicpacks-io/changelog/logicpacks-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logicpacks-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/logicpacks-io/conventions/logicpacks-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/logicpacks-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/logicpacks-io/conventions/logicpacks-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logicpacks-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/logicpacks-io/security/logicpacks-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logicpacks-io-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://logicpacks.io/docs/security
- group: auth
  href: https://artifacts.apis.io/logicpacks-io/scopes/logicpacks-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logicpacks-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://logicpacks.io/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.logicpacks.io/
- group: design
  href: https://artifacts.apis.io/logicpacks-io/lifecycle/logicpacks-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logicpacks-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logicpacks-io/errors/logicpacks-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/logicpacks-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/logicpacks-io/errors/logicpacks-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logicpacks-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logicpacks-io/conformance/logicpacks-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logicpacks-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logicpacks-io/llms/logicpacks-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logicpacks-io-llms.txt
- group: build
  href: https://artifacts.apis.io/logicpacks-io/mcp/logicpacks-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/logicpacks-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/logicpacks-io/mcp/logicpacks-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/logicpacks-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/logicpacks-io/well-known/logicpacks-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logicpacks-io-security.txt
- group: agent
  href: https://artifacts.apis.io/logicpacks-io/well-known/logicpacks-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logicpacks-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/logicpacks-io/hosts/logicpacks-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/logicpacks-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/logicpacks-io/integrations/logicpacks-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/logicpacks-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/logicpacks-io/vendors/logicpacks-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/logicpacks-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/logicpacks-io/packages/logicpacks-io-packages.yml
  title: ''
  type: SDKs
  url: packages/logicpacks-io-packages.yml
- group: build
  href: https://artifacts.apis.io/logicpacks-io/packages/logicpacks-io-packages.yml
  title: ''
  type: Packages
  url: packages/logicpacks-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://logicpacks.io/trust
- group: auth
  href: https://artifacts.apis.io/logicpacks-io/authentication/logicpacks-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logicpacks-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://logicpacks.io/
- group: docs
  title: ''
  type: Documentation
  url: https://logicpacks.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://logicpacks.io/docs/setup
- group: docs
  title: ''
  type: APIReference
  url: https://logicpacks.io/docs/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://logicpacks.io/changelog
- group: start
  title: ''
  type: Login
  url: https://logicpacks.io/access/
- group: commercial
  title: ''
  type: Pricing
  url: https://logicpacks.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logicpacks.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logicpacks.io/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://logicpacks.io/docs/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tech-Realm
- group: auth
  href: https://artifacts.apis.io/logicpacks-io/security/logicpacks-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/logicpacks-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/logicpacks-io/security/logicpacks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logicpacks-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://logicpacks.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://logicpacks.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://logicpacks.io/trust
created: '2026-12-25'
description: 'LogicPacks, developed by TechRealm and operated by Al Jash Trading (Abu Dhabi), provides skills, tools and compute for AI agents: packs of tested skills and tools published to an open Pack Protocol registry, a local key vault that lets agents use keys without seeing them, cloud workspaces and GPUs, app deploys, an OpenAI-compatible AI gateway for chat, image and video models, and a remote MCP connector plus the open-source lp / logicpacks CLI that runs packs on the user''s own machine.'
image: https://logicpacks.io/assets/hero/poster.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.logicpacks.io requiring OAuth; 35 tools listed.
  name: LogicPacks MCP Server
  slug: logicpacks-mcp-server
modified: '2026-12-25'
name: LogicPacks
nav: Providers
network: true
overview: 'LogicPacks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Discover API, Fetch API, Identity API, and 9 more. Tagged areas include Company, AI Agents, MCP, Agent Skills, and Developer Tools.


  The LogicPacks catalog on APIs.io includes 1 Spectral governance ruleset.


  LogicPacks'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, pricing, and 39 more developer resources.'
plans:
- name: LogicPacks Plans Pricing
  plan_count: 6
  slug: logicpacks-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: LogicPacks Rate Limits
  slug: logicpacks-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: LogicPacks API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: logicpacks-io-rules
scopes:
- name: LogicPacks Scopes
  scope_count: 1
  slug: logicpacks-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.95
      facet: regulatory
      mean: 15.1
      score: 54.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 50.9
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 83.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 54.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LogicPacks Authentication
  slug: logicpacks-io-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: LogicPacks Domain Security
  slug: logicpacks-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: LogicPacks Vulnerability Disclosure
  slug: logicpacks-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LogicPacks Trust Center
  slug: logicpacks-io-trust-center
  summary_line: trust center published
slug: logicpacks-io
tags:
- Company
- AI Agents
- MCP
- Agent Skills
- Developer Tools
- Secrets Management
- Cloud Workspaces
- GPU Compute
- OpenAI-Compatible
- Deployment
website: https://logicpacks.io/
---
