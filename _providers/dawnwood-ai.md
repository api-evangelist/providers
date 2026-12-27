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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Dawnwood Agentic Access
  operation_count: 6
  slug: dawnwood-ai-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: 'The agent-reachable REST API behind the Dawnwood console: runs, series bibles, episode scripts, world packs, assets, art and rendering, clips, Auto Sound, the embedded player''s episode access control,'
  name: Dawnwood Pipeline API
  slug: dawnwood-pipeline-api
- description: 'Remote MCP server for ChatGPT, Claude.ai and other OAuth-capable clients offering the main pipeline tools (series, bible, scripts, asset pack, art, rendering status, clips), plus a local stdio server '
  name: Dawnwood MCP Server
  slug: dawnwood-mcp-server
- baseURL: https://models.dawnwood.ai
  baseurl_source: declared
  description: The Contents API from Dawnwood, for contents.
  name: Dawnwood Contents API
  slug: dawnwood-ai-contents-api
- baseURL: https://models.dawnwood.ai
  baseurl_source: declared
  description: The Models API from Dawnwood, for models.
  name: Dawnwood Models API
  slug: dawnwood-ai-models-api
- baseURL: https://models.dawnwood.ai
  baseurl_source: declared
  description: The Video API from Dawnwood, for video.
  name: Dawnwood Video API
  slug: dawnwood-ai-video-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/dawnwood-ai/agentic-access/dawnwood-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dawnwood-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dawnwood-ai/rate-limits/dawnwood-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dawnwood-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dawnwood-ai/plans/dawnwood-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dawnwood-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/rules/dawnwood-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/dawnwood-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/json-ld/dawnwood-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dawnwood-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/vocabulary/dawnwood-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dawnwood-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dawnwood-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/data-model/dawnwood-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dawnwood-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/components/dawnwood-ai-components.yml
  title: ''
  type: Components
  url: components/dawnwood-ai-components.yml
- group: build
  href: https://artifacts.apis.io/dawnwood-ai/cli/dawnwood-ai-cli.yml
  title: ''
  type: CLI
  url: cli/dawnwood-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/conventions/dawnwood-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dawnwood-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/conventions/dawnwood-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dawnwood-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dawnwood-ai/scopes/dawnwood-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dawnwood-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/lifecycle/dawnwood-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dawnwood-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/errors/dawnwood-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dawnwood-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dawnwood-ai/conformance/dawnwood-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dawnwood-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dawnwood-ai/llms/dawnwood-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dawnwood-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/dawnwood-ai/mcp/dawnwood-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dawnwood-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dawnwood-ai/mcp/dawnwood-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dawnwood-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dawnwood-ai/well-known/dawnwood-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dawnwood-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dawnwood-ai/hosts/dawnwood-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dawnwood-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/dawnwood-ai/integrations/dawnwood-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dawnwood-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dawnwood-ai/vendors/dawnwood-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dawnwood-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/dawnwood-ai/packages/dawnwood-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/dawnwood-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/dawnwood-ai/packages/dawnwood-ai-packages.yml
  title: ''
  type: Packages
  url: packages/dawnwood-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://dawnwood.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dawnwood.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://dawnwood.ai/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://dawnwood.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://console.dawnwood.ai/signup
- group: start
  title: ''
  type: Login
  url: https://console.dawnwood.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dawnwood.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dawnwood.ai/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://dawnwood.ai/docs/contacting-support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dawnwood-ai
- group: company
  title: ''
  type: Blog
  url: https://dawnwood.ai/guides/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/4ANgsKMVZw
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dawnwood/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@dawnwoodai
- group: other
  title: ''
  type: X
  url: https://x.com/dawnwoodai
- group: company
  title: ''
  type: About
  url: https://dawnwood.ai/about/
- group: auth
  href: https://artifacts.apis.io/dawnwood-ai/authentication/dawnwood-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dawnwood-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dawnwood-ai/security/dawnwood-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dawnwood-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dawnwood.ai/legal/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://dawnwood.ai/docs/deleting-a-series-or-your-account/
created: '2026-12-24'
description: 'Dawnwood (Dawnwood Inc., a Delaware corporation) is an AI studio for short vertical drama series: its console takes a premise, an imported script or a novel through a series bible, episode scripts, a world pack, character art, rendering, clips, dubbing and multi-account social publishing. Developers and agents reach it through the pipeline REST API at console.dawnwood.ai/api, a remote OAuth MCP server at mcp.dawnwood.ai and a local stdio MCP server in the @dawnwood/cli npm package, and through Dawnwood Models, a pay-per-output-second Seedance and Wan video generation API that follows BytePlus ModelArk''s task format. The studio also publishes the open-source dramapack and demusic tools (CLI + MCP) on PyPI; demusic is the MCP registry entry this profile was harvested from.'
image: https://dawnwood.ai/assets/og-default.jpg
json_schemas:
- name: CreateGenerationRequest
  property_count: 7
  slug: dawnwood-ai-create-generation-request
- name: Model
  property_count: 13
  slug: dawnwood-ai-model
- name: Task
  property_count: 12
  slug: dawnwood-ai-task
- name: Usage
  property_count: 9
  slug: dawnwood-ai-usage
jsonld:
- class_count: 10
  name: Dawnwood Ai Context
  property_count: 48
  slug: dawnwood-ai-context
layout: provider
mcp_servers:
- description: 'Dawnwood runs a remote MCP server at https://mcp.dawnwood.ai/mcp (OAuth sign-in, for ChatGPT, Claude.ai custom connectors and other remote-capable clients) offering the main pipeline tools, and ships '
  name: Dawnwood MCP Server
  slug: dawnwood
modified: '2026-12-24'
name: Dawnwood
nav: Providers
network: true
overview: 'Dawnwood publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Contents API, Models API, Video API, and 2 more. Tagged areas include Company, AI Video, Video Generation, Generative AI, and Short Drama.


  The Dawnwood catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dawnwood''s developer surface includes CLI, documentation, getting-started guide, pricing, signup flow, support, engineering blog, and 38 more developer resources.'
plans:
- name: Dawnwood Plans Pricing
  plan_count: 9
  slug: dawnwood-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Dawnwood Rate Limits
  slug: dawnwood-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Dawnwood API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 2
  slug: dawnwood-ai-rules
scopes:
- name: Dawnwood Scopes
  scope_count: 2
  slug: dawnwood-ai-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.37
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 78.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dawnwood Authentication
  slug: dawnwood-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Dawnwood Domain Security
  slug: dawnwood-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: demusic
  slug: dawnwood-ai-demusic
  url: https://artifacts.apis.io/dawnwood-ai/skills/dawnwood-ai-demusic.md
- name: dramapack
  slug: dawnwood-ai-dramapack
  url: https://artifacts.apis.io/dawnwood-ai/skills/dawnwood-ai-dramapack.md
- name: dawnwood-ai-generate-video-clip
  slug: dawnwood-ai-generate-video-clip
  url: https://artifacts.apis.io/dawnwood-ai/skills/dawnwood-ai-generate-video-clip.md
- name: dawnwood-ai-track-model-spend
  slug: dawnwood-ai-track-model-spend
  url: https://artifacts.apis.io/dawnwood-ai/skills/dawnwood-ai-track-model-spend.md
slug: dawnwood-ai
tags:
- Company
- AI Video
- Video Generation
- Generative AI
- Short Drama
- MCP
- Media Production
- Social publishing
website: https://dawnwood.ai/
---
