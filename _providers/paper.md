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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://paper.design/
- group: docs
  title: ''
  type: Documentation
  url: https://paper.design/docs
- group: docs
  title: ''
  type: APIReference
  url: https://paper.design/docs/mcp
- group: agent
  href: https://artifacts.apis.io/paper/mcp/paper-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paper/llms/paper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paper-llms.txt
- group: build
  href: https://artifacts.apis.io/paper/packages/paper-packages.yml
  title: ''
  type: Packages
  url: packages/paper-packages.yml
- group: design
  href: https://artifacts.apis.io/paper/components/paper-components.yml
  title: ''
  type: Components
  url: components/paper-components.yml
- group: operate
  href: https://artifacts.apis.io/paper/changelog/paper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paper-changelog.yml
- group: design
  href: https://artifacts.apis.io/paper/lifecycle/paper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paper-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paper.design/
- group: operate
  title: ''
  type: Roadmap
  url: https://paper.design/roadmap
- group: auth
  href: https://artifacts.apis.io/paper/security/paper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paper-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paper-design
- group: company
  title: ''
  type: Blog
  url: https://paper.design/blog
- group: operate
  title: ''
  type: Support
  url: https://paper.design/community
- group: commercial
  title: ''
  type: Pricing
  url: https://paper.design/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.paper.design/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.paper.design
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paper.design/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paper.design/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/paper/terms/paper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paper/privacy/paper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paper/eligibility/paper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paper/ai-preferences/paper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paper/data-license/paper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paper-data-license.yml
created: '2026-07-17'
description: Paper (paper.design) is a modern, agent-native design tool built on HTML and CSS web standards — a connected canvas where teams design, share, and ship with AI agents. Instead of drawing abstract vector representations of interfaces, Paper renders real HTML/CSS, so what you design is production code (exportable as React/Tailwind JSX) and what you code appears on the canvas. AI agents connect through a first-party, authenticated Model Context Protocol (MCP) server to read and write design files directly (Cursor, Claude Code, Copilot, Codex), and the app ships a browser-side WebMCP origin trial. Paper also publishes the open-source Paper Shaders component libraries. Backed by Accel, Bullpen Capital, IVP, Sapphire Ventures, and SoftBank Vision Fund.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paper.png
layout: provider
mcp_servers:
- description: Remote MCP server at 127.0.0.1:29979 over HTTP; 21 tools listed.
  name: Paper MCP Server
  slug: paper
modified: '2026-07-20'
name: Paper
nav: Providers
network: true
overview: 'Paper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Design Tools, MCP, and Agents.


  Paper''s developer surface includes documentation, API reference, changelog, engineering blog, support, pricing, signup flow, and 18 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 35.7
  previous_composite: 22.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paper/paper-2026-08-07T191429.png
security:
- kind: domain-security
  name: Paper Domain Security
  slug: paper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paper
tags:
- Company
- Design
- Design Tools
- MCP
- Agents
- HTML
- CSS
- Developer Tools
- Design to Code
website: https://paper.design/
---
