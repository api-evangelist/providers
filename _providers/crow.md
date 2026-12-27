---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  - '{''url'': ''https://www.usecrow.ai/'', ''status'': 307, ''note'': ''declared website redirects to https://myturnstone.ai/ — a different registrable domain (usecrow.ai -> myturnstone.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 1
apis:
- description: The Crow agent platform surface — the widget/agent runtime served from api.usecrow.org, configured via the dashboard and consumed through the embed script and the @usecrow/client / @usecrow/ui SDKs. C
  name: Crow Agent Platform
  slug: crow-agent-platform
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/crow/security/crow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usecrow.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.usecrow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usecrow.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usecrow.ai/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.usecrow.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usecrow
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usecrow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usecrow.ai/privacy
- group: build
  href: https://artifacts.apis.io/crow/packages/crow-packages.yml
  title: ''
  type: Packages
  url: packages/crow-packages.yml
- group: build
  href: https://artifacts.apis.io/crow/packages/crow-packages.yml
  title: ''
  type: SDKs
  url: packages/crow-packages.yml
- group: build
  href: https://artifacts.apis.io/crow/cli/crow-cli.yml
  title: ''
  type: CLI
  url: cli/crow-cli.yml
- group: design
  href: https://artifacts.apis.io/crow/components/crow-components.yml
  title: ''
  type: Components
  url: components/crow-components.yml
- group: agent
  href: https://artifacts.apis.io/crow/mcp/crow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crow-mcp.yml
- group: start
  href: https://artifacts.apis.io/crow/sandbox/crow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crow-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/crow/llms/crow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crow-llms.txt
created: '2026-07-17'
description: Crow is a Y Combinator (Winter 2026) company building an AI infrastructure platform that makes any web or mobile application AI-native. Instead of a simple chatbot, Crow embeds an agent that connects to a product's own APIs and MCP servers, executes workflows, navigates users between pages, and calls server-side and client-side tools from natural-language commands. Developers add Crow with a single script tag or the React SDK, point it at a REST API via OpenAPI or at an MCP server, and configure the agent in a sandbox. Crow also ships the Envoy CLI, which reads a backend codebase and auto-generates and deploys an MCP server, plus a headless client and React UI component library (Widget and Copilot). Crow is initially positioned for commercial real estate but the platform applies to any software product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crow.png
layout: provider
mcp_servers:
- description: Crow Docs MCP - connects an AI coding agent to Crow's documentation so it can help integrate the Crow widget, set up identity verification, and configure OpenAPI or MCP server integrations with full c
  name: Crow MCP Server
  slug: crow-docs
modified: '2026-07-18'
name: Crow
nav: Providers
network: true
overview: 'Crow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and OpenAPI.


  Crow''s developer surface includes documentation, getting-started guide, signup flow, CLI, sandbox, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 17.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 16.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crow/crow-2026-07-25T210812.png
security:
- kind: domain-security
  name: Crow Domain Security
  slug: crow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: crow
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- OpenAPI
- Developer Tools
- SDK
- Embeddable Widget
- Commercial Real Estate
website: https://www.usecrow.ai/
---
