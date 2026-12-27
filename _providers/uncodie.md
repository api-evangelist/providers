---
access_model:
  confidence: high
  label: Paid plans; API access starts at the Startup tier
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.makinari.com/product/pricing
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Core Makinari platform API covering Visitors (tracking and identification), Finder (contact and company search), Robots (browser-automation instances), Instances, Requirements, and Secure Tokens. API-
  name: Makinari REST API
  slug: makinari-rest-api
- description: Public content delivery API for Makinari sites — fetch published blog posts, RSS feeds, and other content types for headless frontends, directories, and syndication. Browser requests from the register
  name: Makinari Content API
  slug: makinari-content-api
- description: Per-agent HTTP endpoints — 48 documented operations under /api/agents/* covering chat (including a WebSocket channel and human intervention), the CMO agent (daily stand-ups for sales, growth and syste
  name: Makinari Agents API
  slug: makinari-agents-api
- description: Temporal-backed process automation — 25 documented workflows triggered at POST /api/workflow/<name> (agentMessage, analyzeSite, assignLeads, buildCampaigns, buildContent, buildSegments, buildSegmentsI
  name: Makinari Workflows API
  slug: makinari-workflows-api
- description: Official hosted Model Context Protocol server at POST https://backend.makinari.com/api/mcp (JSON-RPC 2.0 over HTTP), exposing 56 documented tools each with a published input schema — CRM (leads, deals
  name: Makinari MCP Server
  slug: makinari-mcp-server
artifact_total: 17
asyncapis:
- description: ''
  name: Uncodie Webhooks
  slug: uncodie-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/uncodie/security/uncodie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uncodie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.makinari.com
- group: company
  title: Legacy Uncodie website (redirects to makinari.com)
  type: Website
  url: https://www.uncodie.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.makinari.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.makinari.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.makinari.com/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.makinari.com/first-steps
- group: operate
  title: ''
  type: Support
  url: https://www.makinari.com/product/support
- group: company
  title: ''
  type: Blog
  url: https://www.makinari.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.makinari.com/product/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.makinari.com/auth?mode=register
- group: start
  title: ''
  type: Login
  url: https://app.makinari.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makinari.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.makinari.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Uncodier
- group: build
  title: Secondary org hosting the installer CLI
  type: GitHubOrganization
  url: https://github.com/makinary
- group: build
  title: Open-source hub (three first-party repositories)
  type: SourceCode
  url: https://makinari.org
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.makinari.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.makinari.com/product/changelog
- group: operate
  href: https://artifacts.apis.io/uncodie/changelog/uncodie-changelog.yml
  title: Changelog artifact (recent entries, structured)
  type: ChangeLog
  url: changelog/uncodie-changelog.yml
- group: agent
  href: https://artifacts.apis.io/uncodie/mcp/uncodie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uncodie-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uncodie/llms/uncodie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uncodie-llms.txt
- group: auth
  href: https://artifacts.apis.io/uncodie/authentication/uncodie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uncodie-authentication.yml
- group: design
  href: https://artifacts.apis.io/uncodie/errors/uncodie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uncodie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uncodie/lifecycle/uncodie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uncodie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uncodie/conventions/uncodie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uncodie-conventions.yml
- group: design
  href: https://artifacts.apis.io/uncodie/asyncapi/uncodie-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uncodie-webhooks.yml
- group: build
  href: https://artifacts.apis.io/uncodie/cli/uncodie-cli.yml
  title: ''
  type: CLI
  url: cli/uncodie-cli.yml
- group: design
  href: https://artifacts.apis.io/uncodie/components/uncodie-components.yml
  title: ''
  type: Components
  url: components/uncodie-components.yml
- group: design
  href: https://artifacts.apis.io/uncodie/conformance/uncodie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uncodie-conformance.yml
- group: build
  href: https://artifacts.apis.io/uncodie/mcp/uncodie-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/uncodie-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/uncodie/data-model/uncodie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uncodie-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/uncodie/plans/uncodie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uncodie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uncodie/rate-limits/uncodie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uncodie-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/uncodie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: Public WhatsApp community
  type: Community
  url: https://chat.whatsapp.com/GWwzWDcCYpdA6aPBBvkp5a
- group: build
  title: ''
  type: Integrations
  url: https://www.makinari.com/product/integrations
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.makinari.com/aup
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.makinari.com/dpa
created: '2026-07-17'
description: Uncodie, a 500 Global portfolio company, rebranded as Makinari — an AI-agent business platform that builds the application a business needs and then runs growth on top of it with a team of AI agents (CMO, sales, growth, copywriter, customer support, data analyst, email, WhatsApp, UX) plus a CRM. Developers get a versioned REST API (Visitors, Finder, Robots, Instances, Requirements, Secure Tokens), a per-agent Agents API, a Temporal-backed Workflows API, a public Content API for headless delivery, webhooks, an embeddable chat widget, and an official hosted MCP server exposing 56 documented tools — including a full commerce core (catalog, quotations, checkout, sales orders, entitlements, reservations) that is reachable ONLY over MCP. No OpenAPI is published. The platform source is public at makinari.org (github.com/Uncodier). www.uncodie.com now redirects to www.makinari.com.
finops:
- has_sources: true
  method: derived
  name: Uncodie (now Makinari) Finops
  primary_unit: minute
  service_category: ''
  slug: uncodie-finops
  template: false
image: https://www.makinari.com/images/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at backend.makinari.com over HTTP; 56 tools listed.
  name: Uncodie (now Makinari) MCP Server
  slug: makinari
modified: '2026-08-13'
name: Uncodie (now Makinari)
nav: Providers
network: true
overview: 'Uncodie (now Makinari) is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, CRM, and Sales Automation.


  The Uncodie (now Makinari) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Uncodie (now Makinari)''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Uncodie (now Makinari) Plans Pricing
  plan_count: 13
  slug: uncodie-plans-pricing
- name: Uncodie (now Makinari) Price Estimates
  plan_count: 0
  slug: uncodie-price-estimates
random_paper: 23
rate_limits:
- limit_count: 0
  name: Uncodie (now Makinari) Rate Limits
  slug: uncodie-rate-limits
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 51.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.02
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 66.9
    discoverability: 73.3
    operational_transparency: 40.5
  previous_composite: 52.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uncodie/uncodie-2026-08-17T082555.png
security:
- kind: authentication
  name: Uncodie (now Makinari) Authentication
  slug: uncodie-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Uncodie (now Makinari) Domain Security
  slug: uncodie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: uncodie-audience-bulk-outreach
  slug: uncodie-audience-bulk-outreach
  url: https://artifacts.apis.io/uncodie/skills/uncodie-audience-bulk-outreach.md
- name: uncodie-icp-to-qualified-leads
  slug: uncodie-icp-to-qualified-leads
  url: https://artifacts.apis.io/uncodie/skills/uncodie-icp-to-qualified-leads.md
- name: uncodie-keys-webhooks-workflows
  slug: uncodie-keys-webhooks-workflows
  url: https://artifacts.apis.io/uncodie/skills/uncodie-keys-webhooks-workflows.md
- name: uncodie-quote-to-cash
  slug: uncodie-quote-to-cash
  url: https://artifacts.apis.io/uncodie/skills/uncodie-quote-to-cash.md
slug: uncodie
tags:
- Company
- Artificial Intelligence
- AI Agents
- CRM
- Sales Automation
- Marketing Automation
- Lead Generation
- No-Code
- MCP
- Commerce
- Workflows
- Webhook
- Open Source
website: https://www.makinari.com
---
