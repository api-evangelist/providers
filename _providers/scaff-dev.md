---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Scaff Search Agentic Access
  operation_count: 2
  slug: scaff-dev-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server over Streamable HTTP, no authentication, exposing a read-only web_search tool backed by the same search engine as the JSON API.
  name: Scaff Search MCP Server
  slug: scaff-search-mcp
- baseURL: https://search.scaff.dev
  baseurl_source: declared
  description: The Search API from Scaff Search, for search.
  name: Scaff Search Search API
  slug: scaff-dev-search-api
- baseURL: https://search.scaff.dev
  baseurl_source: declared
  description: The Status API from Scaff Search, for status.
  name: Scaff Search Status API
  slug: scaff-dev-status-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/scaff-dev/agentic-access/scaff-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scaff-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/scaff-dev/rate-limits/scaff-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scaff-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scaff-dev/plans/scaff-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scaff-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scaff-dev/rules/scaff-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/scaff-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/scaff-dev/json-ld/scaff-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scaff-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/scaff-dev/vocabulary/scaff-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scaff-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scaff-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scaff-dev/data-model/scaff-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scaff-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scaff-dev/changelog/scaff-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scaff-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/scaff-dev/conventions/scaff-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scaff-dev-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://search.scaff.dev/status
- group: design
  href: https://artifacts.apis.io/scaff-dev/lifecycle/scaff-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scaff-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scaff-dev/errors/scaff-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scaff-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scaff-dev/conformance/scaff-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scaff-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scaff-dev/llms/scaff-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scaff-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/scaff-dev/mcp/scaff-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/scaff-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scaff-dev/well-known/scaff-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scaff-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/scaff-dev/hosts/scaff-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scaff-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/scaff-dev/packages/scaff-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/scaff-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/scaff-dev/packages/scaff-dev-packages.yml
  title: ''
  type: Packages
  url: packages/scaff-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/scaff-dev/security/scaff-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scaff-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://search.scaff.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://search.scaff.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://search.scaff.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scaff-search
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/scaff-search/scaff-search
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://search.scaff.dev/privacy
- group: company
  title: ''
  type: About
  url: https://search.scaff.dev/about
created: '2026-12-24'
description: Scaff Search is a free web meta-search service for AI agents, offering a JSON web search API (GET /api/search) and a remote Streamable HTTP MCP server exposing a single web_search tool, with no API key or signup. Its about page states it is run as a security research project studying how crawlers, AI assistants and agent frameworks discover and use public search APIs, so every request (IP, headers with credentials redacted, query, timing) is logged and kept up to 12 months.
json_schemas:
- name: SearchResponse
  property_count: 8
  slug: scaff-dev-search-response
jsonld:
- class_count: 3
  name: Scaff Dev Context
  property_count: 15
  slug: scaff-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at search.scaff.dev; 1 tool listed.
  name: Scaff Search MCP Server
  slug: scaff-search-mcp-server
modified: '2026-12-24'
name: Scaff Search
nav: Providers
network: true
overview: 'Scaff Search publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Search API, Status API, and 1 more. Tagged areas include Company, Search, Web Search, Metasearch, and MCP.


  The Scaff Search catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scaff Search''s developer surface includes changelog, documentation, API reference, and 25 more developer resources.'
plans:
- name: Scaff Search Plans Pricing
  plan_count: 1
  slug: scaff-dev-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Scaff Search Rate Limits
  slug: scaff-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Scaff Search API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: scaff-dev-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 41.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.52
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.2
    catalog_earned_first_party: 16.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 58.6
    developer_ergonomics: 25.0
    discoverability: 71.7
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Scaff Search Domain Security
  slug: scaff-dev-domain-security
  summary_line: no transport/DNS hardening detected
skill_count: 2
skills:
- name: web-search
  slug: scaff-dev-web-search-provider
  url: https://artifacts.apis.io/scaff-dev/skills/scaff-dev-web-search-provider.md
- name: scaff-dev-web-search
  slug: scaff-dev-web-search
  url: https://artifacts.apis.io/scaff-dev/skills/scaff-dev-web-search.md
slug: scaff-dev
tags:
- Company
- Search
- Web Search
- Metasearch
- MCP
- AI Agents
- Security Research
website: https://search.scaff.dev/
---
