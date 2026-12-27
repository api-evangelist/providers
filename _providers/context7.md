---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Context7 Agentic Access
  operation_count: 29
  slug: context7-agentic-access
  summary_line: 29 operations · 21 acting
api_count: 1
apis:
- description: The Context7 MCP Server implements the Model Context Protocol so AI coding assistants such as Cursor, Claude, and Windsurf can call Context7 tools directly from a developer's editor. It exposes resolv
  name: Context7 MCP Server
  slug: mcp-server
- description: The Context7 CLI (ctx7) is a command-line tool for querying the Context7 index from the terminal. It provides ctx7 library for searching the catalog by library name and ctx7 docs for retrieving docume
  name: Context7 CLI
  slug: cli
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: The Add API from Context7 — 6 operation(s) for add.
  name: Context7 Add API
  slug: context7-add-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: The Context API from Context7 — 1 operation(s) for context.
  name: Context7 Context API
  slug: context7-context-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: The Libs API from Context7 — 1 operation(s) for libs.
  name: Context7 Libs API
  slug: context7-libs-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: The Policies API from Context7 — 1 operation(s) for policies.
  name: Context7 Policies API
  slug: context7-policies-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: The Refresh API from Context7 — 1 operation(s) for refresh.
  name: Context7 Refresh API
  slug: context7-refresh-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: Submit new libraries for documentation processing
  name: Context7 Add Library API
  slug: context7-add-library-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: Answer questions from a website registered with Context7 Ask
  name: Context7 Ask API
  slug: context7-ask-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: Retrieve usage metrics for libraries
  name: Context7 Metrics API
  slug: context7-metrics-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: Search for libraries in the Context7 database
  name: Context7 Search API
  slug: context7-search-api
- baseURL: https://context7.com/api
  baseurl_source: declared
  description: See member and teamspace API usage
  name: Context7 Usage API
  slug: context7-usage-api
artifact_total: 27
collections:
- collection_type: open
  name: Context7 REST Add API
  slug: open-context7-add-api
- collection_type: open
  name: Context7 REST Add Context API
  slug: open-context7-context-api
- collection_type: open
  name: Context7 REST Add Libs API
  slug: open-context7-libs-api
- collection_type: open
  name: Context7 REST Add Policies API
  slug: open-context7-policies-api
- collection_type: open
  name: Context7 REST Add Refresh API
  slug: open-context7-refresh-api
- collection_type: open
  name: Context7 REST API
  slug: open-context7
common:
- group: other
  href: https://artifacts.apis.io/context7/capabilities/context7-capability-edges.yml
  title: Context7 Business Capability Map
  type: CapabilityMap
  url: capabilities/context7-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/context7/plans/context7-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/context7-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/context7/rate-limits/context7-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/context7-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/context7/finops/context7-finops.yml
  title: ''
  type: FinOps
  url: finops/context7-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://context7.com/blog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/upstash/context7/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/upstash/context7/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/upstash/context7/blob/master/SECURITY.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/upstash/context7/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/context7/agentic-access/context7-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/context7-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/context7/security/context7-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/context7-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/context7/security/context7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/context7-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/context7/authentication/context7-authentication.yml
  title: ''
  type: Authentication
  url: authentication/context7-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://context7.com/
- group: docs
  title: ''
  type: Documentation
  url: https://context7.com/docs
- group: other
  title: ''
  type: Dashboard
  url: https://context7.com/dashboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upstash
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/upstash/context7
- group: commercial
  title: ''
  type: Pricing
  url: https://context7.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://context7.com/integrations
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://context7.com/.well-known/agent-skills/index.json
created: '2026-03-16'
description: Context7 is an Upstash service providing up-to-date, version-specific documentation and code examples for libraries and frameworks, exposed as both a REST API and a Model Context Protocol (MCP) server so AI coding assistants can fetch authoritative reference material at prompt time.
finops:
- has_sources: false
  method: generated
  name: Context7 Finops
  primary_unit: request
  service_category: API
  slug: context7-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/context7.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.context7.com over HTTP; 2 tools listed.
  name: Context7 MCP Server
  slug: context7
modified: '2026-10-06'
name: Context7
nav: Providers
network: true
overview: 'Context7 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Add API, Context API, Libs API, and 9 more. Tagged areas include Artificial Intelligence, Context, Documentation, LLM, and MCP.


  The Context7 catalog on APIs.io includes 1 Spectral governance ruleset.


  Context7''s developer surface includes engineering blog, authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Context7 Plans Pricing
  plan_count: 3
  slug: context7-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Context7 Rate Limits
  slug: context7-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Context7 API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: context7-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    - against: base
      contribution: 2.58
      facet: open_source
      score: 60.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.32
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.4
    developer_ergonomics: 29.5
    discoverability: 66.7
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 60.0
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.8
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/context7/context7-2026-06-20T174932.png
security:
- kind: authentication
  name: Context7 Authentication
  slug: context7-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Context7 Domain Security
  slug: context7-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Context7 Vulnerability Disclosure
  slug: context7-vulnerability-disclosure
  summary_line: no policy recorded
slug: context7
tags:
- Artificial Intelligence
- Context
- Documentation
- LLM
- MCP
website: https://context7.com/
---
