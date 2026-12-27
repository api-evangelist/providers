---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 18.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Scrape one public page as Markdown, text, HTML or JSON fields (CSS extract rules or a JSON Schema), check a host's price per route (tier), read domain success stats, list routing geos, and map a site'
  name: Megalania Scraping API
  slug: megalania-scraping-api
- description: Account, usage, webhook secret rotation, batches (create, quote, list, get, items, cancel) and page monitors (create, list, get, update, delete, run, checks) for the Megalania scraping service.
  name: Megalania Platform API
  slug: megalania-platform-api
- description: Remote streamable-HTTP MCP server exposing Megalania scrape, extract, inspect, map, batch, monitor, site check and usage tools to agents.
  name: Megalania MCP Server
  slug: megalania-mcp-server
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/megalania-io/cli/megalania-io-cli.yml
  title: ''
  type: CLI
  url: cli/megalania-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/megalania-io/changelog/megalania-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/megalania-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/megalania-io/conventions/megalania-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/megalania-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/megalania-io/conventions/megalania-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/megalania-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/megalania/megalania-python/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/megalania-io/security/megalania-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/megalania-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/megalania-io/authentication/megalania-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/megalania-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/megalania-io/errors/megalania-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/megalania-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/megalania-io/mcp/megalania-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/megalania-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/megalania-io/hosts/megalania-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/megalania-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/megalania-io/integrations/megalania-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/megalania-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/megalania-io/packages/megalania-io-packages.yml
  title: ''
  type: SDKs
  url: packages/megalania-io-packages.yml
- group: build
  href: https://artifacts.apis.io/megalania-io/packages/megalania-io-packages.yml
  title: ''
  type: Packages
  url: packages/megalania-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://megalania.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/megalania
created: '2026-12-25'
description: 'Megalania is a web scraping API for agents and developers: it fetches public web pages through a ladder of routes (plain HTTP, residential proxies, a real Chrome) and returns them as Markdown, text, HTML or JSON fields, maps a site''s URLs, runs batches and crawls, and watches pages for changes, with blocked pages and errors free. It ships Python and TypeScript SDKs, a megalania CLI, LangChain, LlamaIndex, Vercel AI SDK and n8n integrations, an agent skill, and a remote MCP server listed in the official MCP registry.'
image: https://megalania.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.megalania.io requiring an API key; 15 tools listed.
  name: Megalania MCP server
  slug: megalania-mcp-server
modified: '2026-12-25'
name: Megalania
nav: Providers
network: true
overview: 'Megalania is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Scraping, Crawling, Data Extraction, and MCP.


  Megalania''s developer surface includes CLI, changelog, authentication, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 20.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.72
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.3
    operational_transparency: 28.6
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
  name: Megalania Authentication
  slug: megalania-io-authentication
  summary_line: 1 scheme
- kind: vulnerability-disclosure
  name: Megalania Vulnerability Disclosure
  slug: megalania-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: megalania
  slug: _published-megalania-SKILL
  url: https://artifacts.apis.io/megalania-io/skills/_published-megalania-SKILL.md
- name: published-megalania-reference
  slug: _published-megalania-reference
  url: https://artifacts.apis.io/megalania-io/skills/_published-megalania-reference.md
slug: megalania-io
tags:
- Company
- Web Scraping
- Crawling
- Data Extraction
- MCP
- AI Agents
- Monitoring
website: https://megalania.io/
---
