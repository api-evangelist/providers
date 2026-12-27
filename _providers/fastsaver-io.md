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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FastSaver Agentic Access
  operation_count: 8
  slug: fastsaver-io-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server exposing media fetch, YouTube info, search and download, Shazam charts, balance and a supported-platforms tool to MCP clients such as Claude Code, Cursor and VS Code,
  name: FastSaver MCP Server
  slug: fastsaver-mcp-server
- baseURL: https://api.fastsaver.io
  baseurl_source: declared
  description: The account API from FastSaver, for account.
  name: FastSaver Account API
  slug: fastsaver-io-account-api
- baseURL: https://api.fastsaver.io
  baseurl_source: declared
  description: The core API from FastSaver, for core.
  name: FastSaver Core API
  slug: fastsaver-io-core-api
- baseURL: https://api.fastsaver.io
  baseurl_source: declared
  description: The shazam API from FastSaver, for shazam.
  name: FastSaver Shazam API
  slug: fastsaver-io-shazam-api
- baseURL: https://api.fastsaver.io
  baseurl_source: declared
  description: The youtube API from FastSaver, for youtube.
  name: FastSaver YouTube API
  slug: fastsaver-io-youtube-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/fastsaver-io/agentic-access/fastsaver-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastsaver-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fastsaver-io/rate-limits/fastsaver-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastsaver-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastsaver-io/plans/fastsaver-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastsaver-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fastsaver-io/rules/fastsaver-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fastsaver-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fastsaver-io/json-ld/fastsaver-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fastsaver-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fastsaver-io/vocabulary/fastsaver-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastsaver-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fastsaver-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fastsaver-io/data-model/fastsaver-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fastsaver-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fastsaver-io/cli/fastsaver-io-cli.yml
  title: ''
  type: CLI
  url: cli/fastsaver-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/fastsaver-io/changelog/fastsaver-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fastsaver-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fastsaver-io/conventions/fastsaver-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fastsaver-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fastsaver-io/lifecycle/fastsaver-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fastsaver-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fastsaver-io/errors/fastsaver-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastsaver-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastsaver-io/conformance/fastsaver-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastsaver-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastsaver-io/llms/fastsaver-io-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastsaver-io-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/fastsaver-io/llms/fastsaver-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastsaver-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fastsaver-io/mcp/fastsaver-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fastsaver-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fastsaver-io/mcp/fastsaver-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fastsaver-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fastsaver-io/well-known/fastsaver-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fastsaver-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/fastsaver-io/well-known/fastsaver-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastsaver-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastsaver-io/hosts/fastsaver-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fastsaver-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fastsaver-io/integrations/fastsaver-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fastsaver-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/fastsaver-io/packages/fastsaver-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fastsaver-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fastsaver-io/packages/fastsaver-io-packages.yml
  title: ''
  type: Packages
  url: packages/fastsaver-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://fastsaver.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fastsaver.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://api.fastsaver.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.fastsaver.io/docs/fetch
- group: commercial
  title: ''
  type: Pricing
  url: https://api.fastsaver.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://api.fastsaver.io/auth
- group: start
  title: ''
  type: Login
  url: https://api.fastsaver.io/auth
- group: operate
  title: ''
  type: Support
  url: https://api.fastsaver.io/support
- group: company
  title: ''
  type: Blog
  url: https://fastsaver.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coder2077
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastsaver.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastsaver.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://api.fastsaver.io/privacy
- group: auth
  href: https://artifacts.apis.io/fastsaver-io/authentication/fastsaver-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastsaver-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fastsaver-io/security/fastsaver-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastsaver-io-domain-security.yml
created: '2026-12-25'
description: FastSaver (operated as FastSaverAPI) runs a social media downloader REST API at api.fastsaver.io that turns a public link from Instagram, TikTok, YouTube, Pinterest, Facebook, X, Rutube or Likee into JSON with direct media download URLs and metadata, plus YouTube search and download at a chosen quality, YouTube audio delivered into a Telegram bot, and Shazam track identification and charts. It also runs a free web downloader at fastsaver.io, a remote MCP server at mcp.fastsaver.io, Python and Node.js SDKs, and a published agent skill. Access uses an X-Api-Key header and prepaid monthly credit plans with a free starter allowance.
image: https://fastsaver.io/og.png
jsonld:
- class_count: 1
  name: Fastsaver Io Context
  property_count: 3
  slug: fastsaver-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fastsaver.io requiring an API key; 7 tools listed.
  name: FastSaver API MCP server
  slug: fastsaver-api-mcp-server
modified: '2026-12-25'
name: FastSaver
nav: Providers
network: true
overview: 'FastSaver publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Core API, Shazam API, and 2 more. Tagged areas include Media Download, Social Media, YouTube, Instagram, and TikTok.


  The FastSaver catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FastSaver''s developer surface includes CLI, changelog, documentation, API reference, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: FastSaver Plans Pricing
  plan_count: 4
  slug: fastsaver-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: FastSaver Rate Limits
  slug: fastsaver-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: FastSaver API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: fastsaver-io-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 67.4
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FastSaver Authentication
  slug: fastsaver-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FastSaver Domain Security
  slug: fastsaver-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: fastsaver-api
  slug: fastsaver-api-SKILL
  url: https://artifacts.apis.io/fastsaver-io/skills/fastsaver-api-SKILL.md
slug: fastsaver-io
tags:
- Media Download
- Social Media
- YouTube
- Instagram
- TikTok
- Video
- MCP
- Music Recognition
website: https://fastsaver.io/
---
