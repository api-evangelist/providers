---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
  score: 10.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'In-browser JavaScript APIs (TW_*, with TW.* and GM.* aliases) available to Tweeks userscripts: TW_inference runs a prompt through Tweeks inference, TW_email sends immediate or scheduled email to the s'
  name: Tweeks Engine API
  slug: tweeks-engine-api
- description: '@tweeks/mcp is a local stdio MCP server plus a browser native-messaging companion that lets MCP clients such as Claude Desktop, Cursor, VS Code and Zed list, install and update Tweeks userscripts, nav'
  name: Tweeks MCP Developer Tool
  slug: tweeks-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/tweeksio/rate-limits/tweeksio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tweeksio-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/tweeksio/cli/tweeksio-cli.yml
  title: ''
  type: CLI
  url: cli/tweeksio-cli.yml
- group: operate
  href: https://artifacts.apis.io/tweeksio/changelog/tweeksio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tweeksio-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tweeksio/authentication/tweeksio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tweeksio-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tweeksio/llms/tweeksio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tweeksio-llms.txt
- group: agent
  href: https://artifacts.apis.io/tweeksio/mcp/tweeksio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tweeksio-mcp.yml
- group: other
  href: https://artifacts.apis.io/tweeksio/hosts/tweeksio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tweeksio-hosts.yml
- group: build
  href: https://artifacts.apis.io/tweeksio/integrations/tweeksio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tweeksio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tweeksio/vendors/tweeksio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tweeksio-vendors.yml
- group: build
  href: https://artifacts.apis.io/tweeksio/packages/tweeksio-packages.yml
  title: ''
  type: SDKs
  url: packages/tweeksio-packages.yml
- group: build
  href: https://artifacts.apis.io/tweeksio/packages/tweeksio-packages.yml
  title: ''
  type: Packages
  url: packages/tweeksio-packages.yml
- group: auth
  href: https://artifacts.apis.io/tweeksio/security/tweeksio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tweeksio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tweeks.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.tweeks.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tweeks.io/docs/tw-engine-extensions.md
- group: company
  title: ''
  type: Blog
  url: https://www.tweeks.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tweeks.io/changelog
- group: start
  title: ''
  type: Login
  url: https://www.tweeks.io/auth/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tweeks.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tweeks.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tweeks.io/discord
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tweeks.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tweeks_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nextbyte-ai
created: '2026-12-24'
description: Tweeks, built by NextByte (Y Combinator W25), is an AI-powered browser extension for Chromium browsers and Firefox that lets people change how any website looks and behaves by describing the change in plain English; it generates a Greasemonkey-compatible userscript (a "tweek") and keeps it applied across visits, with a public community library of shared tweeks. For developers it publishes the Tweeks Engine API reference for the TW_* script APIs (AI inference, email, avatars, context menus and notifications), downloadable as Markdown and JSON, and the @tweeks/mcp local MCP server that lets AI clients manage userscripts and drive the browser.
image: https://www.tweeks.io/images/og-default
layout: provider
mcp_servers:
- description: Local MCP server plus a browser native-messaging companion that lets MCP clients manage Tweeks userscripts and drive the browser profile the Tweeks extension runs in. Read-only by default; write acces
  name: Tweeks MCP Developer Tool
  slug: tweeks-mcp-developer-tool
modified: '2026-12-24'
name: Tweeks
nav: Providers
network: true
overview: 'Tweeks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Browser Extension, Userscripts, Artificial Intelligence, and Web Customization.


  Tweeks'' developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, support, and 17 more developer resources.'
plans:
- name: Tweeks Plans Pricing
  plan_count: 0
  slug: tweeksio-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 7
  name: Tweeks Rate Limits
  slug: tweeksio-rate-limits
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 28.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.67
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 63.3
    operational_transparency: 47.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tweeks Authentication
  slug: tweeksio-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Tweeks Domain Security
  slug: tweeksio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tweeksio
tags:
- Company
- Browser Extension
- Userscripts
- Artificial Intelligence
- Web Customization
- MCP
- Browser Automation
- No-Code
website: https://www.tweeks.io
---
