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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Remote MCP connector (Streamable HTTP, OAuth) where Claude writes the content and Tesseract lays it out as private, shareable pages such as slide decks, Mermaid or SVG diagrams, charts and HTML/CSS de
  name: Tesseract Decks & Designs MCP Server
  slug: tesseract-decks-designs-mcp
- description: Remote MCP connector (Streamable HTTP, OAuth) that makes and works on real Word documents, Excel workbooks with formulas and charts, PowerPoint files and PDFs, including extraction, conversion, mergin
  name: Tesseract Office MCP Server
  slug: tesseract-office-mcp
- description: 'Remote MCP connector (Streamable HTTP, OAuth) for pictures, edits, clips, long videos and video effects requested from Claude, ChatGPT or any MCP app, charged to the Tesseract plan; results come back '
  name: Tesseract Media MCP Server
  slug: tesseract-media-mcp
- description: Public JSON feed behind the Is it down? pages, reporting the official status of ChatGPT, Claude, Gemini, Microsoft Copilot, Microsoft 365 and GitHub Copilot, read once a minute with source and check t
  name: Tesseract AI Service Status Feed
  slug: tesseract-service-status
artifact_total: 10
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://tesseract.dev/status/
- group: company
  title: ''
  type: Newsroom
  url: https://tesseract.dev/am/mcp/media/
- group: start
  title: ''
  type: GettingStarted
  url: https://tesseract.dev/blog/violet-app-personal-assistant/
- group: operate
  href: https://artifacts.apis.io/tesseract-dev/rate-limits/tesseract-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tesseract-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tesseract-dev/plans/tesseract-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tesseract-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/tesseract-dev/cli/tesseract-dev-cli.yml
  title: ''
  type: CLI
  url: cli/tesseract-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/tesseract-dev/changelog/tesseract-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tesseract-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/tesseract-dev/conventions/tesseract-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tesseract-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tesseract-dev/authentication/tesseract-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tesseract-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tesseract-dev/scopes/tesseract-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tesseract-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/tesseract-dev/lifecycle/tesseract-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tesseract-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tesseract-dev/errors/tesseract-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tesseract-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tesseract-dev/conformance/tesseract-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tesseract-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tesseract-dev/llms/tesseract-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesseract-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/tesseract-dev/mcp/tesseract-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tesseract-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tesseract-dev/well-known/tesseract-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesseract-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tesseract-dev/hosts/tesseract-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tesseract-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/tesseract-dev/integrations/tesseract-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tesseract-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tesseract-dev/vendors/tesseract-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tesseract-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/tesseract-dev/packages/tesseract-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/tesseract-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/tesseract-dev/packages/tesseract-dev-packages.yml
  title: ''
  type: Packages
  url: packages/tesseract-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/tesseract-dev/security/tesseract-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesseract-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tesseract.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://tesseract.dev/guides/
- group: company
  title: ''
  type: Blog
  url: https://tesseract.dev/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://tesseract.dev/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.tesseract.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tesseract.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tesseract.dev/privacy/
- group: operate
  title: ''
  type: Support
  url: https://tesseract.dev/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentech-dev
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tesseract.dev/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://tesseract.dev/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://tesseract.dev/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://tesseract.dev/pricing/
created: '2026-12-24'
description: Tesseract (a product of EightCell Labs, Inc., Wilmington, Delaware) is an AI agent and free desktop app for Mac, Windows and Linux, with a web version, a command-line agent and an iPhone app, that makes presentations, websites, documents, spreadsheets, PDFs, images and video on the Claude or ChatGPT subscription a user already has, an API key, or a free allowance. For developers and AI assistants it publishes remote MCP connectors secured with OAuth, namely Tesseract Decks & Designs (slide decks, diagrams, charts and designs laid out from what Claude writes), an office connector for Word, Excel, PowerPoint and PDF files, and a media connector for pictures and video, plus the tesseract-agent CLI that can run as a local MCP server and a public JSON feed of AI service status.
image: https://tesseract.dev/images/share/tesseract-finished-work.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.tesseract.dev over streamable HTTP requiring OAuth; 27 tools listed.
  name: Tesseract Decks & Designs
  slug: tesseract-decks-designs
modified: '2026-12-24'
name: Tesseract
nav: Providers
network: true
overview: 'Tesseract is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Presentations, and Documents.


  Tesseract''s developer surface includes getting-started guide, CLI, changelog, authentication, documentation, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Tesseract Plans Pricing
  plan_count: 7
  slug: tesseract-dev-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Tesseract Rate Limits
  slug: tesseract-dev-rate-limits
scopes:
- name: Tesseract Scopes
  scope_count: 4
  slug: tesseract-dev-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    base: 40.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.99
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 81.7
    operational_transparency: 52.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tesseract Authentication
  slug: tesseract-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tesseract Domain Security
  slug: tesseract-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tesseract-dev
tags:
- Company
- AI Agents
- MCP
- Presentations
- Documents
- PDF
- Productivity
- Desktop Apps
website: https://tesseract.dev/
---
