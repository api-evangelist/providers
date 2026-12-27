---
access_model:
  confidence: medium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ux-magic-ai/plans/ux-magic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ux-magic-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://uxmagic.ai
- group: docs
  title: ''
  type: Documentation
  url: https://uxmagic.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://uxmagic.ai/docs/connect-mcp
- group: docs
  title: ''
  type: APIReference
  url: https://uxmagic.ai/docs/export-a-frame
- group: operate
  title: ''
  type: Support
  url: https://uxmagic.ai/support
- group: operate
  title: ''
  type: Community
  url: https://uxmagic.ai/community
- group: company
  title: ''
  type: Blog
  url: https://uxmagic.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://uxmagic.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uxmagic.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uxmagic.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uxmagic
- group: start
  title: ''
  type: Login
  url: https://uxmagic.ai/login
- group: agent
  href: https://artifacts.apis.io/ux-magic-ai/mcp/ux-magic-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ux-magic-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/ux-magic-ai/packages/ux-magic-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ux-magic-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/ux-magic-ai/components/ux-magic-ai-components.yml
  title: ''
  type: Components
  url: components/ux-magic-ai-components.yml
- group: agent
  href: https://artifacts.apis.io/ux-magic-ai/llms/ux-magic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ux-magic-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/ux-magic-ai/authentication/ux-magic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ux-magic-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ux-magic-ai/security/ux-magic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ux-magic-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ux-magic-ai/terms/ux-magic-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ux-magic-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ux-magic-ai/privacy/ux-magic-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ux-magic-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ux-magic-ai/eligibility/ux-magic-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ux-magic-ai-eligibility.yml
created: '2026-07-17'
description: UXMagic (UX Magic AI) is an AI UI/UX design platform that turns text prompts, screenshots, hand-drawn sketches, website URLs, and existing Figma files into pixel-perfect, Figma-ready UI designs and production-ready code. Built by UXMagic Inc. (founded 2024, Dover, Delaware; backed by 500 Global) and used by 50,000+ designers, it generates multi-screen flows, wireframes, and style guides, exports to Figma, Framer, Webflow, React, and HTML/Tailwind, and ships a hosted MCP server (api.uxmagic.ai/api/mcp) plus an npm stdio bridge so AI agents in Cursor, VS Code, Windsurf, and Claude can read, generate, and edit designs with scoped API keys.
image: https://uxmagic.ai/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.uxmagic.ai over HTTP; 19 tools listed.
  name: UX Magic AI MCP Server
  slug: uxmagic
modified: '2026-07-21'
name: UX Magic AI
nav: Providers
network: true
overview: 'UX Magic AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Artificial Intelligence, UI Design, and UX Design.


  UX Magic AI''s developer surface includes documentation, getting-started guide, API reference, support, engineering blog, pricing, authentication, and 15 more developer resources.'
plans:
- name: UX Magic AI Plans Pricing
  plan_count: 4
  slug: ux-magic-ai-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 30.1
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
screenshot: https://apis.io/screenshots/ux-magic-ai/ux-magic-ai-2026-09-02T165253.png
security:
- kind: authentication
  name: UX Magic AI Authentication
  slug: ux-magic-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UX Magic AI Domain Security
  slug: ux-magic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ux-magic-ai
tags:
- Company
- Design
- Artificial Intelligence
- UI Design
- UX Design
- Figma
- Design to Code
- MCP
- Wireframes
website: https://uxmagic.ai
---
