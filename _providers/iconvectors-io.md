---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local Model Context Protocol server shipped with the Axialis IconVectors desktop app. The IconVectorsMcp sidecar executable is launched by the MCP client over stdio and forwards tool calls to the runn
  name: Axialis IconVectors MCP Server
  slug: iconvectors-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/iconvectors-io/plans/iconvectors-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iconvectors-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/iconvectors-io/cli/iconvectors-io-cli.yml
  title: ''
  type: CLI
  url: cli/iconvectors-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/iconvectors-io/changelog/iconvectors-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/iconvectors-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/iconvectors-io/conventions/iconvectors-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iconvectors-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/iconvectors-io/lifecycle/iconvectors-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iconvectors-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iconvectors-io/errors/iconvectors-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/iconvectors-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/iconvectors-io/conformance/iconvectors-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iconvectors-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/iconvectors-io/hosts/iconvectors-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iconvectors-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/iconvectors-io/integrations/iconvectors-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/iconvectors-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/iconvectors-io/packages/iconvectors-io-packages.yml
  title: ''
  type: SDKs
  url: packages/iconvectors-io-packages.yml
- group: build
  href: https://artifacts.apis.io/iconvectors-io/packages/iconvectors-io-packages.yml
  title: ''
  type: Packages
  url: packages/iconvectors-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/iconvectors-io/security/iconvectors-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconvectors-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iconvectors.io/
- group: docs
  title: ''
  type: Documentation
  url: https://iconvectors.io/help/
- group: agent
  title: ''
  type: MCPServer
  url: https://iconvectors.io/help/mcp-integration.html
- group: build
  title: ''
  type: CLI
  url: https://iconvectors.io/help/command-line-interface.html
- group: start
  title: ''
  type: GettingStarted
  url: https://iconvectors.io/tutorials/
- group: operate
  title: ''
  type: Support
  url: https://iconvectors.io/support.html
- group: operate
  title: ''
  type: FAQ
  url: https://iconvectors.io/faq.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://iconvectors.io/changelog.html
- group: company
  title: ''
  type: Blog
  url: https://iconvectors.io/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://iconvectors.io/purchase.html
- group: other
  title: ''
  type: Download
  url: https://iconvectors.io/download.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iconvectors.io/terms-of-use.html
- group: commercial
  title: ''
  type: License
  url: https://iconvectors.io/eula.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iconvectors.io/privacy-policy.html
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/axialissoftware
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AxialisSoftware
created: '2026-12-25'
description: Axialis IconVectors is an SVG icon editor from Axialis Software for Windows, macOS and Linux with a built-in Model Context Protocol (MCP) server. The MCP server, which runs alongside the desktop app, lets AI assistants and coding agents such as Claude, Cursor, Codex CLI, VS Code Copilot and Junie create, inspect, clean up, pixel-align, style and export SVG icons and sprites. The product also ships a command-line interface and a VS Code extension, and exports icons to formats such as ICO, Android VectorDrawable, XAML and minified SVG for React, Vue and C++ projects.
image: https://iconvectors.io/images/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: Axialis IconVectors MCP MCP Server
  slug: mcp-integration-html
modified: '2026-12-25'
name: Axialis IconVectors MCP
nav: Providers
network: true
overview: 'Axialis IconVectors MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, SVG, Icons, and Design Tools.


  Axialis IconVectors MCP''s developer surface includes CLI, changelog, documentation, getting-started guide, support, FAQ, engineering blog, and 21 more developer resources.'
plans:
- name: Axialis IconVectors MCP Plans Pricing
  plan_count: 1
  slug: iconvectors-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Axialis IconVectors MCP Rate Limits
  slug: iconvectors-io-rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 27.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.61
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 56.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Axialis IconVectors MCP Authentication
  slug: iconvectors-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Axialis IconVectors MCP Domain Security
  slug: iconvectors-io-domain-security
  summary_line: TLSv1.3
slug: iconvectors-io
tags:
- Company
- MCP
- SVG
- Icons
- Design Tools
- Desktop Applications
- Command Line Interface
- AI Agents
website: https://iconvectors.io/
---
