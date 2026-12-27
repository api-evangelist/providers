---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Agent Utils Agentic Access
  operation_count: 20
  slug: agent-utils-dev-agentic-access
  summary_line: 20 operations · 18 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server exposing the Agent Utils developer tools (cron, packages, LLM model IDs, end-of-life versions, hidden Unicode, GitHub Actions lint, Postgres RLS lint), paid per call '
  name: Agent Utils MCP Server (dev tools)
  slug: mcp-dev
- description: Remote Streamable HTTP MCP server exposing the Agent Utils web and data tools (natural-language date parsing, robots.txt crawl-permission checks, email validation), paid per call with x402.
  name: Agent Utils MCP Server (web tools)
  slug: mcp-web
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The cron API from Agent Utils, for cron.
  name: Agent Utils Cron API
  slug: agent-utils-dev-cron-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The dates API from Agent Utils, for dates.
  name: Agent Utils Dates API
  slug: agent-utils-dev-dates-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The Demo API from Agent Utils, for demo.
  name: Agent Utils Demo API
  slug: agent-utils-dev-demo-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The email API from Agent Utils, for email.
  name: Agent Utils Email API
  slug: agent-utils-dev-email-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The eol API from Agent Utils, for eol.
  name: Agent Utils Eol API
  slug: agent-utils-dev-eol-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The github-actions API from Agent Utils, for github-actions.
  name: Agent Utils Github Actions API
  slug: agent-utils-dev-github-actions-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The llm API from Agent Utils, for llm.
  name: Agent Utils Llm API
  slug: agent-utils-dev-llm-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The npm API from Agent Utils, for npm.
  name: Agent Utils Npm API
  slug: agent-utils-dev-npm-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The postgres API from Agent Utils, for postgres.
  name: Agent Utils Postgres API
  slug: agent-utils-dev-postgres-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The robots.txt API from Agent Utils, for robots.txt.
  name: Agent Utils Robots.txt API
  slug: agent-utils-dev-robots-txt-api
- baseURL: https://agent-utils.dev
  baseurl_source: declared
  description: The unicode API from Agent Utils, for unicode.
  name: Agent Utils Unicode API
  slug: agent-utils-dev-unicode-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/agent-utils-dev/agentic-access/agent-utils-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agent-utils-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agent-utils-dev/rate-limits/agent-utils-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agent-utils-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agent-utils-dev/plans/agent-utils-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agent-utils-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agent-utils-dev/rules/agent-utils-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agent-utils-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agent-utils-dev/vocabulary/agent-utils-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agent-utils-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agent-utils-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agent-utils-dev/conventions/agent-utils-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agent-utils-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/agent-utils-dev/errors/agent-utils-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agent-utils-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agent-utils-dev/conformance/agent-utils-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agent-utils-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agent-utils-dev/llms/agent-utils-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agent-utils-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/agent-utils-dev/mcp/agent-utils-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agent-utils-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/agent-utils-dev/hosts/agent-utils-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agent-utils-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agent-utils-dev/vendors/agent-utils-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agent-utils-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agent-utils-dev/security/agent-utils-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agent-utils-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agent-utils.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://agent-utils.dev/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://agent-utils.dev/openapi.json
created: '2026-12-24'
description: Agent Utils is a pay-per-call service of deterministic utilities for AI agents, served from agent-utils.dev as a REST API and two remote Model Context Protocol servers (developer tools and web/data tools). Calls are paid with the x402 protocol in USDC on Base mainnet with no API key or account, with a small free daily allowance per IP. The developer tools cover cron next-run calculation, npm/PyPI package existence checks, LLM model ID validation, end-of-life version checks, hidden Unicode scanning, GitHub Actions security linting and Postgres/Supabase row-level-security linting; the web tools cover natural-language date parsing, robots.txt crawl-permission checks and email validation.
layout: provider
mcp_servers:
- description: Remote MCP server at agent-utils.dev; 10 tools listed.
  name: Agent Utils MCP servers
  slug: agent-utils-mcp-servers
modified: '2026-12-24'
name: Agent Utils
nav: Providers
network: true
overview: 'Agent Utils publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Cron API, Dates API, Demo API, and 10 more. Tagged areas include Company, AI Agents, MCP, x402, and Developer Tools.


  The Agent Utils catalog on APIs.io includes 1 Spectral governance ruleset.


  Agent Utils'' developer surface includes documentation, API reference, and 15 more developer resources.'
plans:
- name: Agent Utils Plans Pricing
  plan_count: 11
  slug: agent-utils-dev-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Agent Utils Rate Limits
  slug: agent-utils-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Agent Utils API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: agent-utils-dev-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 13.2
      score: 3.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 20.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 18.0
    discoverability: 71.7
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Agent Utils Domain Security
  slug: agent-utils-dev-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: audit-project-dependencies
  slug: agent-utils-dev-audit-project-dependencies
  url: https://artifacts.apis.io/agent-utils-dev/skills/agent-utils-dev-audit-project-dependencies.md
- name: polite-web-fetch-and-contact-check
  slug: agent-utils-dev-polite-web-fetch-and-contact-check
  url: https://artifacts.apis.io/agent-utils-dev/skills/agent-utils-dev-polite-web-fetch-and-contact-check.md
- name: schedule-from-natural-language
  slug: agent-utils-dev-schedule-from-natural-language
  url: https://artifacts.apis.io/agent-utils-dev/skills/agent-utils-dev-schedule-from-natural-language.md
- name: security-lint-repo-config
  slug: agent-utils-dev-security-lint-repo-config
  url: https://artifacts.apis.io/agent-utils-dev/skills/agent-utils-dev-security-lint-repo-config.md
slug: agent-utils-dev
tags:
- Company
- AI Agents
- MCP
- x402
- Developer Tools
- Linting
- Security
- Utilities
- Pay-per-call
website: https://agent-utils.dev/
---
