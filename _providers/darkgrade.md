---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Slate (@darkgrade/slate) is Darkgrade's TypeScript library for controlling Sony, Canon and Nikon cameras over their native PTP protocol (USB, or Wi-Fi via PTP/IP) - settings, focus, photos, live view,
  name: Darkgrade Slate
  slug: slate
- description: MCP camera tools, one per camera operation, that AI apps such as Claude and Cursor can call. Darkgrade Studio serves them over HTTP on the local machine (http://127.0.0.1:7461/mcp), the CLI serves the
  name: Darkgrade Camera MCP Tools
  slug: camera-mcp-tools
- description: The darkgrade command-line tool (npm package darkgrade) runs an attached camera from a terminal, with JSON output for scripts, and can serve the camera MCP tools with `darkgrade mcp`.
  name: Darkgrade CLI
  slug: cli
- description: A remote, anonymous Model Context Protocol server (serverInfo "Darkgrade Docs") that lets AI apps search and read Darkgrade's documentation; documented at /docs/ai/docs with the endpoint https://darkg
  name: Darkgrade Docs MCP Server
  slug: docs-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/darkgrade/plans/darkgrade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/darkgrade-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/darkgrade/cli/darkgrade-cli.yml
  title: ''
  type: CLI
  url: cli/darkgrade-cli.yml
- group: design
  href: https://artifacts.apis.io/darkgrade/conventions/darkgrade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/darkgrade-conventions.yml
- group: operate
  href: https://artifacts.apis.io/darkgrade/lifecycle/darkgrade-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/darkgrade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/darkgrade/lifecycle/darkgrade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/darkgrade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/darkgrade/errors/darkgrade-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/darkgrade-error-codes.yml
- group: design
  href: https://artifacts.apis.io/darkgrade/conformance/darkgrade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/darkgrade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/darkgrade/llms/darkgrade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/darkgrade-llms.txt
- group: agent
  href: https://artifacts.apis.io/darkgrade/mcp/darkgrade-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/darkgrade-mcp.yml
- group: agent
  href: https://artifacts.apis.io/darkgrade/well-known/darkgrade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/darkgrade-well-known.yml
- group: other
  href: https://artifacts.apis.io/darkgrade/hosts/darkgrade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/darkgrade-hosts.yml
- group: build
  href: https://artifacts.apis.io/darkgrade/integrations/darkgrade-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/darkgrade-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/darkgrade/vendors/darkgrade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/darkgrade-vendors.yml
- group: build
  href: https://artifacts.apis.io/darkgrade/packages/darkgrade-packages.yml
  title: ''
  type: SDKs
  url: packages/darkgrade-packages.yml
- group: build
  href: https://artifacts.apis.io/darkgrade/packages/darkgrade-packages.yml
  title: ''
  type: Packages
  url: packages/darkgrade-packages.yml
- group: auth
  href: https://artifacts.apis.io/darkgrade/security/darkgrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darkgrade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://darkgrade.com
- group: docs
  title: ''
  type: Documentation
  url: https://darkgrade.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://darkgrade.com/docs/slate/reference/types
- group: start
  title: ''
  type: GettingStarted
  url: https://darkgrade.com/docs/slate/getting_started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://darkgrade.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://darkgrade.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://darkgrade.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://darkgrade.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/darkgrade
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/darkgrade/darkgrade
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/fbDbdJv9dX
- group: company
  title: ''
  type: About
  url: https://darkgrade.com/about
- group: company
  title: ''
  type: Careers
  url: https://darkgrade.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/darkgrade
- group: company
  title: ''
  type: Twitter
  url: https://x.com/darkgradehq
created: '2026-12-15'
description: 'Darkgrade (Darkgrade, Inc., Denver, Colorado; backed by Y Combinator) makes software that runs Sony, Canon and Nikon cameras from a computer: settings, focus, photos, live view, video and the files on the card. It ships four products built on its Slate TypeScript library (@darkgrade/slate), which speaks the cameras'' native PTP protocol: Studio, a Mac app for creatives; MCP camera tools for Claude, Cursor and other MCP clients; the darkgrade CLI with JSON output for scripts; and Slate itself for developers building their own camera apps, automations and rigs.'
image: https://darkgrade.com/darkgrade_opengraph_motion.png
layout: provider
mcp_servers:
- description: 'Darkgrade publishes two distinct MCP surfaces. (1) The camera MCP tools, which run an attached Sony, Canon or Nikon camera and are ALWAYS local to the machine the camera is plugged into: served by Dar'
  name: Darkgrade MCP servers
  slug: darkgrade-mcp-servers
modified: '2026-12-15'
name: Darkgrade
nav: Providers
network: true
overview: 'Darkgrade is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Camera, Camera Control, Photography, and PTP.


  Darkgrade''s developer surface includes CLI, documentation, API reference, getting-started guide, engineering blog, changelog, pricing, and 24 more developer resources.'
plans:
- name: Darkgrade Plans Pricing
  plan_count: 4
  slug: darkgrade-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Darkgrade Rate Limits
  slug: darkgrade-rate-limits
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 31.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.3
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 71.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Darkgrade Authentication
  slug: darkgrade-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Darkgrade Domain Security
  slug: darkgrade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: darkgrade
tags:
- Company
- Camera
- Camera Control
- Photography
- PTP
- MCP
- CLI
- TypeScript
- Developer Tools
website: https://darkgrade.com
---
