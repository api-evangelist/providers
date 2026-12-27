---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: full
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://webstudio.is
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webstudio.is/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.webstudio.is/basics/building-your-first-site
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webstudio-is
- group: company
  title: ''
  type: Blog
  url: https://webstudio.is/blog
- group: operate
  title: ''
  type: Support
  url: https://wstd.us/community
- group: operate
  title: ''
  type: Roadmap
  url: https://wstd.us/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://webstudio.is/pricing
- group: start
  title: ''
  type: SignUp
  url: https://apps.webstudio.is/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webstudio.is/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webstudio.is/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/webstudio-is/webstudio/releases
- group: operate
  href: https://artifacts.apis.io/webstudio/changelog/webstudio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webstudio-changelog.yml
- group: agent
  href: https://artifacts.apis.io/webstudio/mcp/webstudio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webstudio-mcp.yml
- group: build
  href: https://artifacts.apis.io/webstudio/cli/webstudio-cli.yml
  title: ''
  type: CLI
  url: cli/webstudio-cli.yml
- group: build
  href: https://artifacts.apis.io/webstudio/packages/webstudio-packages.yml
  title: ''
  type: Packages
  url: packages/webstudio-packages.yml
- group: agent
  href: https://artifacts.apis.io/webstudio/llms/webstudio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webstudio-llms.txt
- group: auth
  href: https://artifacts.apis.io/webstudio/security/webstudio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webstudio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/webstudio/terms/webstudio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webstudio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webstudio/privacy/webstudio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webstudio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webstudio/eligibility/webstudio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webstudio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/webstudio/data-license/webstudio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webstudio-data-license.yml
created: '2026-07-17'
description: 'Webstudio is an advanced open-source visual website builder and Webflow alternative that lets designers and developers build fast, maintainable websites using modern web standards without writing code. It offers full CSS editing, CSS Grid and Flexbox layout, scroll-driven animations, design tokens, a CMS that connects to any HTTP API (Supabase, Airtable, WordPress, Notion, Hygraph, Baserow), webhook forms, and one-click publishing to Webstudio''s cloud (Cloudflare) or self-hosting on Vercel, Netlify, Cloudflare Pages, or Docker. Its developer surface is agent-native: the `webstudio` CLI links, syncs, builds, audits, and publishes projects, and ships a first-party MCP server that exposes the Project''s native visual-builder model to AI clients (Claude, Codex, Cursor, VS Code). Backed by Seedcamp.'
image: https://webstudio.is/cgi/image/visual-builder_6p7VS5-OlwHXPek83iJwo.png?format=raw
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: Webstudio MCP Server
  slug: webstudio
modified: '2026-07-21'
name: Webstudio
nav: Providers
network: true
overview: 'Webstudio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Website Builder, No-Code, Visual Development, and Web Design.


  Webstudio''s developer surface includes documentation, getting-started guide, engineering blog, support, pricing, signup flow, changelog, and 15 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 25.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.0
    operational_transparency: 23.8
  previous_composite: 25.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webstudio/webstudio-2026-09-02T170537.png
security:
- kind: domain-security
  name: Webstudio Domain Security
  slug: webstudio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webstudio
tags:
- Company
- Website Builder
- No-Code
- Visual Development
- Web Design
- CMS
- Open Source
- CLI
- MCP
- Developer Tools
website: https://webstudio.is
---
