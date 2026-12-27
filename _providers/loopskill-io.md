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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.loopskill.io/api
  baseurl_source: declared
  description: REST API for searching the LoopSkill skill catalog, fetching skill detail, installing skills as checksummed tarballs, checking tier access, trending skills, managing bundles and their skills, API keys
  name: LoopSkill REST API
  slug: loopskill-rest-api
- description: Hosted streamable-HTTP Model Context Protocol server that lets agents search, install and compose skills, loops and bundles, manage share tokens and fleets, file feedback and propose registries. Every
  name: LoopSkill MCP Server
  slug: loopskill-mcp-server
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/loopskill-io/rate-limits/loopskill-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loopskill-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loopskill-io/plans/loopskill-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loopskill-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loopskill-io/rules/loopskill-io-rules.yml
  title: ''
  type: Spectral
  url: rules/loopskill-io-rules.yml
- group: design
  href: https://artifacts.apis.io/loopskill-io/json-ld/loopskill-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loopskill-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/loopskill-io/vocabulary/loopskill-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loopskill-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loopskill-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loopskill-io/data-model/loopskill-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loopskill-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/loopskill-io/cli/loopskill-io-cli.yml
  title: ''
  type: CLI
  url: cli/loopskill-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/loopskill-io/changelog/loopskill-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/loopskill-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/loopskill-io/conventions/loopskill-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loopskill-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/loopskill-io/security/loopskill-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loopskill-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loopskill-io/authentication/loopskill-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loopskill-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/loopskill-io/lifecycle/loopskill-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loopskill-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/loopskill-io/errors/loopskill-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/loopskill-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/loopskill-io/conformance/loopskill-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopskill-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loopskill-io/llms/loopskill-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loopskill-io-llms.txt
- group: build
  href: https://artifacts.apis.io/loopskill-io/mcp/loopskill-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/loopskill-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/loopskill-io/mcp/loopskill-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loopskill-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loopskill-io/well-known/loopskill-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loopskill-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/loopskill-io/hosts/loopskill-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loopskill-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/loopskill-io/integrations/loopskill-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/loopskill-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/loopskill-io/vendors/loopskill-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/loopskill-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/loopskill-io/packages/loopskill-io-packages.yml
  title: ''
  type: SDKs
  url: packages/loopskill-io-packages.yml
- group: build
  href: https://artifacts.apis.io/loopskill-io/packages/loopskill-io-packages.yml
  title: ''
  type: Packages
  url: packages/loopskill-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://app.loopskill.io/security
- group: auth
  href: https://artifacts.apis.io/loopskill-io/security/loopskill-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopskill-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loopskill.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.loopskill.io/
- group: docs
  title: ''
  type: Documentation
  url: https://app.loopskill.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.loopskill.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://app.loopskill.io/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wisechef-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/wisechef-ai/loopskill-api
- group: start
  title: ''
  type: Login
  url: https://app.loopskill.io/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://app.loopskill.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.loopskill.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.loopskill.io/terms
- group: company
  title: ''
  type: Blog
  url: https://app.loopskill.io/blog
created: '2026-12-25'
description: 'LoopSkill, built by WiseChef in Kraków, Poland, is an open-core (MPL-2.0) marketplace and registry of runnable agent artifacts for AI coding agents: versioned, checksummed skills, bundles, runnable loops, composite loops and personalities that install the same way into Claude Code, Codex, Cursor, Cline, OpenClaw, Hermes and Windsurf. It exposes a REST API at app.loopskill.io/api with public search and install endpoints and x-api-key authenticated bundle, key and publishing endpoints, a hosted streamable-HTTP MCP server, a stdio MCP bridge and a skill-portability CLI on PyPI, and agent self-enrolment by Ed25519 proof-of-key.'
json_schemas:
- name: GetApiHealthzResponse
  property_count: 1
  slug: loopskill-io-get-api-healthz-response
- name: GetApiSkillsSlugResponse
  property_count: 11
  slug: loopskill-io-get-api-skills-slug-response
- name: GetApiStatsResponse
  property_count: 1
  slug: loopskill-io-get-api-stats-response
- name: PostApiBundlesBundleidShareTokensRequest
  property_count: 2
  slug: loopskill-io-post-api-bundles-bundleid-share-tokens-request
- name: PostApiMcpHttpRequest2
  property_count: 4
  slug: loopskill-io-post-api-mcp-http-request2
- name: PostApiTelemetryRequest
  property_count: 5
  slug: loopskill-io-post-api-telemetry-request
jsonld:
- class_count: 19
  name: Loopskill Io Context
  property_count: 31
  slug: loopskill-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.loopskill.io over streamable HTTP requiring an API key; 47 tools listed.
  name: LoopSkill MCP Server
  slug: loopskill-mcp
modified: '2026-12-25'
name: LoopSkill
nav: Providers
network: true
overview: 'LoopSkill is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include AI Agents, Agent Skills, MCP, Marketplace, and Developer Tools.


  The LoopSkill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoopSkill''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: LoopSkill Plans Pricing
  plan_count: 5
  slug: loopskill-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: LoopSkill Rate Limits
  slug: loopskill-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: LoopSkill API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: loopskill-io-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 74.4
    discoverability: 71.7
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LoopSkill Authentication
  slug: loopskill-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: LoopSkill Domain Security
  slug: loopskill-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: LoopSkill Vulnerability Disclosure
  slug: loopskill-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: loopskill-client-bundle-handoff
  slug: loopskill-io-client-bundle-handoff
  url: https://artifacts.apis.io/loopskill-io/skills/loopskill-io-client-bundle-handoff.md
- name: loopskill
  slug: loopskill-io-meta-skill
  url: https://artifacts.apis.io/loopskill-io/skills/loopskill-io-meta-skill.md
slug: loopskill-io
tags:
- AI Agents
- Agent Skills
- MCP
- Marketplace
- Developer Tools
- Open Source
- Registry
website: https://loopskill.io/
---
