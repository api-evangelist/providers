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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenTrends Agentic Access
  operation_count: 16
  slug: opentrends-io-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- description: 'Remote, stateless Streamable HTTP MCP server with read-only tools for top stories, digests, search, articles, topics, sources and China AI events, backed by the same GETs as the public API. No key is '
  name: OpenTrends MCP Server
  slug: opentrends-mcp-server
- baseURL: https://api.opentrends.io
  baseurl_source: declared
  description: The Ai Events API from OpenTrends, for ai events.
  name: OpenTrends Ai Events API
  slug: opentrends-io-ai-events-api
- baseURL: https://api.opentrends.io
  baseurl_source: declared
  description: The Companies API from OpenTrends, for companies.
  name: OpenTrends Companies API
  slug: opentrends-io-companies-api
- baseURL: https://api.opentrends.io
  baseurl_source: declared
  description: The Skills API from OpenTrends, for skills.
  name: OpenTrends Skills API
  slug: opentrends-io-skills-api
- baseURL: https://api.opentrends.io
  baseurl_source: declared
  description: The Sources API from OpenTrends, for sources.
  name: OpenTrends Sources API
  slug: opentrends-io-sources-api
- baseURL: https://api.opentrends.io
  baseurl_source: declared
  description: The Stories API from OpenTrends, for stories.
  name: OpenTrends Stories API
  slug: opentrends-io-stories-api
- baseURL: https://api.opentrends.io
  baseurl_source: declared
  description: The Topics API from OpenTrends, for topics.
  name: OpenTrends Topics API
  slug: opentrends-io-topics-api
- baseURL: https://api.opentrends.io
  baseurl_source: declared
  description: The Trends API from OpenTrends, for trends.
  name: OpenTrends Trends API
  slug: opentrends-io-trends-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/opentrends-io/agentic-access/opentrends-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentrends-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opentrends-io/rules/opentrends-io-rules.yml
  title: ''
  type: Spectral
  url: rules/opentrends-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/opentrends-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opentrends-io/conventions/opentrends-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opentrends-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opentrends-io/authentication/opentrends-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opentrends-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/opentrends-io/lifecycle/opentrends-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opentrends-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opentrends-io/errors/opentrends-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opentrends-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opentrends-io/conformance/opentrends-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentrends-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opentrends-io/llms/opentrends-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentrends-io-llms.txt
- group: build
  href: https://artifacts.apis.io/opentrends-io/mcp/opentrends-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opentrends-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opentrends-io/mcp/opentrends-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opentrends-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opentrends-io/well-known/opentrends-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opentrends-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/opentrends-io/hosts/opentrends-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opentrends-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/opentrends-io/vendors/opentrends-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opentrends-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://opentrends.io/
- group: auth
  href: https://artifacts.apis.io/opentrends-io/security/opentrends-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentrends-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://opentrends.io/agents
- group: docs
  title: ''
  type: APIReference
  url: https://api.opentrends.io/api-reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentrends-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/opentrends-io/opentrends
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opentrends.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/5AwVhWaHNf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opentrends.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://opentrends.io/privacy
created: '2026-12-25'
description: OpenTrends is an open-source (MIT) information radar for people and AI agents. It reads technology news from first-hand and press sources across AI, programming, hardware, biotech, embodied AI and China tech, merges the same story across outlets, ranks it, translates it into eight languages and distills each topic into a cited daily digest. Agents reach it through an anonymous, read-only public JSON API with an OpenAPI 3.1 description, a remote Streamable HTTP MCP server, RSS feeds, an llms.txt and a published Agent Skill; the whole stack is self-hostable from its GitHub repository.
image: https://opentrends.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.opentrends.io over streamable HTTP; 8 tools listed.
  name: OpenTrends MCP Server
  slug: opentrends-mcp-server
modified: '2026-12-25'
name: OpenTrends
nav: Providers
network: true
overview: 'OpenTrends publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Ai Events API, Companies API, Skills API, and 5 more. Tagged areas include Company, News, Artificial Intelligence, Technology News, and News Aggregation.


  The OpenTrends catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenTrends'' developer surface includes authentication, documentation, API reference, support, and 20 more developer resources.'
plans:
- name: OpenTrends Plans Pricing
  plan_count: 0
  slug: opentrends-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: OpenTrends Rate Limits
  slug: opentrends-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: OpenTrends API Rules
  rule_count: 33
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 3
  slug: opentrends-io-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.39
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: OpenTrends Authentication
  slug: opentrends-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenTrends Domain Security
  slug: opentrends-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: opentrends-company-news
  slug: opentrends-io-company-news
  url: https://artifacts.apis.io/opentrends-io/skills/opentrends-io-company-news.md
- name: opentrends-daily-briefing
  slug: opentrends-io-daily-briefing
  url: https://artifacts.apis.io/opentrends-io/skills/opentrends-io-daily-briefing.md
- name: opentrends-search-and-read
  slug: opentrends-io-search-and-read
  url: https://artifacts.apis.io/opentrends-io/skills/opentrends-io-search-and-read.md
slug: opentrends-io
tags:
- Company
- News
- Artificial Intelligence
- Technology News
- News Aggregation
- MCP
- RSS
- Open Source
- Agent Skills
website: https://opentrends.io/
---
