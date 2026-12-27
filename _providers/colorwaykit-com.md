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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI coding agents such as Claude Code, Cursor, Codex and Gemini CLI pull a verified color system from ColorwayKit. Per its docs, the agent passes one brand
  name: ColorwayKit MCP Server
  slug: colorwaykit-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/colorwaykit-com/rate-limits/colorwaykit-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/colorwaykit-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/colorwaykit-com/plans/colorwaykit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/colorwaykit-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/colorwaykit-com/cli/colorwaykit-com-cli.yml
  title: ''
  type: CLI
  url: cli/colorwaykit-com-cli.yml
- group: design
  href: https://artifacts.apis.io/colorwaykit-com/conventions/colorwaykit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/colorwaykit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/colorwaykit-com/authentication/colorwaykit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/colorwaykit-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/colorwaykit-com/llms/colorwaykit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/colorwaykit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/colorwaykit-com/mcp/colorwaykit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/colorwaykit-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/colorwaykit-com/hosts/colorwaykit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colorwaykit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/colorwaykit-com/vendors/colorwaykit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/colorwaykit-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/colorwaykit-com/packages/colorwaykit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/colorwaykit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/colorwaykit-com/packages/colorwaykit-com-packages.yml
  title: ''
  type: Packages
  url: packages/colorwaykit-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/colorwaykit-com/security/colorwaykit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colorwaykit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.colorwaykit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.colorwaykit.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.colorwaykit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.colorwaykit.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.colorwaykit.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.colorwaykit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.colorwaykit.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.colorwaykit.com/about
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/5zjk5/colorwaykit-for-agents
- group: operate
  title: ''
  type: Support
  url: mailto:zjk1347904922@gmail.com
- group: commercial
  href: https://artifacts.apis.io/colorwaykit-com/terms/colorwaykit-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colorwaykit-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colorwaykit-com/privacy/colorwaykit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/colorwaykit-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/colorwaykit-com/data-license/colorwaykit-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colorwaykit-com-data-license.yml
created: '2026-11-04'
description: 'ColorwayKit is a web color tool built by an independent developer that turns one brand color into a complete, accessible light and dark web theme: named semantic tokens, a 50-950 shade scale, WCAG 2.1 and APCA contrast checks with one-click fixes, color-blind (CVD) reports, and copy-paste exports (CSS, Tailwind, JSON, W3C DTCG tokens, Figma variables, DESIGN.md). It also offers a remote MCP server (https://www.colorwaykit.com/api/mcp, bearer token) and agent skills so Claude Code, Cursor and other AI coding agents can read themes live.'
image: https://www.colorwaykit.com/og-default.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server (Streamable HTTP) from ColorwayKit. One brand hex in, semantic light and dark theme tokens (23 roles each) out, with measured WCAG 2.1 ratios and APCA Lc contrast per pair. '
  name: ColorwayKit MCP Server
  slug: colorwaykit-mcp-server
modified: '2026-11-04'
name: ColorwayKit
nav: Providers
network: true
overview: 'ColorwayKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Color, Design Tokens, Accessibility, and Theming.


  ColorwayKit''s developer surface includes CLI, authentication, documentation, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: ColorwayKit Plans Pricing
  plan_count: 3
  slug: colorwaykit-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: ColorwayKit Rate Limits
  slug: colorwaykit-com-rate-limits
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ColorwayKit Authentication
  slug: colorwaykit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ColorwayKit Domain Security
  slug: colorwaykit-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: colorwaykit-com
tags:
- Company
- Color
- Design Tokens
- Accessibility
- Theming
- MCP
- AI Agents
- Developer Tools
website: https://www.colorwaykit.com/
---
