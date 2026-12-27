---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://www.clipkit.dev/api/v1
  baseurl_source: declared
  description: Plain-HTTPS render API documented in the Vercel integration guide. POST a CKP/1.0 Source JSON to /api/v1/renders with Authorization Bearer CLIPKIT_API_KEY, then poll GET /api/v1/renders/{id} for statu
  name: Clipkit Render API
  slug: clipkit-dev-render-api
- description: Remote MCP server that exposes Clipkit to Claude, Cursor, ChatGPT and other MCP hosts, with tools to read docs, get the CKP JSON Schema, create and edit projects, validate, preview a still frame and o
  name: Clipkit MCP Server
  slug: clipkit-dev-mcp-server
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/clipkit-dev/plans/clipkit-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipkit-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clipkit-dev/rules/clipkit-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/clipkit-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/clipkit-dev/json-ld/clipkit-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clipkit-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/clipkit-dev/vocabulary/clipkit-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clipkit-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clipkit-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clipkit-dev/data-model/clipkit-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clipkit-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/clipkit-dev/components/clipkit-dev-components.yml
  title: ''
  type: Components
  url: components/clipkit-dev-components.yml
- group: build
  href: https://artifacts.apis.io/clipkit-dev/cli/clipkit-dev-cli.yml
  title: ''
  type: CLI
  url: cli/clipkit-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/clipkit-dev/conventions/clipkit-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipkit-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clipkit-dev/authentication/clipkit-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipkit-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/clipkit-dev/lifecycle/clipkit-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clipkit-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipkit-dev/lifecycle/clipkit-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clipkit-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipkit-dev/conformance/clipkit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipkit-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/clipkit-dev/overlays/clipkit-dev-render-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clipkit-dev-render-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clipkit-dev/llms/clipkit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipkit-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/clipkit-dev/mcp/clipkit-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clipkit-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clipkit-dev/mcp/clipkit-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clipkit-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/clipkit-dev/hosts/clipkit-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clipkit-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipkit-dev/integrations/clipkit-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clipkit-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clipkit-dev/vendors/clipkit-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clipkit-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/clipkit-dev/packages/clipkit-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/clipkit-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/clipkit-dev/packages/clipkit-dev-packages.yml
  title: ''
  type: Packages
  url: packages/clipkit-dev-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://github.com/clipkit-video/clipkit/blob/main/apps/playground/src/examples.ts
- group: auth
  href: https://artifacts.apis.io/clipkit-dev/security/clipkit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipkit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clipkit.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clipkit.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.clipkit.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.clipkit.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clipkit.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://www.clipkit.dev/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.clipkit.dev/legal/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clipkit.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clipkit.dev/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clipkit-video
- group: agent
  title: ''
  type: LlmsTxt
  url: https://www.clipkit.dev/llms.txt
- group: company
  title: ''
  type: About
  url: https://www.clipkit.dev/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clipkit
- group: other
  title: ''
  type: X
  url: https://x.com/clipkit_video
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/ZV7sD3GJq
- group: commercial
  href: https://artifacts.apis.io/clipkit-dev/terms/clipkit-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clipkit-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clipkit-dev/privacy/clipkit-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clipkit-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clipkit-dev/eligibility/clipkit-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clipkit-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clipkit-dev/ai-preferences/clipkit-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clipkit-dev-ai-preferences.yml
created: '2026-11-04'
description: 'Clipkit (clipkit.dev) is GPU-rendered, JSON-native video infrastructure built for LLMs, agents and the apps that ship them: a structured JSON timeline written in the open Clipkit Protocol (CKP/1.0) goes in and a finished MP4 comes out. The protocol and tooling are Apache-2.0, the rendering engine is source-available (BSL 1.1) with a free production tier, and hosted rendering is a paid managed service. Clipkit also ships a CLI, an embeddable editor, a Vercel integration and an MCP server so agents such as Claude and the OpenAI API can author and render videos.'
image: https://www.clipkit.dev/opengraph-image?af5b8aa1a8b8fb89
jsonld:
- class_count: 2
  name: Clipkit Dev Context
  property_count: 3
  slug: clipkit-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.clipkit.dev; 17 tools listed.
  name: Clipkit MCP Server
  slug: clipkit-mcp-server
modified: '2026-11-04'
name: Clipkit
nav: Providers
network: true
overview: 'Clipkit is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Render API, and 1 more. Tagged areas include Company, Video, Video Rendering, AI Agents, and MCP.


  The Clipkit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clipkit''s developer surface includes CLI, authentication, sandbox, documentation, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Clipkit Plans Pricing
  plan_count: 4
  slug: clipkit-dev-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Clipkit Rate Limits
  slug: clipkit-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Clipkit API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: clipkit-dev-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 45.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.12
  coverage:
    artifact_dirs: 32
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 17.2
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clipkit Authentication
  slug: clipkit-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clipkit Domain Security
  slug: clipkit-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: clipkit-render-a-video
  slug: clipkit-dev-render-a-video
  url: https://artifacts.apis.io/clipkit-dev/skills/clipkit-dev-render-a-video.md
slug: clipkit-dev
tags:
- Company
- Video
- Video Rendering
- AI Agents
- MCP
- JSON
- Open Source
- Developer Tools
website: https://www.clipkit.dev/
---
