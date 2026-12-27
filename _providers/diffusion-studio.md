---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Browser-based TypeScript video engine for media composition (compositions, layers, video, caption, image, text, audio, shape and custom clips, transitions, keyframe animations, masks, events, checkpoi
  name: Diffusion Studio Core
  slug: diffusion-studio-core
- description: Tool catalog the Diffusion Studio desktop app exposes to coding agents through a local MCP server (Streamable HTTP on a fixed loopback port) and the bundled `dapi` CLI, per diffusion.studio/llms.txt a
  name: Diffusion Studio Agent Tools (dapi)
  slug: diffusion-studio-agent-tools
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/diffusion-studio/plans/diffusion-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diffusion-studio-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/diffusion-studio/cli/diffusion-studio-cli.yml
  title: ''
  type: CLI
  url: cli/diffusion-studio-cli.yml
- group: operate
  href: https://artifacts.apis.io/diffusion-studio/changelog/diffusion-studio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/diffusion-studio-changelog.yml
- group: design
  href: https://artifacts.apis.io/diffusion-studio/conventions/diffusion-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diffusion-studio-conventions.yml
- group: design
  href: https://artifacts.apis.io/diffusion-studio/lifecycle/diffusion-studio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diffusion-studio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diffusion-studio/conformance/diffusion-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diffusion-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/diffusion-studio/llms/diffusion-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diffusion-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/diffusion-studio/mcp/diffusion-studio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/diffusion-studio-mcp.yml
- group: other
  href: https://artifacts.apis.io/diffusion-studio/hosts/diffusion-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diffusion-studio-hosts.yml
- group: build
  href: https://artifacts.apis.io/diffusion-studio/integrations/diffusion-studio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/diffusion-studio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/diffusion-studio/vendors/diffusion-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diffusion-studio-vendors.yml
- group: build
  href: https://artifacts.apis.io/diffusion-studio/packages/diffusion-studio-packages.yml
  title: ''
  type: SDKs
  url: packages/diffusion-studio-packages.yml
- group: build
  href: https://artifacts.apis.io/diffusion-studio/packages/diffusion-studio-packages.yml
  title: ''
  type: Packages
  url: packages/diffusion-studio-packages.yml
- group: auth
  href: https://artifacts.apis.io/diffusion-studio/security/diffusion-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diffusion-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://diffusion.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.diffusion.studio/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://diffusion.studio/download
- group: operate
  title: ''
  type: ChangeLog
  url: https://diffusion.studio/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://diffusion.studio/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/diffusionstudio
- group: operate
  title: ''
  type: Support
  url: https://diffusion.studio/contact
- group: start
  title: ''
  type: Login
  url: https://app.diffusion.studio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diffusion.studio/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://diffusion.studio/legal/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://diffusion.studio/llms.txt
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/zPQJrNGuFB
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diffusionstudio
- group: other
  title: ''
  type: X
  url: https://x.com/diffusionhq
created: '2026-12-15'
description: Diffusion Studio (Diffusion Studio Inc., Wilmington, Delaware; Y Combinator-backed) builds an open-source, professional AI video editor designed for coding agents and humans. Compositions are defined as JSX/TSX code, so agents such as Claude Code, Codex or Cursor can analyze footage, cut clips, transcribe, generate media and turn edits into reusable skills, while people refine the same project on an infinite canvas or timeline. It ships as a macOS/Windows desktop app and a browser editor, and publishes Diffusion Studio Core, a browser-based TypeScript video engine for fast media composition.
image: https://diffusion.studio/og-default.png
layout: provider
mcp_servers:
- description: The Diffusion Studio desktop app (macOS/Windows) serves an MCP server on the user's own machine while the app is running, at a fixed loopback URL using the Streamable HTTP transport. The same tool set
  name: Diffusion Studio MCP Server
  slug: diffusion-studio-mcp-server
modified: '2026-12-15'
name: Diffusion Studio
nav: Providers
network: true
overview: 'Diffusion Studio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Editing, AI Agents, Generative Media, and Open Source.


  Diffusion Studio''s developer surface includes CLI, changelog, documentation, getting-started guide, pricing, support, and 22 more developer resources.'
plans:
- name: Diffusion Studio Plans Pricing
  plan_count: 4
  slug: diffusion-studio-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Diffusion Studio Rate Limits
  slug: diffusion-studio-rate-limits
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.88
      facet: regulatory
      mean: 17.9
      score: 12.0
      weight: 0.15
    base: 31.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.5
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 63.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Diffusion Studio Domain Security
  slug: diffusion-studio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: diffusion-studio
tags:
- Company
- Video Editing
- AI Agents
- Generative Media
- Open Source
- TypeScript
- Developer Tools
website: https://diffusion.studio/
---
